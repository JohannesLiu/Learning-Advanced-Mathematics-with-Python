"""校验器自身的测试：好书稿必须通过，每一种坏法都必须被抓到。"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_book.py"
GOOD = "# 一\n\n这是一段足够长的正文。\n\n```python\nx = 1 + 1\nx\n```\n\n```text\n2\n```\n"
PLOT = "\n```python\nimport matplotlib.pyplot as plt\nplt.plot([1, 2]);\n```\n"


def run(root, *args):
    r = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


@pytest.fixture
def book(tmp_path):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/book.json").write_text(json.dumps({"min_han": 5}))
    (tmp_path / "SUMMARY.md").write_text("# Summary\n\n* [一](a.md)\n")
    (tmp_path / "a.md").write_text(GOOD)
    return tmp_path


def test_good_book_passes(book):
    rc, out = run(book)
    assert rc == 0, out
    assert "1 个可运行代码块" in out


@pytest.mark.parametrize("text, expect", [
    (GOOD.replace("```text\n2", "```text\n3"), "输出与书中不一致"),
    (GOOD.replace("\n```text\n2\n```\n", ""), "有输出但书中没有写出"),
    (GOOD.replace("x = 1 + 1", "x = undefined"), "代码运行失败"),
    (GOOD.replace("x = 1 + 1", "[]:x = 2"), "残留的 []: 提示符"),
    (GOOD.replace("1 + 1", "2 \\*\\* 1"), "Markdown 转义"),
    (GOOD.replace("1 + 1", "int(‘2’)"), "中文引号"),
    (GOOD + "\n[]:x\n", "正文里有残留"),
    (GOOD + "\n![图](no.png)\n", "图片不存在"),
    (GOOD.replace("这是一段足够长的正文。", ""), "像是没写完"),
    (GOOD.replace("```python", "<!-- no-run: -->\n```python"), "no-run 没有写原因"),
    (GOOD + PLOT, "代码画了图"),
    (GOOD + PLOT + "\n![图](media/generated/a.png)\n", "缺少生成图"),
])
def test_bad_page_is_caught(book, text, expect):
    (book / "a.md").write_text(text)
    rc, out = run(book)
    assert rc == 1 and expect in out, out


def test_broken_link_and_orphan(book):
    (book / "SUMMARY.md").write_text("* [一](a.md)\n* [二](b.md)\n")
    (book / "c.md").write_text("孤立页面")
    rc, out = run(book)
    assert rc == 1 and "指向不存在的文件" in out and "c.md: 没有列进" in out


def test_update_writes_real_output_and_figure(book):
    page = GOOD.replace("```text\n2", "```text\n3") + PLOT + "\n![图](media/generated/a.png)\n"
    (book / "a.md").write_text(page)
    assert run(book)[0] == 1
    rc, out = run(book, "--update", "--only", "a.md")
    assert rc == 0, out
    assert "```text\n2\n```" in (book / "a.md").read_text()
    assert (book / "media/generated/a.png").stat().st_size > 1000
    assert run(book)[0] == 0
