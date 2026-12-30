"""이 업무의 작업 인수, 공개 가능한 결과, 파일 판별 규칙."""

CONTRACT_VERSION = 1
FILE_ARGS = {
    "timetable.new": ('sisu',),
    "timetable.import_moves": ('manduy', 'moveplan', 'links_file'),
    "timetable.assign": ('manduy',),
    "timetable.solve": ('manduy',),
}
RESULT_FIELDS = {
    "timetable.new": {'file', 'teachers'},
    "timetable.import_moves": {'choice_audit', 'choice_conflicts', 'choice_options', 'file', 'hours_unverified', 'links', 'same_subject', 'shortages', 'terms', 'unlinked', 'weekly'},
    "timetable.assign": {'attempts', 'differences', 'file', 'loads', 'moving', 'normal'},
    "timetable.solve": {'file', 'heavy', 'student_issue_count', 'student_issue_kinds', 'students', 'timetable', 'unconfirmed'},
}
FILE_FIELDS = {
    "timetable.new": ('file',),
    "timetable.import_moves": ('file',),
    "timetable.assign": ('file',),
    "timetable.solve": ('file', 'timetable'),
}
EXTENSIONS = ('.manduy', '.mandu')
SAVED = ('.manduy',)
COPY = ('.manduy',)
AUTO = ("timetable.solve",)
ANNUAL = (".manduy",)


def downloadable(path):
    if path.suffix.lower() == ".manduy":
        return True
    if path.suffix.lower() != ".xlsx" or path.name in ("후보비교.xlsx", "TABLE.xlsx", "t2.xlsx"):
        return False
    # 편성이 끝나고 작업 파일을 저장한 뒤에만 계산 폴더의 엑셀을 공개한다.
    for parent in path.parents:
        if parent.name == "편성":
            return any(p.is_file() for p in parent.parent.glob("*.manduy"))
        if parent.name == "결과":
            break
    return True


DOWNLOAD = {"timetable.solve": downloadable}


def check_count(task, value, size):
    from mandu.stem.redact import heavy_counts
    if task == "timetable.import_moves":
        # 겹치는 담당 집단별 초과를 중복 집계하지 않고 학기마다 한 번 알린다.
        weekly = sum(1 for term in value.get("weekly") or []
                     if term.get("missing") or not term.get("groups")
                     or any(g.get("excess") != 0 for g in term["groups"]))
        return (size("shortages") + size("unlinked") + size("hours_unverified")
                + size("choice_conflicts") + size("choice_audit") + size("same_subject") + weekly)
    if task == "timetable.solve":
        return size("student_issues") + sum(n > 0 for k, n in heavy_counts(value).items() if k != "lunch3")
    if task == "timetable.assign":
        return 0
    return 0


def result_value(task, value):
    from mandu.stem.redact import heavy_counts, ISSUE_KINDS
    if task == "timetable.import_moves" and "shortages" in value:
        # 기존 작업도 교사 명단 대신 인원만 공개한다.
        cleaned = []
        for item in value["shortages"]:
            row = dict(item)
            count = row.get("available", 0)
            if "teachers" in row:
                count = len(row.pop("teachers"))
            row["available"] = count if type(count) is int and count >= 0 else 0
            cleaned.append(row)
        value["shortages"] = cleaned
    if task == "timetable.solve":
        issues = value.get("student_issues") or []
        if value.get("unconfirmed"):
            value.pop("timetable", None)
        kinds = value.get("student_issue_kinds")
        value["student_issue_count"] = len(issues)
        if isinstance(kinds, dict):
            safe = {}
            for kind, n in kinds.items():
                key = kind if kind in ISSUE_KINDS else "기타"
                safe[key] = safe.get(key, 0) + (n if isinstance(n, int) else 0)
            value["student_issue_kinds"] = safe
        else:
            value["student_issue_kinds"] = {"기타": len(issues)} if issues else {}
        heavy = heavy_counts(value)
        value.pop("heavy", None)
        if heavy:
            value["heavy"] = heavy


def inspect_schedule(wb, sheets, sheet_set):
    if {"교사시간표", "반시간표", "전체 교사", "전체 반"} & sheet_set:
        return {"kind": "timetable_xlsx", "family": "timetable", "label": "시간표 결과 엑셀",
                "summary": f"시트 {len(sheets)}개 — 반편성에 다시 연결할 수 있습니다.", "next_task": "placement.read_timetable"}


def inspect_legacy(low):
    if low.endswith(".mandu"):
        return {"kind": "mandu", "family": "timetable", "label": "기존 한 학기 시간표(.mandu)",
                "summary": "시간표 작업공간으로 가져와 이어서 편성합니다.", "next_task": None}


def inspect_annual(data, low, fmt, app):
    if fmt == "mandu-annual-timetable" or ("terms" in data and "sisu_source" in data):
        return {"kind": "manduy", "family": "timetable", "label": "연간 시간표 작업 파일(.manduy)",
                "summary": f"{data.get('year') or ''}학년도 시간표 — 이동수업 반영·교사 배정·편성을 이어서 진행합니다.",
                "next_task": "timetable.import_moves"}


def inspect_moves(data, low, fmt, app):
    if "waves" in data or ("terms" in data and ".moveplan" in low):
        return {"kind": "moveplan", "family": "timetable", "label": "이동수업 계획(.moveplan)",
                "summary": "시간표 파일(.manduy)에 이동수업을 넣을 때 사용합니다.", "next_task": "timetable.import_moves"}
    if "waves" in data or "links" in data or low.endswith(".json"):
        return {"kind": "links", "family": "timetable", "label": "차수 대응표(.json)",
                "summary": "이동수업 반영 또는 시간표 재연결 시 함께 첨부합니다.", "next_task": None}


INSPECT = (
    ("sheet", 17, inspect_schedule),
    ("name", 35, inspect_legacy),
    ("json", 50, inspect_annual),
    ("json", 59, inspect_moves),
)
