"""과목명 입력 검사(W-039)와 수강 인원 확인."""
from mandu.stem import catalog
from mandu.stem.tasks import TaskError

from . import enrollment


def sisu_items(p):
    return [(r["grade"], r["name"], f"{r.get('sem')}학기" + (f" {r['src_row']}행" if r.get("src_row") else ""),
             r.get("students"))
            for r in p.rows if not r.get("career")]


def mban_items(p):
    grade = int(p.settings.get("target_grade") or 0)
    names, count = {}, {}
    for sem, subjects in (getattr(p, "subjects", None) or {}).items():
        for name in subjects or {}:
            names.setdefault((str(sem), name), f"{sem}학기")
    for st in p.students:
        for sem, picks in (st.get("electives") or {}).items():
            for name in picks or []:
                names.setdefault((str(sem), name), f"{sem}학기 학생 선택")
                key = (str(sem), name)
                count[key] = count.get(key, 0) + 1
    return [(grade, key[1], place, count.get(key, 0)) for key, place in names.items()]


def check_names(items, year, extra, where, tags=None, *, allow_unknown=False):
    """2022 개정 과목명(+별도 개설 과목)에 없으면 멈춘다(지정 꼬리표는 떼고 본다). 반환 notes."""
    errors, notes = catalog.check(items, year, extra, where, catalog.DEFAULT_TAGS if tags is None else tags,
                                  allow_unknown=allow_unknown)
    if errors:
        more = f"\n그 밖에 {len(errors) - 30}건" if len(errors) > 30 else ""
        raise TaskError("과목명을 확인해야 해서 멈췄습니다(파일은 바꾸지 않았습니다).\n" + "\n".join(errors[:30]) + more)
    return notes


def check_sisu(p, extra, where, tags, *, allow_unknown=False):
    tags = enrollment.tags_with_closed(tags)
    for row in p.rows:
        if catalog.is_closed(row["name"], tags) and row.get("actual") not in (None, 0):
            raise TaskError(f"{row['grade']}학년 {row['sem']}학기: 폐강 과목에 분반이 있습니다.")
    return check_names(sisu_items(p), p.settings.get("year"), extra, where, tags,
                        allow_unknown=allow_unknown)


def prepare_choices(projects, tags, extra, checked_counts):
    tags = enrollment.tags_with_closed(tags)
    for p in projects:
        items = [(g, enrollment.open_name(name, tags) if n and catalog.is_closed(name, tags) else name, place, n)
                 for g, name, place, n in mban_items(p)]
        check_names(items, p.settings.get("school_year"), extra, "학생 명단 ", tags)
    enrollment.prepare(projects, tags, checked_counts)
