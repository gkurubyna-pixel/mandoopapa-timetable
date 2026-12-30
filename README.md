# 만두파파 시간표

고등학교의 **정원·시수 계산 → 반편성·이동수업 → 두 학기 시간표**를 한 번에 만드는 무료 프로그램입니다. Windows와 macOS에서 돌아갑니다.

- 정원시수 계산기 1.4, 반편성·이동수업 5.0, 시간표 만들기 4.0을 그대로 담았습니다.
- 시간표는 판만두 알고리즘(벌점 D_clean-1)으로 만듭니다. 화면과 명령줄 모두 같습니다.
- 결과는 엔진과 따로 짠 검증기로 한 번 더 셉니다.

> 프로그램이 만든 시간표는 학교 담당자가 확인한 뒤에 쓰세요. 결과를 확인하고 쓰는 책임은 쓰는 학교에 있습니다.

## AI 에이전트로 시작하기 (깃헙 계정·git 몰라도 됨)

내 컴퓨터 폴더에서 일하는 AI 에이전트에게 맡깁니다. 빈 폴더를 하나 만들고 그 폴더에서 에이전트를 연 뒤, 아래 첫말을 그대로 붙여 넣으세요.

> https://github.com/gkurubyna-pixel/mandoopapa-timetable 공개 저장소를 이 폴더에 받아 줘. git이 없으면 https://github.com/gkurubyna-pixel/mandoopapa-timetable/archive/refs/heads/main.zip 을 받아 풀고, 풀린 폴더 안에서 작업해. AGENTS.md와 README.md를 읽고 scripts의 설치 스크립트로 설치한 뒤, 점검(doctor) 결과를 한국어로 알려 줘.

| 에이전트 | 여는 법 |
|---|---|
| Claude Code | 빈 폴더에서 터미널을 열고 `claude` |
| Codex | 빈 폴더에서 터미널을 열고 `codex` |
| Gemini | **Antigravity**에서 빈 폴더를 열고 에이전트 창에 첫말 |

- **Gemini 누리집(웹 채팅)에서는 절대 하지 마세요.** 이 일은 내 컴퓨터 폴더에서 일하는 에이전트로만 합니다.
- 다음 부탁도 한국어로 하면 됩니다. 예: "가상 학교로 시험해 줘(`demo`)", "시간표 화면 열어 줘(`gui timetable`)", "방금 만든 시간표를 `verify`로 검증해 줘".
- 학교 엑셀에는 실명이 들어 있습니다. 원본 내용을 대화에 붙이지 마세요.
- 에이전트는 [AGENTS.md](AGENTS.md)의 작업 루프(점검 → 재현 → 고침 → 시험·검증 → 다른 에이전트 검토 → 보고)를 따르고 엔진은 고치지 않습니다.

## 직접 설치

파이썬 3.12가 필요합니다([python.org](https://www.python.org/downloads/)). 3.13·3.14도 되지만 3.11 이하는 라이브러리가, 3.15 이상은 계산 엔진이 지원하지 않습니다. Windows에서는 설치할 때 "Add python.exe to PATH"를 켜세요.

| | 설치 | 실행 |
|---|---|---|
| Windows | `scripts\install.bat` 두 번 누르기 | `scripts\run.bat` |
| macOS | `scripts/install.command` 두 번 누르기 | `scripts/run.command` |

설치 스크립트는 이 폴더 안에 `.venv`를 만들고 `requirements-gui.txt`(계산 라이브러리의 정해진 판과 화면용 PySide6)를 설치한 뒤 `doctor`로 점검합니다.

## 명령

설치 뒤에는 `.venv`의 파이썬으로 실행합니다(macOS `.venv/bin/python`, Windows `.venv\Scripts\python`). `scripts/run.command 명령`·`scripts\run.bat 명령`으로 해도 같습니다.

```
python -m mandoopapa doctor                 # 설치 점검
python -m mandoopapa demo                   # 가상 학교로 끝까지 해 보기
python -m mandoopapa gui timetable          # 화면(sisu / placement / timetable)
python -m mandoopapa solve 시간표.manduy --semester 1 --seconds 1800
python -m mandoopapa verify 시간표.manduy    # 결과 검증
python -m mandoopapa report                 # 문제 신고용 보고서(이름은 넣지 않음)
```

계산 중 `Ctrl+C`를 한 번 누르면 그때까지 찾은 가장 좋은 시간표를 저장하고 끝납니다.

## 문서

[AGENTS.md](AGENTS.md) AI 지침·지도·작업 루프 · [ENGINE_SPEC.md](ENGINE_SPEC.md) 필수 조건·벌점·검증 · [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 자주 생기는 문제

## 라이선스

[GNU GPL v3.0 이상](LICENSE). 자유롭게 쓰고 고치고 나눌 수 있습니다. 고친 판을 나눌 때는 그 소스도 같은 조건으로 공개해야 합니다. 함께 쓰는 라이브러리는 [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)에 있습니다.

Copyright (C) 2026 만두파파
