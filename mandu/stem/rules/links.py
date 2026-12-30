"""세 프로그램 사이의 연결을 번호(ID)로 맞추는 곳. 원본 파일은 고치지 않는다.

1. wave_map / load_wave_map   내보낸 .moveplan의 행마다 원본 차수 ID·교실 구성을 적은 대응표(D3)
2. merge_split_rows           같은 원본 차수에서 나눠 보낸 행만 한 차수로 되돌린다(R03)
3. resolve_hours              학년·학기 기본, 그룹, 차수별 학점 중 가장 구체적인 값을 쓴다(R02, D4)
4. allow_same_subject         같은 과목 교실이 여럿인 차수를 시간표가 '과목 중복'으로 거부하지 않게 한다
5. teacher_shortages          동시에 열리는 교실을 맡을 교사가 모자란 묶음을 찾는다(R05)
6. mark_fixed                 보낼 때 고정반이었던 칸만 돌려받을 때도 고정반으로 본다(R04)
7. match_by_id                완성 시간표를 차수 ID로 반편성에 돌려준다. 근거가 없으면 미해결로 남긴다(R01)
"""
import copy
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

MAP_FORMAT = "mandoo-pan-wave-map"


class LinkError(ValueError):
    """사용자가 확인하거나 입력을 고쳐야 하는 연결 문제."""


# ------------------------------------------------------------ 1. 차수 대응표
def _digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def wave_map(placement, projects, moveplan):
    """우리가 방금 만든 .moveplan과 원본 .mban의 차수표로 대응표를 만든다.

    반편성 5.0은 차수 하나를 `학년:묶음:차수` ID로 보내고, 같은 과목 교실이 여럿이면 `…:1`, `…:2` 행으로 나눈다.
    어느 행이 어느 원본 차수인지는 보내는 순간에만 확실히 알 수 있으므로 여기서 기록한다.
    """
    data = json.loads(Path(moveplan).read_text(encoding="utf-8"))
    origins = {}                                   # (학기, 원본 ID) → 원본 차수 정보
    for p in projects:
        grade = int(p.settings.get("target_grade") or 2)
        for sem in p.semesters:
            for block in placement.blocks_of(p, sem):
                origin = f"{grade}:{block.get('mgroup') or 'M'}:{block['label']}"
                origins[str(int(sem)), origin] = {
                    "origin": origin, "grade": grade, "group": block.get("mgroup") or "M", "label": block["label"],
                    "rooms": sorted([int(e["room"]), placement.subject_key(e["subject"])] for e in block["rooms"]),
                    "fixed": sorted(int(e["room"]) for e in block["rooms"] if e.get("fixed"))}
    rows = {}
    for sem, part in data.get("terms", {}).items():
        for wave in part.get("waves", []):
            hits = [o for (s, o) in origins if s == str(int(sem)) and (wave["id"] == o or wave["id"].startswith(o + ":")
                                                                    and wave["id"][len(o) + 1:].isdigit())]
            if len(hits) != 1:
                raise LinkError(f"{sem}학기 {wave['label']}: 이동수업 행이 어느 차수에서 나왔는지 정할 수 없습니다.")
            info = origins[str(int(sem)), hits[0]]
            rows[f"{sem}|{wave['id']}"] = dict(info, fixed_sent=sorted(int(s["room"]) for s in wave["sections"] if s.get("fixed")))
    return {"format": MAP_FORMAT, "schema": 1, "moveplan": Path(moveplan).name, "sha256": _digest(moveplan), "rows": rows}


def load_wave_map(path, moveplan=None):
    """대응표를 읽는다. moveplan을 주면 그 파일에서 만든 대응표인지 확인한다."""
    if not path:
        return None
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("format") != MAP_FORMAT or data.get("schema") != 1:
        raise LinkError("차수 대응표 파일이 아닙니다.")
    if moveplan and data["sha256"] != _digest(moveplan):
        raise LinkError("차수 대응표가 이 이동수업 파일에서 만든 것이 아닙니다. 이동수업 파일을 다시 내보내세요.")
    return data


def _origin(wave_map, sem, wave_id):
    if not wave_map:
        return None
    row = wave_map["rows"].get(f"{sem}|{wave_id}")
    return row["origin"] if row else None


# ------------------------------------------------------------ 2. 나눈 행 되돌리기
def merge_split_rows(waves, students, wave_map=None, sem="1"):
    """같은 시간(sync)에 참여 반이 겹치는 행을 정리한다.

    - 대응표상 같은 원본 차수의 행이면 하나로 합친다. 합친 차수의 ID는 원본 차수 ID다. 분반 ID는 그대로다.
    - 원본이 다르거나 근거(대응표)가 없으면 합치지 않고 오류로 알린다. 참여 반이 겹친다는 이유만으로 합치지 않는다.
    - 참여 반이 겹치지 않는 행(반 묶음별로 따로 움직이는 행)은 그대로 둔다.
    반환 (waves, students). 입력은 바꾸지 않는다.
    """
    groups = []
    for wave in waves:
        homes = set(wave["participants"])
        same = [g for g in groups if g[0]["grade"] == wave["grade"] and g[0]["sync"] == wave["sync"]
                and any(homes & set(x["participants"]) for x in g)]
        for g in same:
            groups.remove(g)
        groups.append([x for g in same for x in g] + [wave])
    order = {w["id"]: i for i, w in enumerate(waves)}
    groups = [sorted(g, key=lambda w: order[w["id"]]) for g in groups]
    groups.sort(key=lambda g: order[g[0]["id"]])
    merged, target = [], {}
    for rows in groups:
        wave = copy.deepcopy(rows[0])
        if len(rows) > 1:
            origins = {_origin(wave_map, sem, r["id"]) for r in rows}
            labels = ", ".join(r["label"] for r in rows)
            if None in origins:
                raise LinkError(f"{sem}학기 {wave['grade']}학년 {labels}: 같은 시간에 같은 반이 참여하는 행입니다. "
                                "같은 차수를 나눈 것인지 알 수 있는 차수 대응표가 없어 합치지 않았습니다. 이동수업 파일을 이 프로그램에서 다시 내보내세요.")
            if len(origins) > 1:
                raise LinkError(f"{sem}학기 {wave['grade']}학년 {labels}: 서로 다른 차수가 같은 시간에 같은 반을 쓰고 있습니다. 이동수업 표를 확인하세요.")
            if len({r["hours"] for r in rows}) > 1:
                raise LinkError(f"{sem}학기 {wave['grade']}학년 {labels}: 같은 차수에서 나눈 행의 학점이 서로 다릅니다.")
            row = wave_map["rows"][f"{sem}|{rows[0]['id']}"]
            wave["id"], wave["label"] = row["origin"], row["label"]
            wave["participants"] = sorted({c for r in rows for c in r["participants"]})
            wave["sections"] = sorted((copy.deepcopy(s) for r in rows for s in r["sections"]), key=lambda s: int(s["room"]))
        merged.append(wave)
        target.update({r["id"]: wave["id"] for r in rows})
    if len({w["id"] for w in merged}) != len(merged):
        raise LinkError("이동 차수 번호가 겹칩니다. 이동수업 파일을 다시 만드세요.")
    people = copy.deepcopy(students)
    for person in people:
        moved = {}
        for wave_id, section_id in person.get("assignments", {}).items():
            key = target.get(wave_id, wave_id)
            if key in moved:
                raise LinkError(f"{person['name']}: 같은 시간에 두 강좌가 배정되어 있습니다.")
            moved[key] = section_id
        person["assignments"] = moved
    return merged, people


# ------------------------------------------------------------ 3. 학점
def resolve_hours(spec, sem, waves, wave_map=None):
    """차수마다 시간표 담당자가 정한 학점을 고른다. 가장 구체적인 값이 이긴다: 차수 > 그룹 > 학년 > 학기 기본값.

    spec 형식(모두 가능):
      4                                    모든 학기·차수 4학점
      {"1": 4, "2": 3}                     학기마다 한 값
      {"1": {"default": 4, "grades": {"2": 3}, "groups": {"M1a2": 2}, "waves": {"2:M1a2:A": 3}}, "2": ...}
    차수 키는 원본 차수 ID(대응표의 origin, 합친 뒤 차수 ID와 같음), 그룹 키는 반편성의 이동 그룹 ID다.
    반환 {차수 ID: (학점, 근거)}. 값이 없거나 범위 밖이면 LinkError로 모두 알려 준다.
    """
    part = spec.get(sem, spec.get(int(sem))) if isinstance(spec, dict) else spec
    if not isinstance(part, dict):
        part = {"default": part}
    out, problems = {}, []
    for wave in waves:
        origin = _origin(wave_map, sem, wave["id"]) or wave["id"]
        group = (wave_map["rows"][f"{sem}|{wave['id']}"]["group"] if wave_map and f"{sem}|{wave['id']}" in wave_map["rows"]
                 else wave["id"].split(":")[1] if wave["id"].count(":") >= 2 else None)
        where = f"{sem}학기 {wave['grade']}학년 {wave['label']}"
        for value, basis in ((part.get("waves", {}).get(origin), "차수"), (part.get("groups", {}).get(group), "그룹"),
                             (part.get("grades", {}).get(str(wave["grade"])), "학년"), (part.get("default"), "학기 기본값")):
            if value is not None:
                break
        else:
            problems.append(f"{where}: 학점을 정하지 않았습니다.")
            continue
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
            problems.append(f"{where}: 학점 '{value}'은(는) 1~5 정수여야 합니다({basis}).")
            continue
        out[wave["id"]] = (value, basis)
    by_sync = defaultdict(set)
    for wave in waves:
        if wave["id"] in out:
            by_sync[wave["sync"]].add((wave["grade"], wave["label"], out[wave["id"]][0]))
    for rows in by_sync.values():
        if len({h for _g, _l, h in rows}) > 1:
            names = ", ".join(f"{g}학년 {lab} {h}학점" for g, lab, h in sorted(rows))
            problems.append(f"{sem}학기 {names}: 같은 시간에 움직이는 차수의 학점이 다릅니다. 남는 시간을 어떻게 둘지 정해야 합니다.")
    if problems:
        raise LinkError("\n".join(problems))
    return out


# ------------------------------------------------------------ 4. 같은 과목 교실
def same_subject_waves(waves):
    """같은 과목 분반이 둘 이상인데 처리 방법을 아직 정하지 않은 차수: [{grade, label, subject, rooms}]"""
    out = []
    for wave in waves:
        rooms = defaultdict(list)
        for section in wave["sections"]:
            name = str(section.get("subject") or "").strip()
            if name:                                        # 과목을 고르지 않은 분반은 겹침이 아니다(원본과 같음)
                rooms[name].append(section["room"])
        out += [{"grade": wave["grade"], "label": wave["label"], "subject": name, "rooms": found}
                for name, found in rooms.items() if len(found) > 1 and name not in (wave.get("same_subject_ok") or [])]
    return out


def allow_same_subject(timetable):
    """한 차수에 같은 과목 교실이 둘 이상이어도 받는다. 교실 중복·교사 중복·학생 배정 검사는 원본 그대로 남는다."""
    timetable.wave_subject_issues = lambda wave: []


# ------------------------------------------------------------ 5. 교사 부족
def teacher_shortages(timetable, term):
    """같은 시간에 열리는 이동수업 교실마다 서로 다른 교사를 붙일 수 있는지 본다(고정반은 시간이 자유로우므로 뺀다).

    교사를 가장 많이 배치한 경우(최대 매칭)를 기준으로, 교사를 서로 다투는 교실끼리 한 묶음으로 요약한다.
    반환: [{grade, label, subjects, rooms, teachers, short, message}] — 비어 있으면 충분함.
    """
    groups = defaultdict(list)
    for wave in timetable.effective_moving_waves(term["waves"]):
        groups[wave["sync"]] += [(wave, section) for section in wave["sections"]]
    registered = {t["name"] for t in term["roster"] if t["name"]}
    out = []
    for rooms in groups.values():
        able = [set(timetable.teachers_for(s["subject"], s["bucket"], term["roster"], term["extras"].get(s["id"], []))) & registered
                for _wave, s in rooms]
        room_of, teacher_of = {}, {}

        def place(i, seen):
            for name in sorted(able[i] - seen):
                seen.add(name)
                if name not in room_of or place(room_of[name], seen):
                    room_of[name], teacher_of[i] = i, name
                    return True
            return False

        for i in range(len(rooms)):
            place(i, set())
        free = [i for i in range(len(rooms)) if i not in teacher_of]
        if not free:
            continue
        # 남은 교실에서 교사를 거쳐 닿는 교실들 = 교사가 모자란 곳. 교사를 함께 쓰는 것끼리 묶는다.
        reach, names = set(free), set()
        queue = list(free)
        while queue:
            for name in able[queue.pop()]:
                names.add(name)
                other = room_of.get(name)
                if other is not None and other not in reach:
                    reach.add(other)
                    queue.append(other)
        parent = {i: i for i in reach}

        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i
        for name in names:
            linked = [i for i in reach if name in able[i]]
            for i in linked[1:]:
                parent[root(i)] = root(linked[0])
        parts = defaultdict(set)
        for i in reach:
            parts[root(i)].add(i)
        for part in parts.values():
            people = set().union(*(able[i] for i in part))
            short = len(part) - len(people)
            if short <= 0:
                continue
            subjects = dict(Counter(rooms[k][1]["subject"] for k in sorted(part)))
            grades = sorted({rooms[k][0]["grade"] for k in part})
            labels = sorted({rooms[k][0]["label"] for k in part})
            text = ", ".join(f"{s} {n}교실" for s, n in subjects.items())
            unknown = sorted({rooms[k][1]["subject"] for k in part if rooms[k][1].get("bucket") == "교과 미지정"})
            head = f"{'·'.join(map(str, grades))}학년 {'·'.join(labels)}차"
            if unknown:
                # W-037: 교과가 없어 맡을 교사를 못 찾는 것이지 교사 수가 모자란 것이 아니다
                message = (f"{head}: {', '.join(unknown)}은(는) 교과 미지정입니다(정원·시수 과목과 연결되지 않음). "
                           "교사 부족이 아니라 과목 연결 문제입니다. 이동수업 가져오기 결과의 '연결 안 된 과목'을 확인하세요.")
            else:
                message = (f"{head}: 같은 시간에 {text}이(가) 열려 교사 {len(part)}명이 "
                           f"필요하지만 맡을 수 있는 교사는 {len(people)}명입니다(부족 {short}명). 차수를 나누거나 고정반으로 만드세요.")
            out.append({"grade": grades, "label": labels, "subjects": subjects, "rooms": len(part), "teachers": sorted(people),
                        "short": short, "kind": "교과 미지정" if unknown else "교사 부족", "message": message})
    return out


# ------------------------------------------------------------ 6. 고정반 표시
def mark_fixed(placement, project, sem, wave_map=None):
    """시간표로 보낼 때 고정반이었던 칸만 돌려받을 때도 고정반으로 본다(메모리의 project만 바꾼다).

    대응표가 있으면 보낸 그대로를 따른다. 없으면 원본 규칙(고정반 금지 묶음은 제외한 '반 전원 수강' 칸)을 쓴다.
    """
    grade = int(project.settings.get("target_grade") or 2)
    if wave_map:
        sent = defaultdict(set)
        for key, row in wave_map["rows"].items():
            if key.split("|", 1)[0] == str(int(sem)) and row["grade"] == grade:
                sent[row["label"]] |= set(row["fixed_sent"])
        homes = {(label, room) for label, rooms in sent.items() for room in rooms}
    else:
        homes = placement.home_only_rooms(project, sem)
    for block in placement.blocks_of(project, sem):
        for entry in block["rooms"]:
            if not entry.get("fixed") and (block["label"], int(entry["room"])) in homes:
                entry["fixed"] = int(entry["room"])


# ------------------------------------------------------------ 7. 시간표 → 반편성
def connection_records(placement, path):
    book = placement.openpyxl.load_workbook(path, data_only=True, read_only=True)
    try:
        return placement._tt_json_waves(book), read_subject_links(book)
    finally:
        book.close()


def fixed_subject_view(placement, project, sem, parsed, wave_map, records, unresolved=None):
    """같은 원본 차수의 이동반 또는 형식 3에서 확인한 과목 짝만 고정반 대조용 사본에 적용한다."""
    known, source = records

    def reject():
        if unresolved is not None:
            unresolved.append("고정반 연결 기록과 대응표·본반 수업이 일치하지 않습니다. 원본 파일을 확인하세요.")
        return parsed

    if FIXED in source and (not wave_map or any(str(r["semester"]) != sem for r in source[FIXED])):
        return reject()
    if not wave_map or not source or DAMAGED in source:
        return parsed
    grade = int(project.settings.get("target_grade") or 2)
    rows = [r for key, r in wave_map["rows"].items()
            if key.startswith(f"{sem}|") and r["grade"] == grade]
    sent = {(r["origin"], room) for r in rows for room in r["fixed_sent"]}
    aliases = defaultdict(set)
    for (g, _), (wave, _, sections) in known.items():
        if g != grade:
            continue
        origin = _origin(wave_map, sem, wave) or wave
        for room, (course, _) in sections.items():
            original = source.get(f"{wave}|{room}")
            if original and course:
                aliases[origin, original].add((room, course))

    # 차수와 교실 구성이 다른 파일, 이름이 중복되는 짝, 대응표에 없는 고정반은 추정하지 않는다.
    fixed = {(r["origin"], r["room"]): r for r in source.get(FIXED, []) if r["grade"] == grade}
    replacements = defaultdict(dict)
    for block in placement.blocks_of(project, sem):
        origin = f"{grade}:{block.get('mgroup') or 'M'}:{block['label']}"
        rooms = {int(r["room"]): r for r in block["rooms"]}
        shape = sorted([n, placement.subject_key(r["subject"])] for n, r in rooms.items())
        if not any(r["origin"] == origin and r["rooms"] == shape for r in rows):
            continue
        for room, entry in rooms.items():
            if not entry.get("fixed") or (origin, room) not in sent:
                continue
            original = entry["subject"]
            evidence = aliases[origin, original]
            saved = fixed.pop((origin, room), None)
            if saved:
                home = f"{grade}-{saved['home']}"
                lessons = parsed["class_map"].get(home, {}).values()
                if (evidence or saved["source"] != original or saved["rooms"] != shape
                        or saved["home"] != int(entry["fixed"])
                        or not any(r["origin"] == origin and r["rooms"] == shape and room in r["fixed_sent"]
                                   for r in rows)
                        or not any(placement.parse_subject_teacher(raw)[0] == saved["course"] for raw in lessons)):
                    return reject()
                course = saved["course"]
            else:
                if not evidence or any(rooms.get(n, {}).get("subject") != original or rooms[n].get("fixed")
                                       for n, _ in evidence):
                    continue
                targets = {name for _, name in evidence}
                if len(targets) != 1:
                    continue
                course = targets.pop()
            mapping = replacements[f"{grade}-{int(entry['fixed'])}"]
            if mapping.setdefault(course, original) != original:
                return reject()
    if fixed:
        return reject()

    classes = parsed["class_map"].copy()
    for home, mapping in replacements.items():
        if home not in classes:
            continue
        row = classes[home].copy()
        for slot, raw in row.items():
            subject, teacher = placement.parse_subject_teacher(raw)
            if subject in mapping:
                row[slot] = mapping[subject] + ("\n" + teacher if teacher else "")
        classes[home] = row
    return dict(parsed, class_map=classes)


def match_by_id(placement, path, notes, unresolved, wave_map=None, records=None):
    """placement.match_timetable 대신 쓸 함수를 만든다. 완성 시간표에 숨은 '연간이동구조'의 차수 ID로 맞춘다.

    - ID가 맞는 코드는 그대로 잇는다. 하나가 안 맞아도 나머지를 다시 계산하지 않는다.
    - 안 맞는 코드는 대응표의 교실 구성으로 같은 차수를 하나만 찾을 수 있을 때만 잇는다(차수 이름이 바뀐 경우).
      못 찾으면 unresolved에 남기고 연결하지 않는다. 과목 조합으로 추정하지 않는다.
    - 서로 다른 원본 차수가 같은 차수로 이어지면 둘 다 잇지 않고 unresolved에 남긴다(같은 원본의 여러 코드는 정상).
    - ID가 전혀 없는 시간표는 원본처럼 과목 조합으로 맞추되 확정하지 않는다(W-005 L1). 대응표를 함께 받았다면
      통합판이 만든 시간표의 ID가 지워진 것이므로 잇지 않고 unresolved에 남긴다. 대응표가 없으면 바깥에서 만든
      엑셀일 수 있으므로 추정 결과를 보여 주되 unresolved에 '직접 확인' 항목을 남겨 확정을 막는다.
    """
    original = placement.match_timetable
    known, source = records or connection_records(placement, path)
    damaged = source.get(DAMAGED)

    def note(text, bucket=notes):
        if text not in bucket:
            bucket.append(text)

    def match(project, sem, meta):
        grade = int(project.settings.get("target_grade") or 2)
        sem = str(int(sem))
        if damaged:             # W-039: 기록이 깨졌으면 원래 이름 대조를 믿을 수 없다 → 잇지 않고 확정을 막는다
            note(f"시간표 결과의 과목 연결 기록이 손상되었습니다({damaged}). 확정하지 않습니다. 시간표를 다시 편성해 결과를 새로 만드세요.",
                 unresolved)
            return {c: None for g, c in meta["codes"] if g == grade}, {}, {}
        blocks = [b for b in placement.blocks_of(project, sem) if not b.get("outside")]
        codes = sorted(c for g, c in meta["codes"] if g == grade)
        if not codes:           # 이 학년에 시간표의 이동수업 코드가 없다(모두 고정반 등). 이을 차수가 없다
            return original(project, sem, meta)
        if not any((grade, c) in known for c in codes):
            if wave_map:
                note(f"{grade}학년 {sem}학기: 시간표에 차수 ID(연간이동구조)가 없습니다. 대응표와 함께 쓴 시간표라면 파일이 손상되었거나 "
                     "다른 시간표입니다. 통합판에서 만든 시간표 결과를 다시 고르세요.", unresolved)
                return {c: None for c in codes}, {}, {}
            note(f"{grade}학년 {sem}학기: 시간표에 차수 ID가 없어 과목 조합으로 추정해 이었습니다. 학생 시간표를 직접 확인한 뒤에 확정하세요.",
                 unresolved)
            same = defaultdict(list)
            for b in blocks:
                same[tuple(sorted(placement.subject_key(e["subject"]) for e in b["rooms"]))].append(b["label"])
            for labels in same.values():
                if len(labels) > 1:
                    note(f"{grade}학년 {sem}학기: {', '.join(labels)}차는 과목이 똑같아 시간표와 바르게 이어졌는지 확인할 수 없습니다. 직접 확인하세요.")
            return original(project, sem, meta)
        by_id = {f"{grade}:{b.get('mgroup') or 'M'}:{b['label']}": b for b in blocks}
        shape = {}
        for b in blocks:
            key = (b.get("mgroup") or "M", tuple(sorted((int(e["room"]), placement.subject_key(e["subject"])) for e in b["rooms"])))
            shape.setdefault(key, []).append(b)
        rows = (wave_map or {}).get("rows", {})
        recorded = {row["origin"]: row for k, row in rows.items() if k.split("|", 1)[0] == sem}
        origins = {}
        for code in codes:
            wave_id = known.get((grade, code), ("",))[0]
            origins[code] = (wave_id, rows.get(f"{sem}|{wave_id}", {}).get("origin", wave_id))   # 합치지 않은 분할 행은 대응표로 원본 차수를 찾는다
        found, owner = {}, {}
        # ID가 그대로 맞는 차수를 먼저 고정하고, 이름이 바뀐 차수는 남은 차수에서만 찾는다(W-005 L3)
        for code in sorted(codes, key=lambda c: origins[c][1] not in by_id):
            wave_id, origin = origins[code]
            block = by_id.get(origin)
            if block is None and origin in recorded:
                row = recorded[origin]
                hits = [b for b in shape.get((row["group"], tuple(tuple(x) for x in row["rooms"])), []) if owner.get(b["label"], origin) == origin]
                block = hits[0] if len(hits) == 1 else None
                if block is not None:
                    note(f"{grade}학년 {sem}학기 {row['label']}차 → {block['label']}차: 이름이 바뀐 차수를 교실 구성으로 이었습니다.")
            if block is not None and owner.setdefault(block["label"], origin) != origin:
                note(f"{grade}학년 {sem}학기 코드 {code}: 다른 차수({origin})가 이미 {block['label']}차로 이어져 있어 잇지 않았습니다.", unresolved)
                block = None
            if block is None:
                note(f"{grade}학년 {sem}학기 코드 {code}: 시간표의 차수({wave_id or '없음'})를 이동수업 표에서 찾지 못했습니다.", unresolved)
            found[code] = block
        times = Counter()
        for wave in meta["waves"]:
            if wave["grade"] == grade:
                times.update(wave.get("code_hours") or {c: 1 for c in wave["codes"]})
        rooms, hours = {}, Counter()
        for code, block in found.items():
            if block is None:
                continue
            sections = known[(grade, code)][2]
            hours[block["label"]] += times[code] or 1
            for entry in block["rooms"]:
                room = int(entry["room"])
                subject, teacher = sections.get(room, ("", ""))
                subject = source.get(f"{known[(grade, code)][0]}|{room}", subject)   # W-037: 시간표 과목으로 이은 분반은 반편성의 원래 이름으로 대조
                if placement.subject_key(subject) == placement.subject_key(entry["subject"]):
                    rooms[(block["label"], room, code)] = (room, teacher)
                    rooms.setdefault((block["label"], room), (room, teacher))
                elif not entry.get("fixed"):
                    note(f"{grade}학년 {sem}학기 {block['label']}차 {room}교실: 이동수업 표는 {entry['subject']}, 시간표는 {subject or '없음'}입니다. "
                         "시간표를 만든 뒤 이동수업이 바뀌었습니다.", unresolved)
        return {code: (block["label"] if block else None) for code, block in found.items()}, rooms, dict(hours)

    return match


# ------------------------------------------------------------ 7. 과목 연결 기록(W-037, W-039 여러 칸 형식)
LINK_SHEET = "과목연결"
CHUNK = 30000            # 엑셀 한 칸은 32,767자까지다. 넘으면 잘려 기록이 깨진다(W-038)
DAMAGED = "__손상__"
FIXED = "__fixed_links__"  # 이동반 키는 항상 '차수|교실' 형식이다.


def capture_fixed_links(term, sem, grades, waves, wave_map, linked):
    """본반으로 분리되기 전에 같은 원본 차수에 이동반 근거가 없는 짝만 보존한다."""
    records = [r for r in _fixed_records(term) if r["grade"] not in grades]
    if wave_map:
        basis = {(x["grade"], x["subject"], x["course"]): x["basis"] for x in linked}
        sections = [(_origin(wave_map, sem, w["id"]) or w["id"], w["grade"], s)
                    for w in waves for s in w["sections"] if s.get("source_subject")]
        moving = {(origin, grade, s["source_subject"]) for origin, grade, s in sections if not s.get("fixed")}
        for origin, grade, s in sections:
            name, course = s["source_subject"], s["subject"]
            if not s.get("fixed") or (origin, grade, name) in moving:
                continue
            room = int(s["room"])
            rows = [r for key, r in wave_map["rows"].items() if key.startswith(f"{sem}|")
                    and r["grade"] == grade and r["origin"] == origin and room in r["fixed_sent"]]
            if len(rows) != 1 or (grade, name, course) not in basis:
                raise LinkError("고정반의 원본 차수와 과목 연결을 확인할 수 없습니다.")
            records.append(dict(semester=int(sem), grade=grade, origin=origin, room=room, home=int(s["fixed"]),
                                source=name, course=course, basis=basis[grade, name, course], rooms=rows[0]["rooms"]))
    if records:
        term["fixed_links"] = {"schema": 1, "records": records}
        _fixed_records(term)
    else:
        term.pop("fixed_links", None)


def _fixed_records(term):
    if "fixed_links" not in term:
        return []
    data = term["fixed_links"]
    if (not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != 1
            or not _valid_fixed(data.get("records"))):
        raise LinkError("고정반 연결 기록이 손상되었습니다. 이동수업을 다시 가져오세요.")
    return data["records"]


def _valid_fixed(records):
    if not isinstance(records, list) or not records:
        return False
    seen, names = set(), {}
    for r in records:
        if not isinstance(r, dict) or set(r) != {"semester", "grade", "origin", "room", "home",
                                                "source", "course", "basis", "rooms"}:
            return False
        if any(type(r[k]) is not int or r[k] <= 0 for k in ("semester", "grade", "room", "home")):
            return False
        if any(not isinstance(r[k], str) or not r[k].strip() for k in ("origin", "source", "course", "basis")):
            return False
        if r["basis"] not in ("담당자 확인", "표기 변형(지정 꼬리표·머리말·띄어쓰기)"):
            return False
        rooms = r["rooms"]
        if not isinstance(rooms, list) or any(
                not isinstance(x, list) or len(x) != 2 or type(x[0]) is not int or not isinstance(x[1], str)
                for x in rooms):
            return False
        key = (r["semester"], r["grade"], r["origin"], r["room"])
        if key in seen or key[0] not in (1, 2) or r["room"] not in dict(rooms) or len(dict(rooms)) != len(rooms):
            return False
        seen.add(key)
        home = (r["semester"], r["grade"], r["home"], r["course"])
        if names.setdefault(home, r["source"]) != r["source"] or r["course"] == r["source"]:
            return False
    return len({r["semester"] for r in records}) == 1


def _unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("중복 키")
    return obj


def write_subject_links(path, term):
    """시간표 결과 엑셀에 '과목연결' 숨김 시트를 넣는다: {차수 ID|교실: 반편성의 원래 과목 이름}.

    형식 2(W-039, 소유자 승인): A1에 머리(schema·개수·sha256·칸 수), A2부터 JSON 본문을 30,000자씩 나눠 쓴다.
    쓴 뒤 다시 읽어 개수·검사값이 같은지 확인하고, 다르면 오류로 멈춘다(잘린 기록을 남기지 않는다).
    형식 1(한 칸)도 계속 읽는다. 이동반 근거가 없는 고정반이 있을 때만 형식 3으로 확장한다.
    """
    import openpyxl
    record = {f"{w['id']}|{int(s['room'])}": s["source_subject"] for w in term.get("waves") or [] for s in w.get("sections") or []
              if s.get("source_subject") and s.get("room") is not None}
    fixed = _fixed_records(term)
    if not record and not fixed:
        return 0
    payload = {"sections": record, "fixed": fixed} if fixed else record
    body = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    chunks = [body[i:i + CHUNK] for i in range(0, len(body), CHUNK)]
    head = {"schema": 2, "count": len(record), "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(), "chunks": len(chunks)}
    if fixed:
        head.update(schema=3, fixed_count=len(fixed))
    book = openpyxl.load_workbook(path)
    if LINK_SHEET in book.sheetnames:
        del book[LINK_SHEET]
    ws = book.create_sheet(LINK_SHEET)
    ws["A1"] = json.dumps(head)
    for n, part in enumerate(chunks, start=2):
        cell = ws.cell(n, 1, part)
        cell.data_type = "s"  # 조각 첫 글자가 =이어도 수식으로 쓰지 않는다.
    ws.sheet_state = "hidden"
    book.save(path)
    book.close()
    check = openpyxl.load_workbook(path, read_only=True)
    try:
        got = read_subject_links(check)
    finally:
        check.close()
    expected = {**record, FIXED: fixed} if fixed else record
    if got != expected:
        raise LinkError("과목 연결 기록을 결과 파일에 온전히 쓰지 못했습니다(다시 읽은 내용이 다름).")
    return len(record) + len(fixed)


def read_subject_links(book):
    """기록을 읽는다. 없으면 {}(이전 결과는 원래대로 대조), 깨졌으면 {DAMAGED: 사유}."""
    if LINK_SHEET not in (getattr(book, "sheetnames", None) or ()):      # 기록이 없는(이전) 결과는 원래대로 대조한다
        return {}
    try:
        cells = [row[0] for row in book[LINK_SHEET].iter_rows(min_col=1, max_col=1, values_only=True)]
        head = json.loads(cells[0] or "{}", object_pairs_hook=_unique_object)
        if head.get("schema") == 1:
            sections = head.get("sections") or {}
            if FIXED in sections:
                return {DAMAGED: "고정반 형식 오류"}
            return {str(k): str(v) for k, v in sections.items()}
        if head.get("schema") == 3:
            if (any(type(head[k]) is not int for k in ("schema", "count", "fixed_count", "chunks"))
                    or head["chunks"] != len(cells) - 1 or not all(isinstance(c, str) and c for c in cells[1:])):
                return {DAMAGED: "고정반 기록 조각 오류"}
            body = "".join(cells[1:])
            if hashlib.sha256(body.encode("utf-8")).hexdigest() != head["sha256"]:
                return {DAMAGED: "고정반 기록 검사값 불일치"}
            data = json.loads(body, object_pairs_hook=_unique_object)
            moving, fixed = data["sections"], data["fixed"]
            if (set(data) != {"sections", "fixed"} or not isinstance(moving, dict)
                    or len(moving) != head["count"] or not _valid_fixed(fixed) or len(fixed) != head["fixed_count"]
                    or any("|" not in k or not isinstance(v, str) or not v for k, v in moving.items())):
                return {DAMAGED: "고정반 기록 형식 오류"}
            return {**moving, FIXED: fixed}
        if head.get("schema") != 2:
            return {DAMAGED: "알 수 없는 형식"}
        body = "".join(str(x or "") for x in cells[1:1 + int(head["chunks"])])
        if hashlib.sha256(body.encode("utf-8")).hexdigest() != head["sha256"]:
            return {DAMAGED: "검사값이 다름(기록이 잘렸거나 바뀜)"}
        data = json.loads(body, object_pairs_hook=_unique_object)
        if FIXED in data or len(data) != int(head["count"]):
            return {DAMAGED: "개수가 다름"}
        return {str(k): str(v) for k, v in data.items()}
    except (ValueError, TypeError, AttributeError, KeyError, IndexError):
        return {DAMAGED: "읽을 수 없음"}


def _weekly_target(value):
    """배정 엔진과 같은 정수 범위만 읽되 미입력은 기본값으로 대체하지 않는다."""
    try:
        hours = float(value)
    except (ValueError, TypeError, OverflowError):
        return None
    if not isinstance(value, bool) and hours.is_integer() and 1 <= hours <= 60:
        return int(hours)
    return None


def weekly_groups(jobs, roster):
    """한 후보 집단 안에서만 맡을 수 있는 수업을 합산한다. 집단 간 합산 금지."""
    targets = {t["name"]: _weekly_target(t.get("target")) for t in roster}
    groups = defaultdict(list)
    for job in jobs:
        people = frozenset(job["names"])
        if not people or not people.issubset(targets) or job["bucket"] in ("분배 필요", "교과 미지정"):
            raise ValueError("담당 미확인")
        groups[people].append(job)
    def excess(people):
        limits = [targets[n] for n in people]
        return 0 if None in limits else sum(i["hours"] for g, items in groups.items() if g <= people for i in items) - sum(limits)

    # 집단이 일부만 겹치면(가·나 / 나·다) 각각은 여유가 있어도 합치면 모자랄 수 있다. 그때만 합친 집단을 더한다.
    checked = list(groups)
    seen = set(checked)
    for people in checked:
        if excess(people) > 0:
            continue
        for other in groups:
            union = people | other
            if people & other and union not in seen and len(seen) < 2000 and excess(other) <= 0:
                seen.add(union)
                checked.append(union)
    hidden = [g for g in checked[len(groups):] if excess(g) > 0]
    result = []
    for people in [*groups, *hidden]:
        courses = Counter()
        for subset, items in groups.items():
            if subset <= people:
                for item in items:
                    courses[item["grade"], item["subject"], item["bucket"]] += item["hours"]
        limits = [targets[n] for n in people]
        target = sum(limits) if None not in limits else None
        hours = sum(courses.values())
        result.append(dict(teachers=len(people), hours=hours, target=target,
                           excess=None if target is None else max(0, hours - target),
                           courses=[dict(grade=g, subject=s, bucket=b, hours=h)
                                    for (g, s, b), h in sorted(courses.items())]))
    return result


def weekly_diagnosis(engine, term, subjects, table, source, semester):
    """미리보기 실패는 미확인으로 표시하고 엔진 예외의 교사 이름을 공개하지 않는다."""
    try:
        jobs = engine.all_assignment_jobs(term, subjects, table, source)
        known = [j for j in jobs if j["bucket"] not in ("분배 필요", "교과 미지정")]
        missing = sorted({f"{j['grade']}학년 {j['subject']}" for j in jobs
                          if j["bucket"] in ("분배 필요", "교과 미지정")})
        groups = weekly_groups(known, term["roster"])
    except (ValueError, KeyError, TypeError):
        groups, missing = [], []
    return dict(semester=semester, groups=groups, missing=missing)
