#!/usr/bin/env python3
"""세 교육용 예제가 외부 패키지 없이 실행되는지 확인합니다."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


CASES = [
    (ROOT / "01-orchestration" / "assess_orchestration.py", "상태 그래프형"),
    (ROOT / "02-workflow-design" / "run_workflow_demo.py", "PUBLISHED"),
    (ROOT / "03-evidence-verification" / "build_review_packet.py", "CLM-003"),
]


def main() -> None:
    for script, expected in CASES:
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        if expected not in completed.stdout:
            raise AssertionError(f"{script.name}: 기대 문자열 {expected!r} 없음")
        print(f"PASS {script.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

