"""이 업무의 작업 인수, 공개 가능한 결과, 파일 판별 규칙."""

CONTRACT_VERSION = 1
FILE_ARGS = {
    "sisu.import": ('curriculum', 'base_sisu'),
    "sisu.apply_moves": ('sisu', 'placements'),
    "sisu.report": ('sisu',),
}
RESULT_FIELDS = {
    "sisu.import": {'file', 'lost_subjects', 'report', 'review', 'rows', 'subject_notes'},
    "sisu.apply_moves": {'applied', 'candidates', 'closed', 'file', 'linked', 'missed'},
    "sisu.report": {'file', 'lines', 'total_hours', 'total_teachers', 'warnings'},
}
FILE_FIELDS = {
    "sisu.import": ('file',),
    "sisu.apply_moves": ('file',),
}
EXTENSIONS = ('.sisu',)
SAVED = ('.sisu',)
COPY = ('.sisu',)
COUNTS = ("sisu.apply_moves",)


def check_count(task, value, size):
    if task == "sisu.import":
        return size("subject_notes") + size("review")
    if task == "sisu.report":
        return size("warnings")
    if task == "sisu.apply_moves":
        return size("missed")
    return 0


def inspect_curriculum(wb, sheets, sheet_set):
    if any("전학년" in s.replace(" ", "") for s in sheets) or "선택군이수" in sheet_set:
        return {"kind": "curriculum", "family": "sisu", "label": "학교교육과정 편제표 엑셀",
                "summary": f"시트 {len(sheets)}개 — 시트와 셀·열 위치를 확인한 뒤 정원·시수를 계산합니다.", "next_task": "sisu.import"}


def inspect_default(wb, sheets, sheet_set):
    return {"kind": "curriculum", "family": "sisu", "label": "엑셀 파일(편제표 또는 명단)",
            "summary": f"시트 {len(sheets)}개 — 편제표 미리보기에서 시트와 열을 직접 지정할 수 있습니다.", "next_task": "sisu.import"}


def inspect_hours(data, low, fmt, app):
    if "정원" in app or ("rows" in data and "buckets" in data and "teachers" in data):
        return {"kind": "sisu", "family": "sisu", "label": "정원·시수 작업 파일(.sisu)",
                "summary": f"과목 {len(data.get('rows') or [])}행 · 담당 {len(data.get('buckets') or [])}개 — 정원·시수 작업공간에서 바로 열 수 있습니다.",
                "next_task": "sisu.workspace"}


INSPECT = (
    ("sheet", 20, inspect_curriculum),
    ("sheet", 31, inspect_default),
    ("json", 46, inspect_hours),
)
