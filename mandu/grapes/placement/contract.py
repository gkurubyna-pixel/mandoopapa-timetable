"""이 업무의 작업 인수, 공개 가능한 결과, 파일 판별 규칙."""

CONTRACT_VERSION = 1
FILE_ARGS = {
    "placement.import": ('students',),
    "placement.solve": ('placements',),
    "placement.export": ('placements',),
    "placement.check_relations": ('placement',),
    "placement.reassign": ('placement',),
    "placement.read_timetable": ('placements', 'timetable', 'links_file'),
}
RESULT_FIELDS = {
    "placement.import": {'files', 'report', 'students', 'subject_notes'},
    "placement.solve": {'errors', 'files', 'fixed_short', 'issues', 'unassigned', 'valid'},
    "placement.export": {'files', 'links', 'moveplan', 'report'},
    "placement.check_relations": {'files', 'input_hash', 'plans'},
    "placement.reassign": {'files', 'report'},
    "placement.read_timetable": {'blocking', 'confirmed', 'grades', 'notes', 'unresolved'},
}
FILE_FIELDS = {
    "placement.import": ('files',),
    "placement.solve": ('files',),
    "placement.export": ('files',),
}
EXTENSIONS = ('.mban', '.moveplan', '.mbrev', '.mbsep')
SAVED = ('.mban',)
COPY = ('.mban', '.moveplan')
COUNTS = ("placement.import", "placement.solve", "placement.export")


def check_count(task, value, size):
    if task == "placement.solve":
        return (0 if value.get("valid", True) else 1) + (1 if (value.get("unassigned") or 0) > 0 else 0) + size("issues") + size("fixed_short")
    if task == "placement.read_timetable":
        return 0 if value.get("confirmed", True) else max(1, int(value.get("blocking") or 0) + size("unresolved"))
    return 0


def result_value(task, value):
    from mandu.stem.redact import _safe_issue
    if task == "placement.read_timetable":
        # 학년별 이름표·학생별 시간표는 서버 안에서만 쓴다. 화면에는 학년·학생 수·문제 수준별 건수만(W-033 ①)
        grades = []
        for g in value.get("grades") or []:
            if not isinstance(g, dict):
                continue
            levels = {}
            for x in g.get("issues") or []:
                level = x.get("level") if isinstance(x, dict) and x.get("level") in ("오류", "경고", "참고") else "기타"
                levels[level] = levels.get(level, 0) + 1
            grades.append({"grade": g.get("grade"), "students": g.get("students"), "issues": levels})
        value["grades"] = grades
    if task == "placement.solve":
        value["issues"] = [_safe_issue(x) for x in value.get("issues") or []]
        value["errors"] = [_safe_issue(x) for x in value.get("errors") or []]


def inspect_students(wb, sheets, sheet_set):
    # 학생 명단 vs 일반 엑셀 구분
    ws = wb[sheets[0]]
    r1 = [str(v or "") for v in next(ws.iter_rows(min_row=1, max_row=1, values_only=True), ())]
    r2 = [str(v or "") for v in next(ws.iter_rows(min_row=2, max_row=2, values_only=True), ())]
    head_text = " ".join(r1 + r2)
    if any(k in head_text for k in ("학번", "성명", "이름", "선택")):
        return {"kind": "students", "family": "placement", "label": "학생 선택과목 명단 엑셀",
                "summary": f"시트 '{sheets[0]}' — 진급 학년과 학생 범위를 확인한 뒤 반편성 파일을 만듭니다.", "next_task": "placement.import"}


def inspect_groups(data, low, fmt, app):
    if "students" in data and "groups" in data and "settings" in data:
        g = (data.get("settings") or {}).get("target_grade")
        return {"kind": "mban", "family": "placement", "label": "반편성·이동수업 파일(.mban)",
                "summary": f"{g}학년 · 학생 {len(data.get('students') or [])}명 — 반편성 계산 또는 내보내기를 진행합니다.",
                "next_task": "placement.solve"}


INSPECT = (
    ("sheet", 23, inspect_students),
    ("json", 54, inspect_groups),
)
