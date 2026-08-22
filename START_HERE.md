# 처음 시작하기

이 저장소는 **코드를 실행하지 않아도** 사용할 수 있습니다. 먼저 문서 양식으로 업무를 설계하고, 필요할 때만 Python 예제로 상태 전이를 확인하세요.

## 1. 파일 내려받기

1. 저장소 화면에서 초록색 `Code` 버튼을 누릅니다.
2. `Download ZIP`을 선택합니다.
3. 내려받은 ZIP 파일의 압축을 풉니다.
4. 압축을 푼 폴더에서 이 문서와 `README.md`를 엽니다.

직접 다운로드: <https://github.com/latte0415/AI-workflow-example-0824/archive/refs/heads/main.zip>

## 2. 코드 없이 시작하기

아래 세 파일을 복사해 자신의 업무 사례로 채우면 됩니다.

| 하고 싶은 일 | 사용할 파일 | 첫 번째로 채울 칸 |
|---|---|---|
| 단계와 실패 경로 설계 | `templates/workflow-canvas.md` | 단계·입력·출력 |
| 프롬프트 책임 분리 | `templates/prompt-contract.md` | 역할·필수 입력·판정값 |
| 사람 검토량 줄이기 | `templates/human-review-packet.md` | 주장·원문 구절·확인 사유 |

Markdown 파일은 메모장, VS Code, GitHub 화면에서 열 수 있습니다. 내용 전체를 복사해 사용하는 AI 도구에 붙여넣고 “우리 업무 사례로 한 칸씩 질문해 달라”고 요청해도 됩니다.

## 3. Python 예제 실행하기 — 선택 사항

Python 3.10 이상이 설치되어 있다면 터미널에서 압축을 푼 폴더로 이동한 뒤 실행합니다.

macOS:

```bash
cd ~/Downloads/AI-workflow-example-0824-main
python3 01-orchestration/assess_orchestration.py
python3 02-workflow-design/run_workflow_demo.py
python3 03-evidence-verification/build_review_packet.py
```

Windows PowerShell:

```powershell
cd "$HOME\Downloads\AI-workflow-example-0824-main"
python 01-orchestration/assess_orchestration.py
python 02-workflow-design/run_workflow_demo.py
python 03-evidence-verification/build_review_packet.py
```

외부 패키지나 API 키는 필요하지 않습니다. 실행이 어렵다면 코드를 읽지 말고 각 폴더의 `README.md`와 `example-answer.md`만 확인해도 수업을 따라갈 수 있습니다.

## 4. 추천 순서

1. `01-orchestration/sample-assessment.json`의 `true/false`를 바꾸어 도입 수준을 진단합니다.
2. `02-workflow-design/workflow-canvas.md`에 현재 업무 단계 하나를 적습니다.
3. `02-workflow-design/sample-candidate.json`의 값을 바꾸어 실패 경로를 확인합니다.
4. `03-evidence-verification/exercise.md`에서 사람이 볼 주장만 고릅니다.
5. `templates/`의 빈 양식을 복사해 실제 업무용 버전을 만듭니다.

## 5. 자주 막히는 지점

- `python` 명령이 없으면 macOS에서는 `python3`를 시도합니다.
- 폴더 이름에 공백이 있으면 경로를 따옴표로 감쌉니다.
- JSON 파일을 수정한 뒤 쉼표가 빠지면 실행 오류가 납니다. 오류가 나면 원본 파일로 되돌리고 한 값씩 바꿉니다.
- 예제의 주장과 출처는 교육용 가상 데이터입니다. 실제 정책 판단에 그대로 사용하지 않습니다.

