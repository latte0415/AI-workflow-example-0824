#!/usr/bin/env python3
"""검증 결과에서 사람이 확인할 최소 주장만 Markdown으로 추출합니다."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def escalation_reasons(claim: dict, verdict_a: dict, verdict_b: dict) -> list[str]:
    reasons: list[str] = []
    tags = set(claim.get("risk_tags", []))

    if verdict_a["verdict"] != verdict_b["verdict"]:
        reasons.append("검증자 판정 불일치")
    if verdict_a["verdict"] != "SUPPORTED" or verdict_b["verdict"] != "SUPPORTED":
        reasons.append("완전 지지 아님")
    if "numeric" in tags:
        reasons.append("핵심 수치 포함")
    if "causal" in tags:
        reasons.append("인과관계 단정")
    if "policy" in tags or "current_status" in tags:
        reasons.append("정책 효력·현재 상태 판단")
    if "single_source" in tags or len(claim.get("source_ids", [])) < 2:
        reasons.append("단일 출처 의존")
    if claim.get("materiality") == "high":
        reasons.append("최종 순위·정책 판단에 중대한 영향")
    return reasons


def build_packet() -> str:
    claims = load("claims.json")
    sources = {item["source_id"]: item for item in load("sources.json")}
    verifier_a = {item["claim_id"]: item for item in load("verifier-a.json")}
    verifier_b = {item["claim_id"]: item for item in load("verifier-b.json")}

    lines = [
        "# 인간 검토 패킷",
        "",
        "> 교육용 가상 데이터입니다. 실제 정책 판단에 사용하지 마세요.",
        "",
    ]

    review_count = 0
    for claim in claims:
        a = verifier_a[claim["claim_id"]]
        b = verifier_b[claim["claim_id"]]
        reasons = escalation_reasons(claim, a, b)
        if not reasons:
            continue

        review_count += 1
        lines.extend(
            [
                f"## {claim['claim_id']}",
                "",
                f"- 주장: {claim['text']}",
                f"- 검증 A: {a['verdict']} - {a['reason']}",
                f"- 검증 B: {b['verdict']} - {b['reason']}",
                f"- 사람 확인 사유: {', '.join(reasons)}",
                "- 근거 구절:",
            ]
        )
        for source_id in claim["source_ids"]:
            source = sources[source_id]
            lines.append(f"  - {source_id} ({source['publisher']}): {source['quote']}")
        lines.extend(["- 결정: [ ] 수정  [ ] 삭제  [ ] 추가자료 요청  [ ] 통과", ""])

    lines.insert(4, f"검토 대상: {review_count}건")
    lines.insert(5, "")
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    print(build_packet(), end="")


if __name__ == "__main__":
    main()

