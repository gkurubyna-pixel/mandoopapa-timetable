# AI 작업 지침 (Codex · Claude · Gemini 등)

이 저장소를 고치거나 문제를 고치는 AI는 이 문서를 먼저 읽고 지킨다. 사람 기여자도 같은 규칙을 따른다.

## 1. 고치면 안 되는 곳 (엔진)

아래 파일은 **공식 엔진**이다. 읽기만 하고 고치지 않는다. 고치면 `check-engine`이 "공식 배포판과 다른 수정판"이라고 표시한다.

| 자리 | 내용 |
|---|---|
| `legacy/*.py` | 원본 세 프로그램. 필수 조건, 검증, CP-SAT 모델이 들어 있다 |
| `mandu/**` | 판만두 알고리즘(벌점 D_clean, 빠른 시작, 블록 교환, 합 수선)과 그 불러오기 |
| `mandoopapa/runner.py`, `mandoopapa/integrity.py` | 계산 실행과 무결성 검사 |
| `mandoopapa/verify/` | 엔진과 따로 짠 독립 검증기 |
| `ENGINE_MANIFEST.json` | 위 파일들의 해시. 저작권자만 다시 만든다 |

특히 **필수 조건, 벌점 계산식, 검증 기준은 어떤 이유로도 바꾸지 않는다.** "시간표가 안 나온다"는 문제를 조건을 풀어서 해결하지 않는다.

## 2. 고쳐도 되는 곳

- `mandoopapa/cli.py`, `mandoopapa/examples.py`: 명령, 안내 문구, 가상 학교
- `scripts/`: 설치·실행 스크립트
- 문서(`README.md`, `TROUBLESHOOTING.md` 등)
- `tests/test_app_*.py` (엔진 회귀 시험 `tests/engine/`과 검증기 시험 `tests/test_verify.py`는 고치지 않는다. 새 경우를 더하는 것은 된다)

## 3. 사용자의 문제를 고치는 순서

1. `python -m mandoopapa doctor`로 설치 상태와 엔진 무결성을 본다.
2. `python -m mandoopapa report`로 마지막 작업의 기록을 본다. 작업 폴더의 `실행기록.txt`, `결과.json`도 볼 수 있다.
3. 원인을 [TROUBLESHOOTING.md](TROUBLESHOOTING.md)에서 찾는다. 대부분은 **입력 엑셀** 문제(시수 합 불일치, 교사 이름 오타, 교시 수 부족)다. 사용자에게 어느 시트·어느 줄을 고칠지 알려 준다.
4. 프로그램 문제라면 2장 범위 안에서만 고친다. 엔진 문제로 보이면 고치지 말고 `report` 결과를 붙여 저장소의 이슈로 올리라고 안내한다.
5. 고친 뒤 반드시 다시 확인한다.
   - `python -m mandoopapa check-engine` → "공식 배포판과 같습니다"
   - `python -m unittest tests.test_verify tests.test_app_integrity` (엔진 쪽을 건드렸다면 `tests/engine`도)
   - 시간표를 다시 만들었다면 `python -m mandoopapa verify 결과.manduy` → 종료 코드 0

## 4. 개인정보

- 학교 엑셀에는 학생·교사 실명이 들어 있다. **원본 엑셀을 열어 내용을 AI 대화에 옮기지 않는다.** 필요하면 사용자에게 먼저 묻고, 열 이름·행 수·오류 메시지처럼 이름이 없는 정보만 쓴다.
- 문제를 재현할 때는 `python -m mandoopapa demo`의 가상 학교나 이름을 바꾼 자료를 쓴다.
- 저장소, 이슈, 커밋에 실제 학교 자료를 올리지 않는다.

## 5. 결과를 믿는 기준

- 엔진의 `최종검증` 시트가 "적합"이어도 `verify`를 따로 돌린다. `verify`가 필수 위반을 하나라도 찾으면 그 시간표는 쓰지 않는다.
- `check-engine`이 수정판이라고 하면, 결과의 신뢰성은 수정한 사람이 확인해야 한다고 사용자에게 알린다.

## 6. 시험 실행

```
python -m unittest tests.test_verify tests.test_app_integrity   # 앱·검증기 시험(몇 초)
python -m unittest discover -s tests/engine -t .   # 엔진 회귀 시험(20분 남짓)
python -m unittest tests.test_verify          # 검증기만
```

계산 시험은 몇 분 걸린다. 실패를 숨기거나 기준을 낮추지 않는다. 하지 않은 시험을 했다고 쓰지 않는다.
