"""학생 선택 자료의 학년·학기별 수요. 실제 학생 정보는 확인 화면으로 보내지 않는다."""
from mandu.stem import catalog
from mandu.stem.tasks import CheckCounts, TaskError


def tags_with_closed(tags):
    tags = catalog.DEFAULT_TAGS if tags is None else tags
    return tuple(dict.fromkeys((*tags, catalog.CLOSED)))


def open_name(name, tags):
    base, suffixes = catalog.split_tags(name, tags)
    return base + "".join(f"({x})" for x in suffixes if x.strip() != catalog.CLOSED)


def prepare(projects, tags, confirmed):
    """이전 확인은 학년·학기·과목·인원이 모두 같은 동안만 유효하다."""
    pending = []
    for p in projects:
        if not p.students:
            raise TaskError("학생 명단이 비어 있습니다. 신청 인원을 확인할 수 없습니다.")
        grade = int(p.settings["target_grade"])
        if any(choices and sem not in p.subjects for st in p.students for sem, choices in st["electives"].items()):
            raise TaskError("학생 선택에 해당하는 학기의 과목 목록이 없습니다.")
        previous = p.settings.get("checked_counts", [])
        checks = []
        for sem in p.subjects:
            for name, n in p.demand(sem).items():
                row = [grade, int(sem), name, n]
                if 1 <= n <= 5:
                    checks.append(row)
                    if row not in previous and row not in pending:
                        pending.append(row)
        p.settings["checked_counts"] = checks
    if pending and confirmed != pending:
        raise CheckCounts(pending)
    for p in projects:
        _active_subjects(p, tags)


def _active_subjects(p, tags):
    # 제외 기록으로 정원·시수의 대응 행도 지운다. 실제 선택·분반이 있으면 지우지 않는다.
    excluded = p.settings.setdefault("zero_choices", {})
    for sem, subjects in p.subjects.items():
        counts = p.demand(sem)
        rooms = [room for block in p.moves.get(sem, {}).get("blocks", []) for room in block["rooms"]]
        for name in counts:
            if name not in subjects:
                raise TaskError(f"{sem}학기 학생 선택과 과목 목록이 다릅니다. 자료를 확인하세요.")
        empty = set(excluded.get(sem, [])) - set(subjects)
        changes = {}
        for name, info in list(subjects.items()):
            if not counts[name]:
                if info.get("sections") not in (None, 0) or any(r["subject"] == name for r in rooms):
                    raise TaskError(f"{sem}학기 {name}: 0명 과목에 분반이 있습니다.")
                empty.add(name)
                del subjects[name]
            elif catalog.is_closed(name, tags):
                active = open_name(name, tags)
                if active in subjects:
                    raise TaskError(f"{sem}학기 {name}: 폐강 표기를 빼면 과목명이 중복됩니다.")
                changes[name] = active
                subjects[active] = subjects.pop(name)
        if any(r["subject"] in empty for r in rooms):
            raise TaskError(f"{sem}학기 0명 과목에 분반이 있습니다.")
        if changes:
            for st in p.students:
                choices = st["electives"].get(sem)
                if choices:
                    st["electives"][sem] = [changes.get(x, x) for x in choices]
            for room in rooms:
                room["subject"] = changes.get(room["subject"], room["subject"])
            for row in p.settings["checked_counts"]:
                if row[1] == int(sem):
                    row[2] = changes.get(row[2], row[2])
        empty.difference_update(subjects)
        excluded[sem] = sorted(empty)
        if empty or changes:
            for group in p.moves.get(sem, {}).get("groups", []):
                if (any(group.get("sections", {}).get(x) for x in empty)
                        or any(x.get("subject") in empty for x in group.get("fixed", []))):
                    raise TaskError(f"{sem}학기 0명 과목의 분반과 고정 배치를 확인하세요.")
                for block in [group, *group.get("sim_groups", [])]:
                    block["subjects"] = [changes.get(x, x) for x in block["subjects"] if x not in empty]
                for key in ("sections", "max_sim"):
                    group[key] = {changes.get(x, x): v for x, v in group.get(key, {}).items() if x not in empty}
                for item in group.get("fixed", []):
                    item["subject"] = changes.get(item["subject"], item["subject"])


def check_annual(annual, semester, tags):
    for row in (annual.get("sisu_source") or {}).get("rows", []):
        if semester is not None and str(row.get("sem")) != str(semester):
            continue
        if catalog.is_closed(row.get("name"), tags_with_closed(tags)):
            if row.get("students") != 0 or isinstance(row.get("students"), bool) or row.get("actual") not in (None, 0):
                raise TaskError(f"{row.get('sem')}학기 폐강 과목의 인원과 분반 수를 확인한 뒤 다시 가져오세요.")
