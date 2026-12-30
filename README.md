# 만두파파 시간표

고등학교의 **정원·시수 계산 → 반편성·이동수업 → 두 학기 시간표**를 한 번에 만드는 무료 프로그램입니다.
Windows와 macOS에서 돌아갑니다.

- 정원시수 계산기 1.4, 반편성·이동수업 5.0, 시간표 만들기 4.0을 그대로 담았습니다.
- 시간표는 판만두 알고리즘(벌점 D_clean-1, 빠른 시작, 블록 교환, 합 수선)으로 만듭니다. 화면(`gui timetable`)과 명령줄 모두 같습니다.
- 결과는 엔진과 따로 짠 검증기로 한 번 더 셉니다. 교사 중복, 반 중복, 시수 불일치가 하나라도 있으면 실패로 알립니다.
- 사용법 영상: [초안](docs/video/usage-draft.mp4)

> 프로그램이 만든 시간표는 학교 담당자가 확인한 뒤에 쓰세요. 결과를 확인하고 쓰는 책임은 쓰는 학교에 있습니다.

## 미리 보기

| 설치와 점검 | 가상 학교로 끝까지 |
|---|---|
| ![설치와 점검](docs/images/01-install-doctor.png) | ![가상 학교 실행](docs/images/02-demo.png) |
| **결과 독립 검증** | **시간표 화면(계산은 판만두 알고리즘)** |
| ![독립 검증](docs/images/03-verify.png) | ![시간표 화면](docs/images/04-timetable-gui.png) |

![AI에게 도움 받기](docs/images/05-ask-ai.png)

사용법 영상 초안(3분 50초, 자막만): [docs/video/usage-draft.mp4](docs/video/usage-draft.mp4) · 대본: [docs/video/usage-draft-script.md](docs/video/usage-draft-script.md)

## 설치

파이썬 3.12가 필요합니다([python.org](https://www.python.org/downloads/)). 3.11~3.14도 되지만 3.15 이상은 계산 엔진이 아직 지원하지 않습니다. 설치할 때 Windows에서는 "Add python.exe to PATH"를 켜세요.

| | 설치 | 실행 |
|---|---|---|
| Windows | `scripts\install.bat` 두 번 누르기 | `scripts\run.bat` |
| macOS | `scripts/install.command` 두 번 누르기 | `scripts/run.command` |

설치 스크립트는 이 폴더 안에 `.venv`를 만들고 `requirements.txt`의 정해진 판을 설치합니다. 다른 프로그램의 파이썬 환경은 건드리지 않습니다.

## 쓰는 법

```
python -m mandoopapa doctor                 # 설치 점검
python -m mandoopapa demo                   # 가상 학교로 끝까지 해 보기
python -m mandoopapa gui timetable          # 화면(sisu / placement / timetable). 시간표 계산은 판만두 알고리즘
python -m mandoopapa solve 시간표.manduy --semester 1 --seconds 1800
python -m mandoopapa verify 시간표.manduy    # 결과 검증
python -m mandoopapa report                 # 문제 신고용 보고서(이름은 넣지 않음)
```

계산 중 `Ctrl+C`를 한 번 누르면 그때까지 찾은 가장 좋은 시간표를 저장하고 끝납니다.
작업 기록은 `작업/` 폴더에 쌓입니다.

## AI에게 도움 받기

Codex, Claude Code, Gemini 같은 AI에게 이 폴더를 열고 이렇게 말하면 됩니다.

> 시간표가 안 만들어져. 이 폴더의 AGENTS.md를 읽고 원인을 찾아 줘.

AI는 [AGENTS.md](AGENTS.md)의 순서(점검 → 기록 확인 → 원인 → 허용된 곳만 수정 → 다시 검증)를 따르고, 엔진은 고치지 않습니다.
학교 엑셀에는 실명이 들어 있으니, 원본 파일 내용을 AI 대화에 붙이지 마세요.

## 문서

| 문서 | 내용 |
|---|---|
| [ENGINE_SPEC.md](ENGINE_SPEC.md) | 엔진이 지키는 필수 조건, 벌점, 검증 |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | 자주 생기는 문제와 고치는 법 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 고쳐서 보내는 법 |
| [AGENTS.md](AGENTS.md) | AI 작업 지침 |
| [CHANGELOG.md](CHANGELOG.md) | 바뀐 내용 |

## 라이선스

[GNU GPL v3.0 이상](LICENSE). 자유롭게 쓰고 고치고 나눌 수 있습니다. 고친 판을 다른 사람에게 나눌 때는 그 소스도 같은 조건으로 함께 공개해야 합니다.
함께 쓰는 라이브러리는 [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)에 있습니다.

Copyright (C) 2026 만두파파
