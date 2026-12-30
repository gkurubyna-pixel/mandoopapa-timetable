"""두 프로그램이 만든 학생 시간표를 서로 대조한다(R06·R08).

시간표 쪽(시간표 4.0의 학생별 시간표)과 반편성 쪽(placement.read_timetable의 schedules)을
학년마다 학생 집합 → 학생별 이동수업 칸 집합 → 칸마다 과목·교사·교실 순서로 양방향 비교한다.
고정반(본반으로 옮긴 수업)은 양쪽 모두 이동수업 칸이 아니므로 여기서 빼고, 과목별 시수로 따로 확인한다.
"""


def timetable_side(term, week):
    """시간표 4.0: {학생 ID: {(요일, 교시): (과목, 교사, '학년-교실')}} — 이동수업 칸만"""
    out = {}
    for student in term["students"]:
        sid = student["id"].split(":", 1)[1]
        cells = week.get(student["id"], {})
        out[(int(student["grade"]), sid)] = {slot: (c["subject"], c["teacher"], c["room"]) for slot, c in cells.items() if c.get("kind") == "이동"}
    return out


def placement_side(back):
    """반편성 5.0(placement.read_timetable 결과): 같은 모양"""
    out, names = {}, {}
    for grade in back["grades"]:
        g = int(grade["grade"])
        names.update({(g, sid): name for sid, name in grade.get("names", {}).items()})
        for sid, cells in grade["schedules"].items():
            out[(g, sid)] = {(slot[0], int(slot[1:])): (subject, teacher, f"{g}-{room}") for slot, (subject, teacher, room) in cells.items()}
    return out, names


def compare_moving(left, right, names=None):
    """차이 목록. 비어 있으면 같다. 각 항목: 학년·학생·요일·교시와 무엇이 다른지."""
    names = names or {}
    diffs = []

    def who(key):
        return f"{key[0]}학년 {names.get(key, key[1])}"
    for key in sorted(set(left) - set(right)):
        diffs.append(f"{who(key)}: 반편성 쪽에 학생이 없음")
    for key in sorted(set(right) - set(left)):
        diffs.append(f"{who(key)}: 시간표 쪽에 학생이 없음")
    for key in sorted(set(left) & set(right)):
        a, b = left[key], right[key]
        for slot in sorted(set(a) | set(b)):
            day, period = slot
            if slot not in b:
                diffs.append(f"{who(key)} {day}{period}교시: 시간표에는 {a[slot][0]} 이동수업, 반편성에는 없음")
            elif slot not in a:
                diffs.append(f"{who(key)} {day}{period}교시: 반편성에는 {b[slot][0]} 이동수업, 시간표에는 없음")
            elif a[slot] != b[slot]:
                diffs.append(f"{who(key)} {day}{period}교시: 시간표 {'/'.join(a[slot])} ≠ 반편성 {'/'.join(b[slot])}")
    return diffs
