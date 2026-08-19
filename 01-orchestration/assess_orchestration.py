#!/usr/bin/env python3
"""교육용 오케스트레이션 도입 진단기. 외부 패키지가 필요 없습니다."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def recommendation(score: int) -> str:
    if score <= 2:
        return "수동 체인을 유지하고 입출력 계약과 실행 로그부터 정리하세요."
    if score <= 5:
        return "경량 Python 상태 워크플로를 먼저 도입하세요."
    return "상태 그래프형 오케스트레이션을 검토할 단계입니다."


def main() -> None:
    answers = json.loads((HERE / "sample-assessment.json").read_text(encoding="utf-8"))
    score = sum(bool(value) for value in answers.values())

    print("오케스트레이션 도입 진단")
    print(f"- 충족 신호: {score}/{len(answers)}")
    print(f"- 권고: {recommendation(score)}")
    print("- 다음 행동: 프레임워크 선택 전에 상태·분기·재시도·사람 승인 지점을 그리세요.")


if __name__ == "__main__":
    main()

