# 바뀐 내용

형식: [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/). 판 번호는 [유의적 버전](https://semver.org/lang/ko/)을 따른다.
엔진 판(`ENGINE_MANIFEST.json`의 `engine`)은 프로그램 판과 따로 적는다.

## [1.0.0] - 미공개

### 더함
- 원본 세 프로그램(정원시수 계산기 1.4, 반편성·이동수업 5.0, 시간표 만들기 4.0)을 그대로 실음.
- 시간표 계산은 판만두 알고리즘(벌점 D_clean-1, 빠른 시작, 블록 교환, 합 수선)을 씀.
- 명령줄 도구 `python -m mandoopapa`: `doctor`, `check-engine`, `demo`, `solve`, `verify`, `report`, `gui`.
- 엔진 무결성 검사(`ENGINE_MANIFEST.json`)와 엔진과 따로 짠 결과 검증기(`mandoopapa/verify`, H0 검증 불가·H1~H6).
- 엔진 회귀 시험(`tests/engine/`, 92개)과 검증기 시험(일부러 망가뜨린 결과 수십 종).
- 시간표 화면의 계산 단추도 판만두 알고리즘을 쓰도록 연결(`gui_bridge`, `engine_bridge`).
- Windows·macOS 설치·실행 스크립트(파이썬 3.11~3.14, 3.12 권장).
