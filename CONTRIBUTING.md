# 기여 안내

고쳐 주셔서 고맙습니다. 아래만 지켜 주세요.

## 무엇을 받는가

- 받음: 안내 문구, 설치 스크립트, 문서, 명령줄 도구, 가상 학교 예제, 새 시험, 버그 신고.
- 받지 않음: 엔진(`legacy/`, `mandu/`, `mandoopapa/runner.py`, `mandoopapa/integrity.py`, `mandoopapa/verify/`)의 수정, 필수 조건·벌점식을 바꾸는 수정. 엔진 문제는 고치지 말고 이슈로 알려 주세요. 엔진 판은 저작권자만 올립니다.

## 보내기 전에

```
python -m mandoopapa check-engine        # "공식 배포판과 같습니다"
python -m unittest tests.test_verify tests.test_app_integrity   # 모두 통과
python -m unittest discover -s tests/engine -t .                # 엔진 회귀(20분 남짓, 엔진 근처를 고쳤을 때)
```

- 실제 학교 자료(학생·교사 이름, 학교 엑셀)를 커밋, 이슈, 스크린숏에 넣지 마세요. 재현은 `python -m mandoopapa demo`의 가상 학교로 해 주세요.
- 커밋 하나에 한 가지 일만 담고, 무엇을 왜 바꿨는지와 돌린 시험을 적어 주세요.
- 바뀐 내용은 `CHANGELOG.md`의 맨 위 판에 더해 주세요.

## 버그 신고

`python -m mandoopapa report`가 만든 `진단보고서.md`를 붙여 주세요. 이 보고서에는 이름이 들어가지 않지만, 올리기 전에 한 번 읽어 확인해 주세요.

## 라이선스

보내 주신 기여는 이 저장소와 같은 GPL-3.0-or-later로 배포되는 것에 동의한 것으로 봅니다.
