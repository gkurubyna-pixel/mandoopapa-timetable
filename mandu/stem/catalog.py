"""과목명 입력 검사(W-039, 소유자 결정 2026-12-19 17:30경).

소유자 규칙: 편제표(정원·시수)와 학생 선택과목(반편성)을 넣는 단계에서 과목이 2022 개정 교육과정 과목명에 없으면 오류.
학교가 따로 개설한 과목은 관리자가 '별도 개설 과목' 목록에 지정해야 통과한다. 과목 이름이 다른 것은 입력 단계에서 모두 걸러진다.

- 과목 목록: mandu/data/과목목록_2022개정.json(출처·범위는 파일 안에 적음, 소유자 검토 전).
- 승인된 표기 변형: 앞쪽 괄호 머리말 '(경남온)' 같은 것(원본 프로그램의 PREFIX_RE와 같은 꼴)과 띄어쓰기 겹침만 같게 본다.
  로마 숫자·아라비아 숫자는 바꾸지 않는다(미적분1은 미적분Ⅰ이 아니다 → 오류와 함께 고칠 이름을 알려 준다).
- 꼬리표(소유자 결정): 수강신청 양식의 '물리학(폐강)', '사회문제 탐구 (등급 X)'처럼 과목명 뒤 괄호에 붙은 꼬리표 가운데
  관리자가 지정한 것(기본: 폐강, 등급 X, 성취도 X)만 떼고 검사·연결한다. 원래 이름은 그대로 둔다.
  '(폐강)'은 수강생 0명이면 폐강으로 보고, 수강생이 있으면 오류.
- 2015 개정 학년(2025학년도 이전 입학생)도 2022 목록으로 검사한다(소유자 결정: 오류). 필요하면 별도 개설 과목에 넣는다.
"""
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "과목목록_2022개정.json"
PREFIX = re.compile(r"^\s*\(([^)]{1,8})\)\s*")
SUFFIX = re.compile(r"\s*\(([^()]{1,12})\)\s*$")
DEFAULT_TAGS = ("폐강", "등급 X", "성취도 X")
CLOSED = "폐강"
ROMAN = str.maketrans({"Ⅰ": "1", "Ⅱ": "2", "Ⅲ": "3"})


@lru_cache(maxsize=1)
def catalog():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    names = {}
    for group, kinds in data["groups"].items():
        for kind, items in kinds.items():
            for name in items:
                names[name] = (group, kind)
    return data, names


def clean(name):
    return re.sub(r"\s+", " ", str(name or "")).strip()


def _tag_key(text):
    return re.sub(r"\s+", "", str(text)).lower()


def split_tags(name, tags=DEFAULT_TAGS):
    """뒤쪽 괄호 꼬리표 가운데 지정한 것만 떼어 낸다. 반환 (꼬리표 뗀 이름, [뗀 꼬리표])."""
    keys = {_tag_key(t) for t in (tags if tags is not None else DEFAULT_TAGS)}
    text, found = clean(name), []
    while True:
        m = SUFFIX.search(text)
        if not m or _tag_key(m.group(1)) not in keys:
            return text, found
        found.insert(0, clean(m.group(1)))
        text = clean(text[:m.start()])


def base(name, tags=DEFAULT_TAGS):
    """승인된 표기 변형을 뺀 이름: 지정 꼬리표 제거, 앞쪽 괄호 머리말 제거, 띄어쓰기 정리."""
    return clean(PREFIX.sub("", split_tags(name, tags)[0]))


def is_closed(name, tags=DEFAULT_TAGS):
    return any(_tag_key(t) == _tag_key(CLOSED) for t in split_tags(name, tags)[1])


def _loose(name):
    return re.sub(r"\s+", "", base(name)).translate(ROMAN).lower()


def suggest(name, limit=3):
    """고칠 이름 후보(같은 글자 다른 표기, 앞부분 일치). 후보일 뿐 자동으로 바꾸지 않는다."""
    _data, names = catalog()
    key = _loose(name)
    same = [n for n in names if _loose(n) == key]
    if same:
        return same[:limit]
    near = [n for n in names if key and (_loose(n).startswith(key) or key.startswith(_loose(n)))]
    return sorted(near, key=len)[:limit]


def entry_year(year, grade):
    try:
        return int(str(year).strip()[:4]) - int(grade) + 1
    except (TypeError, ValueError):
        return None


def check(items, year, extra=(), where="", tags=DEFAULT_TAGS, *, allow_unknown=False):
    """items: [(학년, 과목명, 위치 설명[, 수강생 수])] → (errors, notes). errors가 있으면 그 입력은 멈춘다.

    year는 기록용이다(소유자 결정으로 모든 학년을 2022 목록으로 검사한다).
    """
    data, names = catalog()
    extras = {base(x, tags) for x in extra or ()} | {clean(x) for x in extra or ()}
    errors, notes, seen = [], [], set()
    for item in items:
        grade, name, place = item[:3]
        count = item[3] if len(item) > 3 else None
        name = clean(name)
        # 같은 이름의 다른 학기·행도 인원은 각각 검사한다.
        if is_closed(name, tags):
            label = f"{where}{grade}학년 '{name}'({place})"
            if count is None and allow_unknown:
                notes.append(f"{label}: 폐강 인원 미상. 실제 신청 0명을 확인한 뒤 시간표를 만드세요.")
            elif count != 0 or isinstance(count, bool):
                unknown = count is None or isinstance(count, bool)
                reason = "수강생 수를 확인할 수 없습니다" if unknown else f"수강생이 {count}명 있습니다"
                errors.append(f"{label}: 폐강 표시인데 {reason}.")
                continue
        if not name or (grade, name) in seen:
            continue
        seen.add((grade, name))
        if base(name, tags) in names or name in extras or base(name, tags) in extras:
            continue
        hint = suggest(name)
        tip = f" — 혹시 {', '.join(hint)}?" if hint else ""
        errors.append(f"{where}{grade}학년 '{name}'({place}): 2022 개정 교육과정 과목명에 없습니다{tip}. "
                      "학교가 따로 개설한 과목이면 관리자가 '별도 개설 과목'에 넣어야 합니다(괄호 꼬리표라면 '과목 꼬리표'에 넣음).")
    return errors, notes


def info():
    data, names = catalog()
    return {"curriculum": data["curriculum"], "count": len(names), "scope": data["scope"], "source": data["source"]}
