#!/usr/bin/env python3
"""书稿校验：结构、图片、残留格式，以及逐块运行书中的 Python 代码。

约定
----
* ```python 代码块按页内顺序在同一个命名空间里运行，行为与 Jupyter 相同：
  最后一个表达式的值会被显示。
* 紧跟其后的 ```text 代码块是该段代码的输出，必须与实际运行结果逐行一致。
* 紧跟其后、指向 media/generated/ 的图片是该段代码画出的图，由 --update 生成。
* 不能在 CI 里运行的代码块，前一行写 <!-- no-run: 原因 -->，原因不能为空。

用法
----
    python scripts/check_book.py              # 校验（CI 用）
    python scripts/check_book.py --update     # 用实际运行结果重写输出与插图
    python scripts/check_book.py --only Chapter7/7.1-Auxillary_Function.md
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FENCE = re.compile(r"^(?P<ind> {0,3})```(?P<lang>[\w+-]*)[^\n]*\n(?P<body>.*?)^(?P=ind)```[ \t]*$", re.M | re.S)
NORUN = re.compile(r"<!--\s*no-run:(?P<why>(?:(?!-->).)*)-->\s*\Z", re.S)
LINK = re.compile(r"^\s*[*-]\s*\[(?P<t>.*?)\]\((?P<p>.*?)\)", re.M)
IMG = re.compile(r"!\[[^\]]*\]\((?P<p>[^)\s]+)[^)]*\)")
GENIMG = re.compile(r"\A\s*!\[[^\]]*\]\((?P<p>[^)\s]*media/generated/[^)\s]+)\)")
PROMPT = re.compile(r"^\W{0,3}\[\s*\d*\s*\]:", re.M)
SMART_QUOTE = re.compile(r"[‘’“”]")
MD_ESCAPE = re.compile(r"\\[*_#>\[\]]")
STRING_OR_COMMENT = re.compile(r"('''|\"\"\").*?\1|(['\"]).*?\2|#[^\n]*", re.S)
PAGE_TIMEOUT = 120
SKIP_DIRS = {"node_modules", "_book", "media", "source", "styles"}


def load_config(root: Path) -> dict:
    cfg = {"summary": "SUMMARY.md", "min_han": 120, "min_han_index": 30, "index_pages": [], "not_in_summary": []}
    p = root / "scripts" / "book.json"
    if p.exists():
        cfg.update(json.loads(p.read_text(encoding="utf-8")))
    return cfg


def pages(root: Path, cfg: dict) -> list[tuple[str, str]]:
    s = root / cfg["summary"]
    out = []
    for m in LINK.finditer(s.read_text(encoding="utf-8")):
        target = m["p"].split("#")[0].replace("%20", " ")
        out.append((m["t"], os.path.relpath(s.parent / target, root) if target else ""))
    return out


def book_md(root: Path) -> set[str]:
    """书稿目录下的全部 .md。跳过依赖目录：它们有几千个文件，且不是书的内容。"""
    out = set()
    for d, subdirs, files in os.walk(root):
        subdirs[:] = [x for x in subdirs if x not in SKIP_DIRS and not x.startswith(".")]
        out |= {os.path.relpath(os.path.join(d, f), root) for f in files if f.endswith(".md")}
    return out


def prose_of(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", FENCE.sub("", text), flags=re.S)


def han(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", prose_of(text)))


def static_checks(root: Path, cfg: dict) -> list[str]:
    errs, listed = [], pages(root, cfg)
    if not listed:
        return [f"{cfg['summary']}: 没有解析出任何页面"]
    seen: set[str] = set()
    for title, rel in listed:
        if not rel or not (root / rel).is_file():
            errs.append(f"{cfg['summary']}: 「{title}」指向不存在的文件 {rel!r}")
            continue
        if rel in seen:
            errs.append(f"{cfg['summary']}: {rel} 重复出现")
        seen.add(rel)
        text = (root / rel).read_text(encoding="utf-8")
        need = cfg["min_han_index"] if rel in cfg["index_pages"] else cfg["min_han"]
        if han(text) < need:
            errs.append(f"{rel}: 正文只有 {han(text)} 个汉字（至少 {need}），像是没写完")
    for rel in sorted(book_md(root) - seen - set(cfg["not_in_summary"]) - {cfg["summary"]}):
        errs.append(f"{rel}: 没有列进 {cfg['summary']}")
    for rel in sorted(seen):
        text = (root / rel).read_text(encoding="utf-8")
        prose = prose_of(text)
        for m in IMG.finditer(prose):
            p = m["p"]
            if not re.match(r"https?://", p) and not (root / rel).parent.joinpath(p).exists():
                errs.append(f"{rel}: 图片不存在 {p}")
        if PROMPT.search(prose):
            errs.append(f"{rel}: 正文里有残留的 []: 提示符")
        for m in FENCE.finditer(text):
            if m["lang"] != "python":
                continue
            line = text[: m.start()].count("\n") + 1
            code = STRING_OR_COMMENT.sub("", m["body"])
            for rx, why in ((PROMPT, "残留的 []: 提示符"), (SMART_QUOTE, "代码里有中文引号"),
                            (MD_ESCAPE, "代码里有 Markdown 转义")):
                if rx.search(code):
                    errs.append(f"{rel}:{line}: {why}")
    return errs


# ---- 以下在子进程里运行：一页一个进程 ----------------------------------------------

def run_block(code: str, ns: dict, name: str) -> str:
    buf = io.StringIO()
    tree = ast.parse(code, name)
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    with contextlib.redirect_stdout(buf):
        exec(compile(tree, name, "exec"), ns)
        if last is not None:
            val = eval(compile(ast.Expression(last.value), name, "eval"), ns)
            if val is not None and not code.rstrip().endswith(";"):
                print(repr(val))
    return "\n".join(ln.rstrip() for ln in buf.getvalue().strip("\n").splitlines())


def run_page(root: Path, rel: str, update: bool) -> list[str]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["savefig.dpi"] = 110
    plt.show = lambda *a, **k: None
    path = root / rel
    text = path.read_text(encoding="utf-8")
    os.chdir(path.parent)
    ns: dict = {"__name__": "__main__"}
    errs: list[str] = []
    out: list[str] = []
    pos = 0
    blocks = list(FENCE.finditer(text))
    for i, m in enumerate(blocks):
        if m["lang"] != "python":
            continue
        line = text[: m.start()].count("\n") + 1
        skip = NORUN.search(text[: m.start()])
        if skip:
            if not skip["why"].strip():
                errs.append(f"{rel}:{line}: no-run 没有写原因")
            continue
        try:
            got = run_block(m["body"], ns, f"{rel}:{line}")
        except BaseException:
            tb = traceback.format_exc(limit=-1).strip().splitlines()[-1]
            errs.append(f"{rel}:{line}: 代码运行失败 —— {tb}")
            plt.close("all")
            continue
        figs = [plt.figure(n) for n in plt.get_fignums()]
        nxt = blocks[i + 1] if i + 1 < len(blocks) else None
        attached = nxt is not None and nxt["lang"] == "text" and not text[m.end(): nxt.start()].strip()
        end = nxt.end() if attached else m.end()
        want = "\n".join(ln.rstrip() for ln in nxt["body"].strip("\n").splitlines()) if attached else ""
        if want != got:
            if update:
                out += [text[pos: m.end()], f"\n\n```text\n{got}\n```" if got else ""]
                pos = end
            elif attached:
                errs.append(f"{rel}:{line}: 输出与书中不一致\n    书中: {want[:200]!r}\n    实际: {got[:200]!r}")
            else:
                errs.append(f"{rel}:{line}: 有输出但书中没有写出: {got[:120]!r}")
        g = GENIMG.search(text[end:])
        if g and not figs:
            errs.append(f"{rel}:{line}: 后面跟着生成图，但代码没有画图")
        elif g:
            target = path.parent / g["p"]
            if update:
                target.parent.mkdir(parents=True, exist_ok=True)
                figs[-1].savefig(target, bbox_inches="tight", metadata={"Software": None})
            elif not target.exists():
                errs.append(f"{rel}:{line}: 缺少生成图 {g['p']}，请运行 --update")
        elif figs:
            errs.append(f"{rel}:{line}: 代码画了图，但后面没有 media/generated/ 图片")
        plt.close("all")
    if update and out:
        path.write_text("".join(out) + text[pos:], encoding="utf-8")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description="校验书稿")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--update", action="store_true", help="用实际运行结果重写输出与插图")
    ap.add_argument("--only", action="append", default=[], help="只处理某一页，可重复")
    ap.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--static-only", action="store_true")
    ap.add_argument("--page", help=argparse.SUPPRESS)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if a.page:
        print("\x1e" + json.dumps(run_page(root, a.page, a.update), ensure_ascii=False))
        return 0
    cfg = load_config(root)

    def job(rel: str) -> list[str]:
        cmd = [sys.executable, str(Path(__file__).resolve()), "--root", str(root), "--page", rel]
        if a.update:
            cmd.append("--update")
        env = dict(os.environ, PYTHONHASHSEED="0", PYTHONIOENCODING="utf-8", OMP_NUM_THREADS="1")
        env.pop("PYTHONPATH", None)
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=PAGE_TIMEOUT, env=env)
        except subprocess.TimeoutExpired:
            return [f"{rel}: 运行超过 {PAGE_TIMEOUT} 秒"]
        if r.returncode or "\x1e" not in r.stdout:
            return [f"{rel}: 校验进程异常退出 rc={r.returncode} {r.stderr[-300:]}"]
        return json.loads(r.stdout.rsplit("\x1e", 1)[1])

    todo = list(dict.fromkeys(a.only or [p for _, p in pages(root, cfg) if p and (root / p).is_file()]))
    errs: list[str] = []
    blocks = 0
    if not a.static_only:
        for rel in todo:
            t = (root / rel).read_text(encoding="utf-8")
            blocks += sum(1 for m in FENCE.finditer(t) if m["lang"] == "python" and not NORUN.search(t[: m.start()]))
        with ThreadPoolExecutor(a.jobs) as ex:
            for r in ex.map(job, todo):
                errs += r
    if not a.only:
        errs = static_checks(root, cfg) + errs
    for e in errs:
        print("✗", e)
    print(f"{'失败' if errs else '通过'}：{len(todo)} 页，{blocks} 个可运行代码块，{len(errs)} 个问题")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
