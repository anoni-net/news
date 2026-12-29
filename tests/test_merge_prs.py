"""tools/merge_prs.sh 等 CI 的判斷。用假的 gh 指令代替 GitHub。"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "tools" / "merge_prs.sh"

# 前 EMPTY 次查詢檢查時還沒有檢查，之後的結果由 RESULT 決定
GH = """#!/usr/bin/env bash
echo "$*" >> "$LOG"
case "$1 $2" in
  "pr view") if [[ -f "$LOG.merged" ]]; then echo "MERGED CLEAN"; else echo "OPEN BLOCKED"; fi ;;
  "pr checks")
    count=$(grep -c "^pr checks" "$LOG")
    if (( count <= EMPTY )); then echo "no checks reported on the 'x' branch" >&2; exit 1; fi
    if [[ "$*" == *--watch* ]]; then exit "$RESULT"; fi
    echo "check pending"; exit 8 ;;
  "pr merge") touch "$LOG.merged" ;;
esac
"""


def run(tmp_path: Path, empty: int, result: int) -> tuple[int, str, str]:
    (tmp_path / "bin").mkdir()
    gh = tmp_path / "bin" / "gh"
    gh.write_text(GH, encoding="utf-8")
    gh.chmod(0o755)
    log = tmp_path / "log"
    env = {**os.environ, "PATH": f"{tmp_path / 'bin'}:{os.environ['PATH']}", "LOG": str(log),
           "EMPTY": str(empty), "RESULT": str(result), "CHECK_WAIT": "0"}
    done = subprocess.run([str(SCRIPT), "410"], env=env, capture_output=True, text=True, timeout=20)
    return done.returncode, done.stdout, log.read_text(encoding="utf-8")


@pytest.mark.parametrize("empty", [0, 3])
def test_waits_until_checks_exist_then_merges(tmp_path, empty):
    code, out, log = run(tmp_path, empty, 0)
    assert code == 0 and "#410 已合併" in out
    assert "pr merge 410" in log


def test_stops_when_ci_fails(tmp_path):
    code, out, log = run(tmp_path, 0, 1)
    assert code == 1 and "CI 沒有通過" in out
    assert "pr merge" not in log


def test_stops_when_no_check_ever_appears(tmp_path):
    code, out, log = run(tmp_path, 99, 0)
    assert code == 1 and "還沒有任何檢查" in out
    assert "pr merge" not in log
