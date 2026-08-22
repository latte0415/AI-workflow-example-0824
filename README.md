# AI 이슈발굴 워크플로 실습실

AI·ICT 이슈발굴 파이프라인을 예제로 사용해 다음 세 가지를 연습하는 교육용 저장소입니다.

1. 지금 오케스트레이션 프레임워크가 필요한지 판단하기
2. 긴 프롬프트를 문서·스키마·워크플로로 분리하기
3. 반복 LLM 검증 결과에서 사람이 확인할 최소 항목만 추출하기

## 강의안

- [AI 파이프라인 고도화: 에이전트 효율을 극대화하는 워크플로우 설계](docs/AI_파이프라인_고도화_에이전트_효율을_극대화하는_워크플로우_설계.pdf)
- [비개발자를 위한 처음 시작하기](START_HERE.md)
- [저장소 전체 ZIP 다운로드](https://github.com/latte0415/AI-workflow-example-0824/archive/refs/heads/main.zip)

## 5분 빠른 시작

Python 3.10 이상만 있으면 외부 패키지 없이 실행할 수 있습니다.

```bash
python3 01-orchestration/assess_orchestration.py
python3 02-workflow-design/run_workflow_demo.py
python3 03-evidence-verification/build_review_packet.py
python3 scripts/check_examples.py
```

코드를 실행하지 않아도 `templates/`의 세 문서 양식과 각 폴더의 `example-answer.md`를 바로 사용할 수 있습니다. 처음이라면 [START_HERE.md](START_HERE.md)부터 읽으세요.

## 폴더 안내

| 폴더 | 내용 | 핵심 산출물 |
|---|---|---|
| `01-orchestration/` | 프레임워크 소개와 도입 판단 | 도입 판단 체크리스트·진단 스크립트 |
| `02-workflow-design/` | A4→A5→A6→A8 워크플로 설계 | 워크플로 캔버스·입출력 계약·실행 데모 |
| `03-evidence-verification/` | 반복검증과 Human-in-the-loop | 주장-근거 데이터·검증 결과·인간 검토 패킷 |
| `templates/` | 수업 후 바로 재사용할 빈 양식 | 캔버스·프롬프트 계약·검토 패킷 |

## 실습 방식

- 모든 사례와 출처는 교육용 가상 데이터입니다.
- 특정 프레임워크 설치보다 워크플로의 상태·분기·검증 조건을 먼저 설계합니다.
- LLM의 자신감 점수만으로 통과시키지 않습니다.
- 숫자, 날짜, 인과관계, 정책 판단, 출처 충돌은 사람 검토 대상으로 올립니다.

## 권장 진행 순서

1. `01-orchestration/adoption-checklist.md`를 작성합니다.
2. `02-workflow-design/workflow-canvas.md`에서 한 개 이슈의 실행 경로를 설계합니다.
3. `02-workflow-design/run_workflow_demo.py`로 상태 전이를 확인합니다.
4. `03-evidence-verification/exercise.md`의 검증 결과를 비교합니다.
5. `build_review_packet.py`가 사람에게 넘기는 항목과 자신의 판단을 비교합니다.

## 라이선스

교육·업무 적용을 위해 자유롭게 사용할 수 있도록 MIT License로 공개합니다.
