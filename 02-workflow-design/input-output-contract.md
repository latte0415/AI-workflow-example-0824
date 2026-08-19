# 단계별 입출력 계약 예시

## A4 이슈작성

입력:

- `signal_ids`
- `evidence_ids`
- `policy_scope`

출력:

```json
{
  "issue_id": "ISS-001",
  "title": "...",
  "claims": ["CLM-001", "CLM-002"],
  "evidence_ids": ["SRC-001", "SRC-002"],
  "policy_relevance": "high"
}
```

코드 검사:

- 필수 필드 존재
- `issue_id` 형식
- 근거 두 건 이상
- 제목 글자 수

LLM 판단:

- 이슈가 단순 기술 소개가 아닌가
- 인과 비약이 있는가
- 정책 소관에 부합하는가

## A5 근거검증

출력 판정:

- `SUPPORTED`
- `PARTIAL`
- `CONTRADICTED`
- `NOT_FOUND`

`PARTIAL`, `CONTRADICTED`, `NOT_FOUND`가 하나라도 있으면 자동 통과시키지 않습니다.

## A6 레드팀

출력 판정:

- `PASS`
- `REWRITE`
- `DROP`
- `HUMAN_REVIEW`

A6는 원문을 직접 고치지 않고 수정 지시와 실패한 게이트를 반환합니다.

