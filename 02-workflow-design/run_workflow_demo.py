#!/usr/bin/env python3
"""A4→A5→A6→A8 상태 전이를 보여주는 교육용 데모."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def transition(candidate: dict) -> list[dict[str, str]]:
    events: list[dict[str, str]] = []

    state = "DRAFT"
    events.append({"state": state, "reason": "A4 후보 생성"})

    if not candidate.get("format_valid"):
        events.append({"state": "NEEDS_REWRITE", "reason": "출력 계약 위반"})
        return events

    verdicts = candidate.get("evidence_verdicts", [])
    if not verdicts or any(v != "SUPPORTED" for v in verdicts):
        events.append({"state": "NEEDS_RESEARCH", "reason": "근거 불충분 또는 충돌"})
        return events

    events.append({"state": "VERIFIED", "reason": "A5의 모든 주장-근거 통과"})

    redteam = candidate.get("redteam_verdict")
    if redteam == "DROP":
        events.append({"state": "DROPPED", "reason": "A6 기각"})
        return events
    if redteam != "PASS":
        events.append({"state": "NEEDS_REWRITE", "reason": "A6 재작성 요구"})
        return events

    events.append({"state": "REDTEAMED", "reason": "A6 의미 게이트 통과"})

    if candidate.get("material_policy_decision"):
        events.append({"state": "HUMAN_APPROVAL", "reason": "정책 우선순위에 중대한 영향"})
        if not candidate.get("human_approved"):
            return events

    events.append({"state": "PUBLISHED", "reason": "A8 종합 및 사람 승인 완료"})
    return events


def main() -> None:
    candidate = json.loads((HERE / "sample-candidate.json").read_text(encoding="utf-8"))
    print(f"워크플로 실행: {candidate['issue_id']}")
    for index, event in enumerate(transition(candidate), start=1):
        print(f"{index}. {event['state']}: {event['reason']}")


if __name__ == "__main__":
    main()

