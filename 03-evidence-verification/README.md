# 03. 반복검증과 인간 최소검증

## 학습 목표

- 같은 질문을 반복하는 것과 독립 검증을 구분합니다.
- 주장을 원자 단위로 나누고 출처 구절에 연결합니다.
- LLM 검증 결과가 충돌하거나 위험도가 높은 항목만 사람에게 전달합니다.

## 권장 검증 흐름

```text
작성 LLM
→ 주장 분해
→ 출처 원문 수집
→ 사실 추출 LLM
→ 주장-사실 대조 LLM
→ 반증 탐색 LLM
→ 숫자·날짜·URL 코드 검사
→ 인간 검토 패킷
```

## 주의

`data/`의 주장과 출처는 모두 교육용 가상 자료입니다. 실제 정책 판단에 사용하지 마세요.

## 실행

```bash
python3 03-evidence-verification/build_review_packet.py
```

기본 실행은 Markdown 검토 패킷을 표준 출력으로 보여줍니다.

코드 없이 진행하려면 `exercise.md`의 네 주장을 읽고 `templates/human-review-packet.md`에 사람이 확인할 항목만 옮긴 뒤 `example-answer.md`와 비교합니다.
