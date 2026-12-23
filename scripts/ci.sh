#!/usr/bin/env bash
# 唯一的 CI 入口：本地、GitHub Actions、Jenkins 都只调用这个脚本。
set -euo pipefail
cd "$(dirname "$0")/.."
# 不让宿主机的 PYTHONPATH（例如 ROS）混进来。
unset PYTHONPATH
# 设了 PYTHON 就用现成环境，否则让 uv 按 requirements.txt 现建一个。
if [ -n "${PYTHON:-}" ]; then
  run() { shift; "$PYTHON" "$@"; }
else
  run() { uv run --no-project --python 3.12 --with-requirements requirements.txt "$@"; }
fi
run python -m pytest -q tests
run python scripts/check_book.py
