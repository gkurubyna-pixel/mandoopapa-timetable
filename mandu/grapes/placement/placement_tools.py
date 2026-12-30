"""반편성 작업 도구(W-097): 원본 5.0에는 있고 웹에는 없던 기능을 원본 함수로 실행한다.

- 고치기(edit): 학생 추가·전출·과목 변경·맞교환, 학번 잠금, 과목 일괄 추가·삭제, 엑셀 가져오기, 반 나누기, 이동수업 표 편집
- 살피기(inspect): 반별 이동 가능성, 맞교환 후보, 변경 기록, 반 나누기 안, 성적표 열
- 문서(DOCUMENTS): 출석부·보고서·입력 양식. 실현 가능성 계산만 작업 프로세스에서 한다(tasks.placement_check_relations).

판정과 배정은 모두 원본 함수가 한다. 화면 문구의 학생 ID는 학번과 이름으로 바꾼다. 작업 목록에 남는 보고(reassign)만 이름을 뺀다.
고칠 때마다 새 파일에 저장하므로 원래 파일은 그대로 남는다.
"""
from __future__ import annotations

import re
from pathlib import Path

from mandu.stem import programs
from .placement_ws import _check_new_overflow, _seat_overflow, label, labels, named, serialize_placement_project

SEMS = ("1", "2")


def _open(path):
    m = programs.load("placement")
    p = m.Project.load(str(path))
    complete_history(p)
    return m, p


def complete_history(p):
    """원본의 과목 추가·삭제 기록에는 반·학번 칸이 없어 원본의 결과 엑셀 만들기가 멈춘다. 빈칸으로 채운다."""
    for h in p.history:
        for key in ("time", "kind", "sid", "name", "from", "to", "old_id", "new_id", "note", "detail"):
            h.setdefault(key, None if key in ("from", "to") else "")


def anonymous(p, value):
    """작업 결과로 남는 보고 문구의 이름·학번을 sid로 바꾼다. 작업 목록은 다른 업무를 맡은 사람도 본다. 반편성 화면의 문구에는 쓰지 않는다."""
    if isinstance(value, (list, tuple)):
        return [anonymous(p, x) for x in value]
    text = str(value or "")
    names = {}
    for st in p.students:
        for word in (st.get("name"), st.get("new_id"), st.get("old_id")):
            if word and len(str(word)) >= 2:
                names[str(word)] = st["sid"] if str(word) not in names else "학생"
    if not names:
        return text
    pattern = re.compile("|".join(re.escape(w) for w in sorted(names, key=len, reverse=True)))
    return pattern.sub(lambda hit: names[hit[0]], text)


def _student(p, sid):
    st = p.student(str(sid or ""))
    if not st:
        raise ValueError("학생을 확인하세요.")
    return st


def _sem(value):
    if str(value) not in SEMS:
        raise ValueError("학기는 1 또는 2로 고르세요.")
    return str(value)


def _names(value, what="과목"):
    items = value if isinstance(value, list) else str(value or "").split(",")
    out = list(dict.fromkeys(str(x).strip() for x in items if str(x).strip()))
    if any(len(x) > 40 for x in out):
        raise ValueError(f"{what} 이름은 40자까지 쓸 수 있습니다.")
    return out


def _known_subjects(m, p, sem, names):
    """학기 과목 목록의 표기로 맞춘다. 없는 과목은 만들지 않는다."""
    known = {m.subject_key(s): s for s in p.subject_names(sem)}
    missing = [s for s in names if m.subject_key(s) not in known]
    if missing:
        raise ValueError(f"{sem}학기에 없는 과목입니다: {', '.join(missing)}. 과목 추가에서 먼저 등록하세요.")
    return [known[m.subject_key(s)] for s in names]


def _score(value):
    if value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError("성적은 숫자로 입력하세요.") from None


# ------------------------------------------------------------ 학생
def student_add(m, p, a, files):
    electives = {s: _known_subjects(m, p, s, _names((a.get("electives") or {}).get(s))) for s in SEMS if s in p.semesters or (a.get("electives") or {}).get(s)}
    target = int(a["target"]) if a.get("target") else None
    if target and not 1 <= target <= int(p.settings.get("num_classes") or 0):
        raise ValueError("넣을 반을 확인하세요.")
    old = m.text(a.get("old_id"))
    if old and any(m.student_id_key(st.get("old_id")) == m.student_id_key(old) for st in p.students if st.get("old_id")):
        raise ValueError("같은 구학번의 학생이 이미 있습니다.")
    data = dict(name=a.get("name"), old_id=old, gender=a.get("gender"), score=_score(a.get("score")),
                tags=_names(a.get("tags"), "기타"), note=str(a.get("note") or "")[:120], electives=electives)
    st, status = m.add_student(p, data, target)
    return f"학생 {label(st)}을(를) 추가했습니다." + (" · ".join(["", *(f"{s}학기 이동수업 {v}" for s, v in status.items())]))


def student_remove(m, p, a, files):
    st = _student(p, a.get("sid"))
    m.remove_student(p, st["sid"])
    return f"학생 {label(st)}을(를) 전출 처리했습니다. 담임 요청과 이동수업 좌석도 함께 뺐습니다."


def student_info(m, p, a, files):
    st = _student(p, a.get("sid"))
    if "gender" in a:
        st["gender"] = m.normalize_gender(a["gender"])
    if "score" in a:
        st["score"] = _score(a["score"])
    if "tags" in a:
        st["tags"] = _names(a["tags"], "기타")
    if "note" in a:
        st["note"] = str(a["note"] or "").strip()[:120]
    return f"학생 {label(st)} 정보를 고쳤습니다."


def student_electives(m, p, a, files):
    st = _student(p, a.get("sid"))
    wanted = {_sem(s): _known_subjects(m, p, s, _names(v)) for s, v in (a.get("electives") or {}).items()}
    changed = {s: v for s, v in wanted.items() if {m.subject_key(x) for x in v} != {m.subject_key(x) for x in st["electives"].get(s, [])}}
    if not changed:
        raise ValueError("바뀐 과목이 없습니다.")
    target = int(a["target"]) if a.get("target") else None
    status, message = m.apply_elective_change(p, st["sid"], changed, target=target, seat_later=bool(a.get("seat_later")))
    return f"학생 {label(st)} 선택과목 변경 · {status} — {message}"


def student_swap(m, p, a, files):
    one, two = _student(p, a.get("sid")), _student(p, a.get("other"))
    m.apply_swap(p, one["sid"], two["sid"], note="웹 맞교환")
    return f"{label(one)}과(와) {label(two)}의 반을 맞바꿨습니다."


def id_lock(m, p, a, files):
    on = bool(a.get("on"))
    m.set_id_lock(p, on)
    return "학번을 잠갔습니다. 이제 반을 옮기거나 전입한 학생은 맨 뒷번호를 받습니다." if on else "학번 잠금을 풀었습니다. 반이 바뀌면 번호를 다시 매깁니다."


# ------------------------------------------------------------ 과목
def subject_add(m, p, a, files):
    sem, names = _sem(a.get("sem")), _names(a.get("subject"))
    if len(names) != 1:
        raise ValueError("추가할 과목을 하나 입력하세요.")
    classes = {int(c) for c in a.get("classes") or []}
    sids = set(a.get("sids") or [])
    chosen = [st for st in p.students if (st["sid"] in sids if sids else st.get("new_class") in classes if classes else True)]
    if sids - {st["sid"] for st in p.students} or not chosen:
        raise ValueError("과목을 넣을 학생이 없습니다.")
    added, already = m.add_electives(p, sem, names[0], chosen, credits=a.get("credits") or None, group=str(a.get("group") or "").strip() or None)
    return f"{sem}학기 {names[0]}: {added}명에게 추가했고 {already}명은 이미 듣고 있습니다. 이동수업 과목이면 좌석을 다시 배정하세요."


def subject_remove(m, p, a, files):
    sem = _sem(a.get("sem"))
    names = _known_subjects(m, p, sem, _names(a.get("subjects")))
    if not names:
        raise ValueError("뺄 과목을 고르세요.")
    students, cells = m.remove_subjects(p, sem, names)
    return f"{sem}학기 {', '.join(names)}: 학생 {students}명의 선택과 이동수업 강좌 {cells}개에서 뺐습니다."


# ------------------------------------------------------------ 엑셀 가져오기
def _file(files, name="file"):
    if name not in files:
        raise ValueError("가져올 엑셀 파일을 고르세요.")
    return str(files[name])


def _unmatched(rows):
    """못 찾은 학생을 파일의 행 번호와 적힌 학번·이름으로 알린다. rows: [(행, 적힌 사람, 까닭)]"""
    return [f"{r}행 {who}: {why or '학생을 찾지 못함'}" for r, who, why in rows][:30]


def _written(*people):
    """파일에 적힌 학번과 이름."""
    return " · ".join(" ".join(str(x.get(k)).strip() for k in ("old_id", "name") if x.get(k)) or "이름 없음" for x in people)


def import_relations(m, p, a, files):
    rows = m.read_relation_file(p, _file(files))
    n = m.apply_relations(p, rows)
    bad = [(x["row"], _written(x["a"], x["b"]), x["status"]) for x in rows if x["status"] != "적용"]
    if not rows:
        raise ValueError("관계 자료를 찾지 못했습니다. 학번·이름·학번·이름·구분 순서의 표인지 확인하세요.")
    return f"담임 요청 {n}건을 가져왔습니다(파일 {len(rows)}행).", _unmatched(bad)


def import_supplement(m, p, a, files):
    grid, merged = m.read_grid(_file(files))
    if not grid:
        raise ValueError("빈 시트입니다.")
    records, _parsed = m.supplement_records(grid, m.auto_detect(grid, merged, "supplement"))
    matches = m.match_students(p, records)
    changed = m.apply_supplement(p, matches, keep_blank=True)
    if not any(sid for _r, sid, _h in matches):
        raise ValueError("파일의 학생을 하나도 찾지 못했습니다. 구학번이나 이름을 확인하세요.")
    label = {"gender": "성별", "score": "성적", "tags": "기타", "note": "비고", "base_score": "기준 점수"}
    text = ", ".join(f"{label[k]} {v}건" for k, v in changed.items()) or "바뀐 값 없음"
    return f"보충 자료를 넣었습니다: {text}. 빈칸은 기존 값을 그대로 두었습니다.", _unmatched([(r["row"], _written(r), how) for r, sid, how in matches if not sid])


def import_grades(m, p, a, files):
    table = m.read_grade_table(_file(files))
    keys = [c["key"] for c in table["columns"] if str(c["key"]) in {str(k) for k in a.get("keys") or []}]
    method = a.get("method") or "avg"
    if method not in ("avg", "wavg", "file_avg", "file_total"):
        raise ValueError("성적 계산 방법을 확인하세요.")
    if method in ("avg", "wavg") and not keys:
        raise ValueError("평균에 넣을 과목을 고르세요.")
    matches = m.match_grade_records(p, table["records"])
    changed, blank = m.apply_grade_scores(p, matches, keys, table["columns"], method, str(a.get("label") or ""))
    if not any(sid for _r, sid, _h in matches):
        raise ValueError("성적표의 학생을 하나도 찾지 못했습니다.")
    return (f"성적 {changed}명을 넣었습니다. 값이 없는 학생은 {blank}명입니다.",
            _unmatched([(min(r["rows"]) + 1 if r.get("rows") else "?", _written(r), how) for r, sid, how in matches if not sid]))


def import_electives(m, p, a, files):
    changes, problems, notes = m.parse_bulk_electives(p, _file(files))
    done, failed = 0, []
    for sid, per in changes.items():
        try:
            m.apply_elective_change(p, sid, per, note="선택과목 일괄 변경", seat_later=bool(a.get("seat_later")))
            done += 1
        except ValueError as exc:
            failed.append(f"{sid}: {exc}")
    if not done and (failed or problems):
        raise ValueError("바꾼 학생이 없습니다. " + " / ".join((failed + problems)[:5]))
    return f"학생 {done}명의 선택과목을 바꿨습니다." + (f" {len(failed)}명은 좌석이 없어 그대로 두었습니다." if failed else ""), failed + problems + notes


def import_roster(m, p, a, files):
    from . import roster_changes
    return roster_changes.apply(m, p, _file(files), a.get("sids"))


# ------------------------------------------------------------ 반 나누기(과목 두 묶음)
def _split_plans(m, p, a):
    sem = _sem(a.get("sem"))
    one, two = (_known_subjects(m, p, sem, _names(a.get(k))) for k in ("a_subs", "b_subs"))
    if not one or not two or set(one) & set(two):
        raise ValueError("나눌 과목을 양쪽에 하나 이상, 서로 겹치지 않게 고르세요.")
    return m.split_plans(p, [[sem, s] for s in one], [[sem, s] for s in two], b_first=bool(a.get("b_first")))


def split_apply(m, p, a, files):
    plans = _split_plans(m, p, a)
    index = int(a.get("index", -1))
    if not 0 <= index < len(plans):
        raise ValueError("적용할 안을 고르세요.")
    groups = m.apply_split_plan(p, plans[index])
    return "반 묶음을 만들었습니다: " + " / ".join(f"{g['name']} {m.format_int_list(g['classes'])}반" for g in groups) + ". 자동 편성을 다시 실행하면 반영됩니다."


# ------------------------------------------------------------ 이동수업 표 편집(원본 ④ 이동수업의 칸 편집)
def table_edit(m, p, a, files):
    sem, op = _sem(a.get("sem")), a.get("op")
    mv = m.ensure_sem(p, sem)
    classes = list(p.class_numbers())

    if op == "add_row":
        groups = [g for g in m.move_groups(p, sem) if not g.get("outside")]
        mg = next((g for g in groups if g["mid"] == a.get("mgroup")), groups[0] if groups else None)
        if mg is None:
            raise ValueError("이동수업 묶음이 없습니다. 자동 편성을 먼저 실행하세요.")
        label = m.letter_sequence(1, used={b["label"] for b in mv["blocks"]})[0]
        when = max([b.get("time") or 0 for b in mv["blocks"] if b.get("mgroup") == mg["mid"]] + [0]) + 1
        mv["blocks"].append(dict(label=label, code=label, time=when, mgroup=mg["mid"], credits=int(p.settings.get("default_credits", 4)),
                                 kind="전체", unit=m.format_int_list(classes), rooms=[]))
        m._sort_blocks(p, sem)
        mg["status"] = "표 직접 수정(차수 추가) — 학생만 재배정 필요"
        mv["dirty_outputs"] = True
        return f"{sem}학기 {label}차를 추가했습니다. 강좌를 넣은 뒤 좌석을 다시 배정하세요."

    block = m.block_by_label(p, sem).get(str(a.get("label") or ""))
    if block is None:
        raise ValueError("차수를 확인하세요.")
    label = block["label"]
    mg = m.move_group(p, sem, block.get("mgroup"))
    if mg is None:
        raise ValueError("이 차수의 이동수업 묶음 정보가 없습니다. 자동 편성을 다시 실행하세요.")
    if mg.get("outside"):
        raise ValueError("차수 밖 본반 수업은 자동 편성에서 다시 구성하세요.")
    seats = mv["assign"]

    def allowed_in(b):
        others = [x for x in b["rooms"] if not x.get("fixed")]
        if others:
            return list(others[0].get("allowed", []))
        return m.parse_int_list(b["unit"]) if b.get("kind") == "나눔" and b.get("unit") else classes

    def forget_fixed(entry):
        mg["fixed"] = [f for f in mg.get("fixed", []) if not (int(f["class"]) == int(entry["room"]) and m.subject_key(f["subject"]) == m.subject_key(entry["subject"]))]

    def unfix(entry):
        if entry.get("fixed"):
            forget_fixed(entry)
            entry["fixed"] = None
            entry["allowed"] = list(entry.pop("orig_allowed", None) or allowed_in(block))

    def finish(what, message):
        mg["status"] = f"표 직접 수정({what}) — 학생만 재배정 필요"
        mv["dirty_outputs"] = True
        return f"{sem}학기 {label}차: {message}"

    if op == "time":
        value = int(a["value"])
        if value < 1:
            raise ValueError("시간은 1 이상으로 정하세요.")
        block["time"] = value
        return finish("시간 수정", f"{value}차 시간으로 바꿨습니다.")
    if op == "del_row":
        for entry in block["rooms"]:
            if entry.get("fixed"):
                forget_fixed(entry)
        mv["blocks"].remove(block)
        n = sum(1 for seat in seats.values() if seat.pop(label, None) is not None)
        return finish("차수 삭제", f"차수를 삭제했습니다. 학생 {n}명의 좌석이 비었습니다.")

    room = int(a.get("room") or 0)
    entry = m.room_entry(block, room)
    if op == "subject":
        name = _names(a.get("value"))
        if not 1 <= room <= 60:
            raise ValueError("교실 번호를 확인하세요.")
        if not name:
            if entry is None:
                raise ValueError("빈 교실입니다.")
            if entry.get("fixed"):
                forget_fixed(entry)
            block["rooms"].remove(entry)
            n = sum(1 for seat in seats.values() if seat.get(label) == room and seat.pop(label))
            return finish("과목", f"{room}교실 강좌를 없앴습니다. 학생 {n}명의 좌석이 비었습니다.")
        subject = _known_subjects(m, p, sem, name[:1])[0]
        if entry:
            unfix(entry)
            entry["subject"] = subject
        else:
            block["rooms"].append(dict(room=room, subject=subject, allowed=allowed_in(block), fixed=None))
            block["rooms"].sort(key=lambda x: int(x["room"]))
        if subject not in mg["subjects"]:
            mg["subjects"].append(subject)
        # 원본처럼 옛 좌석을 남기면 듣지 않는 과목에 앉게 되므로, 과목이 바뀐 칸의 좌석은 비운다.
        keep = {st["sid"] for st in p.students if m.subject_key(subject) in {m.subject_key(x) for x in st["electives"].get(sem, [])}}
        n = sum(1 for sid, seat in seats.items() if seat.get(label) == room and sid not in keep and seat.pop(label))
        return finish("과목", f"{room}교실을 {subject}(으)로 정했습니다." + (f" 학생 {n}명의 좌석이 비었습니다." if n else ""))

    if entry is None:
        raise ValueError("강좌가 있는 교실을 고르세요.")
    if op == "fixed":
        if not a.get("value"):
            unfix(entry)
            return finish("고정반", f"{room}반 고정반을 풀었습니다.")
        takers = sum(1 for st in p.class_members(room) if m.subject_key(entry["subject"]) in {m.subject_key(x) for x in st["electives"].get(sem, [])})
        size, cap = len(p.class_members(room)), int(mg.get("max_cap") or 35)
        if not takers or takers < size:
            raise ValueError(f"{room}반 {size}명 중 {takers}명만 '{entry['subject']}'을(를) 듣습니다. 고정반은 전원이 듣는 과목만 됩니다.")
        if takers > cap:
            raise ValueError(f"{room}반 {takers}명이 강좌 최대 인원 {cap}명보다 많습니다.")
        entry["orig_allowed"] = list(entry.get("allowed", []))
        entry["allowed"], entry["fixed"] = [room], room
        stuck = m.group_feasibility(p, mg, m.group_blocks(p, sem, mg["mid"]))
        if stuck:
            raise ValueError(f"고정반으로 바꾸면 학생 {len(stuck)}명이 좌석을 찾을 수 없습니다. 이동수업 틀에서 최소 고정반 수를 정하고 자동 편성을 다시 실행하세요.")
        forget_fixed(entry)
        mg["fixed"].append(dict(subject=entry["subject"], period=block.get("time"), **{"class": room}))
        return finish("고정반", f"{room}반 {entry['subject']}을(를) 고정반으로 정했습니다.")

    if op == "allowed":
        allow = [c for c in m.parse_int_list(str(a.get("value") or "")) if c in set(classes)]
        if not allow:
            raise ValueError("들어올 수 있는 반을 적으세요(예: 1-4).")
        if entry.get("fixed") and allow != [entry["fixed"]]:
            forget_fixed(entry)
            entry["fixed"] = None
            entry.pop("orig_allowed", None)
        entry["allowed"] = allow
        return finish("들어올 반", f"{room}교실에 {m.format_int_list(allow)}반이 들어올 수 있습니다.")

    if op == "move":
        other = m.block_by_label(p, sem).get(str(a.get("to_label") or label))
        new_room = int(a.get("to_room") or 0)
        if other is None or not 1 <= new_room <= 60:
            raise ValueError("옮길 차수와 교실을 확인하세요.")
        if other.get("mgroup") != block.get("mgroup"):
            raise ValueError("같은 이동수업 묶음 안에서만 옮길 수 있습니다.")
        if entry.get("fixed") and new_room != int(entry["fixed"]):
            raise ValueError("고정반은 본반 교실에만 둘 수 있습니다. 고정반을 먼저 푸세요.")
        target = m.room_entry(other, new_room)
        if other is block:
            if new_room == room:
                raise ValueError("지금 있는 교실입니다.")
            if target and target.get("fixed"):
                raise ValueError(f"{new_room}교실은 고정반이라 맞바꿀 수 없습니다.")
            entry["room"] = new_room
            if target:
                target["room"] = room
            block["rooms"].sort(key=lambda x: int(x["room"]))
            swap = {room: new_room, new_room: room}
            for store in (seats, mv.get("pins", {})):
                for seat in store.values():
                    if seat.get(label) in swap and (target or seat[label] == room):
                        seat[label] = swap[seat[label]]
            return finish("교실", f"{room}교실 강좌를 {new_room}교실로 옮겼습니다." + (" 두 교실을 맞바꿨습니다." if target else ""))
        if target:
            raise ValueError(f"{other['label']}차 {new_room}교실은 비어 있지 않습니다.")
        block["rooms"].remove(entry)
        entry["room"] = new_room
        if not entry.get("fixed"):
            entry["allowed"] = allowed_in(other)
        other["rooms"].append(entry)
        other["rooms"].sort(key=lambda x: int(x["room"]))
        n = sum(1 for seat in seats.values() if seat.get(label) == room and seat.pop(label))
        return finish("강좌 차수 옮김", f"{room}교실 {entry['subject']}을(를) {other['label']}차 {new_room}교실로 옮겼습니다. 학생 {n}명의 좌석이 비었습니다.")
    raise ValueError("표에서 할 일을 확인하세요.")


def import_table(m, p, a, files):
    """원본 [엑셀에서 표 불러오기]: 고친 이동수업 표로 한 이동 그룹의 표를 바꾼다. 그 그룹의 학생 좌석은 비므로 다시 배정해야 한다."""
    sem = _sem(a.get("sem"))
    mg = m.move_group(p, sem, str(a.get("mid") or ""))
    if not mg or mg.get("outside"):
        raise ValueError("표를 바꿀 이동 그룹을 고르세요.")
    blocks, warns = m.read_t_xlsx(p, sem, str(_file(files)), mg)
    if not blocks:
        raise ValueError("파일에서 과목이 적힌 차수를 찾지 못했습니다. 'Sheet1'의 과목 행을 확인하세요.")
    m.apply_group_result(p, {"sem": sem, "mid": mg["mid"], "blocks": blocks, "assign": {}, "status": "엑셀 표 불러옴 — 학생만 재배정 필요", "report": warns})
    mg["stale"] = False
    return f"{sem}학기 {mg.get('name') or '이동수업'} 표를 엑셀 내용({len(blocks)}행)으로 바꿨습니다. [학생 좌석만 다시 배정]을 누르세요.", list(warns)


def relation_moves(m, p, a, files):
    """원본 [체크한 학생 옮기기]: 관계 점검이 낸 수정안에서 고른 학생만 옮긴다."""
    if a.get("input_hash") != m.relation_input_hash(p):
        raise ValueError("계산한 뒤 담임 요청이나 반 배정이 바뀌었습니다. 다시 계산하세요.")
    moves = a.get("moves")
    if not isinstance(moves, list) or not moves:
        raise ValueError("옮길 학생을 고르세요.")
    rows = []
    for x in moves:
        st = _student(p, x.get("sid") if isinstance(x, dict) else None)
        if type(x.get("to")) is not int or x["to"] not in p.class_numbers():
            raise ValueError("옮길 반을 확인하세요.")
        rows.append({"sid": st["sid"], "name": st["sid"], "to": x["to"]})      # 원본은 이름으로 실패를 적어 같은 이름이면 덮는다
    done, failed = m.apply_relation_moves(p, rows)
    if not done:
        raise ValueError("옮긴 학생이 없습니다. " + " / ".join(f"{k}: {v}" for k, v in failed.items())[:300])
    left = [x for x in m.relation_status(p) if not x["ok"]]
    return f"학생 {done}명을 옮겼습니다. 지켜지지 않은 담임 요청은 {len(left)}쌍입니다. 이동수업 [배정 점검]을 해 보세요.", [f"{k}: {v}" for k, v in failed.items()]


def section_swap(m, p, a, files):
    """원본 [두 학생 맞바꾸기]: 같은 과목의 서로 다른 강좌를 바꾼다. 강좌 인원은 그대로다."""
    sem, one, two = _sem(a.get("sem")), _student(p, a.get("a")), _student(p, a.get("b"))
    subject = _known_subjects(m, p, sem, _names([a.get("subject")]))[0]
    m.swap_sections(p, sem, one["sid"], two["sid"], subject, pin=a.get("pin") is not False)
    return f"{label(one)}와 {label(two)}의 {subject} 강좌를 맞바꿨습니다."


def move_adjust(m, p, a, files):
    """5.0의 학기별 이동수업 조정. 명시적으로 요청한 작업만 새 저장본에 적용한다."""
    sem = _sem(a.get("sem"))
    if a.get("op") == "outside":
        names = _known_subjects(m, p, sem, _names(a.get("subjects")))
        p.settings.setdefault("outside_subjects", {})[sem] = names
        return f"{sem}학기 이동수업 제외 과목을 저장했습니다."
    if a.get("op") == "move":
        subject = _known_subjects(m, p, sem, [str(a["subject"])])[0]
        ids = list(dict.fromkeys(a.get("sids", [])))
        if not ids:
            raise ValueError("학생을 고르세요.")
        for sid in ids:
            _student(p, sid)
            plan, _, reason = m.preview_section_move(p, sem, sid, subject, str(a["label"]), int(a["room"]))
            if plan is None:
                raise ValueError(reason)
            m.change_section(p, sem, sid, subject, str(a["label"]), int(a["room"]), pin=a.get("pin") is not False)
        return f"{sem}학기 {subject} 강좌를 {len(ids)}명 옮겼습니다."
    if a.get("op") == "unpin":
        ids = [_student(p, sid)["sid"] for sid in a.get("sids", [])]
        if not ids:
            raise ValueError("학생을 고르세요.")
        m.clear_pins(p, sem, ids)
        return f"{sem}학기 선택 학생의 좌석 고정을 풀었습니다."
    if a.get("op") != "repair" or not m.has_assignment(p, sem):
        raise ValueError("학생 배정이 없습니다. 먼저 학생 배정을 실행하세요.")
    ids = sorted({st["sid"] for level, st, _ in m.move_assignment_issues(p, sem) if st and level == "오류"})
    if not ids:
        raise ValueError("보정할 학생이 없습니다.")
    failed = []
    for sid in ids:
        try:
            m.reassign_student_seats(p, sem, sid)
        except ValueError as exc:
            failed.append(f"{sid} · {exc}")
    p.moves[sem]["dirty_outputs"] = True
    return f"{sem}학기 좌석 보정 {len(ids)-len(failed)}명, 실패 {len(failed)}명", failed


EDITS = {f.__name__: f for f in (
    import_table, relation_moves, section_swap, move_adjust,
    student_add, student_remove, student_info, student_electives, student_swap, id_lock, subject_add, subject_remove,
    import_relations, import_supplement, import_grades, import_electives, import_roster, split_apply, table_edit)}


def edit(src: Path, dst: Path, action: str, args: dict, files: dict, new_ref: str) -> dict:
    """작업 하나를 새 파일에 적용한다. 실패하면 아무것도 저장하지 않는다."""
    if action not in EDITS or not isinstance(args, dict):
        raise ValueError("반편성 작업 종류를 확인하세요.")
    m, p = _open(src)
    before, who = _seat_overflow(m, p), labels(p)
    try:
        out = EDITS[action](m, p, args, files)
    except ValueError as exc:
        raise ValueError(named(who, exc)) from None
    message, notes = out if isinstance(out, tuple) else (out, [])
    _check_new_overflow(m, p, before, args.get("allow_over") is True)
    complete_history(p)
    p.save(str(dst))
    return {"ref": new_ref, "project": serialize_placement_project(p, new_ref), "message": named({**who, **labels(p)}, message), "notes": named({**who, **labels(p)}, notes)}


def _seat_issues(m, p, sem):
    """원본 점검에 표 자체가 없거나 그룹에서 빠진 신청, 사라진 차수의 좌석을 보탠다."""
    missing = m.student_unassigned(p, sem)
    blocks = m.block_by_label(p, sem)
    seats = p.moves.get(sem, {}).get("assign") or {}
    known = {st["sid"] for st in p.students}
    unknown = sum(bool(a) for sid, a in seats.items() if sid not in known)
    if unknown:
        yield "오류", None, f"명단에 없는 학생 {unknown}명의 교실 배정이 남아 있습니다."
    for st in p.students:
        sid = st["sid"]
        if sid in missing:
            reason = missing[sid]
            if reason == "학기 배정 전":
                reason = "신청한 이동수업에 배정된 교실이 없습니다."
            yield "오류", st, reason
        for label in seats.get(sid, {}):
            if label not in blocks:
                yield "오류", st, f"{label}차가 표에 없는데 교실 배정이 남아 있습니다."
    for level, st, text in m.move_assignment_issues(p, sem):
        if st and st["sid"] in missing and (text == "이동수업 배정 없음" or text.startswith("배정 안 된 과목:")):
            continue
        yield level, st, text


# ------------------------------------------------------------ 살피기
def inspect(src: Path, kind: str, args: dict, files: dict) -> dict:
    m, p = _open(src)
    who = labels(p)
    try:
        if kind == "student":
            st = _student(p, args.get("sid"))
            targets = [] if not st.get("new_class") else [
                dict(cls=x["target"], level=x["level"], reasons=named(who, x["reasons"]))
                for x in m.analyze_all_targets(p, st["sid"])]
            return dict(sid=st["sid"], new_class=st.get("new_class"), sex=m.normalize_gender(st.get("gender")), score=st.get("score"),
                        tags=list(st.get("tags") or []), electives={s: list(st["electives"].get(s, [])) for s in SEMS}, targets=targets,
                        seats=[dict(sem=s, label=lab, room=int(room), subject=(m.room_entry(m.block_by_label(p, s)[lab], room) or {}).get("subject", ""))
                               for s in SEMS for lab, room in sorted((p.moves.get(s, {}).get("assign", {}).get(st["sid"]) or {}).items()) if lab in m.block_by_label(p, s)])
        if kind == "swap":
            st = _student(p, args.get("sid"))
            rows = m.swap_candidates(p, st["sid"], int(args.get("target") or 0))
            return dict(rows=[dict(sid=x["sid"], level=x["level"], same_gender=x["same_gender"],
                                   score_diff=None if x["score_diff"] > 1e8 else round(x["score_diff"], 2)) for x in rows])
        if kind == "history":
            rows = [dict(time=h.get("time", ""), kind=h.get("kind", h.get("source", "")), sid=h.get("sid", ""), name=h.get("name", ""), from_=h.get("from"), to=h.get("to"),
                         detail=named(who, " ".join(filter(None, [h.get("detail"), h.get("note")])))) for h in reversed(p.history[-500:])]
            return dict(rows=rows, total=len(p.history))
        if kind == "section_preview":
            sem, subject = _sem(args["sem"]), str(args["subject"])
            rows = []
            for sid in args["sids"]:
                _student(p, sid)
                seat = m.subject_seat(p, sem, sid, subject)
                plan, status, msg = m.preview_section_move(p, sem, sid, subject, str(args["label"]), int(args["room"]))
                rows.append(dict(sid=sid, current=f"{seat[0]}차 {seat[1]}교실" if seat else "—",
                                 status=status, message=named(who, msg), ok=plan is not None))
            return dict(rows=rows)
        if kind == "check":
            issues = [dict(sem=s, level=level, sid=(st or {}).get("sid", ""), text=named(who, text))
                      for s in SEMS for level, st, text in _seat_issues(m, p, s)]
            broken = [f"{s}학기 {lab}차 {c}반 {subject}: {size}명 중 {n}명만 수강" for s in p.semesters for lab, c, subject, n, size in m.fixed_class_breaks(p, s)]
            result = dict(issues=issues if args.get("all_seats") is True else issues[:300], total=len(issues), fixed=broken,
                        relations=[dict(level=x[0], text=named(who, x[1])) for x in m.relation_structure(p)["issues"]])
            if args.get("all_seats") is True:
                result["groups"] = []
                for sem in SEMS:
                    for g in m.move_groups(p, sem):
                        blocks = m.group_blocks(p, sem, g["mid"])
                        errors, warnings, info = m.group_check(p, g)
                        lack = m.group_feasibility(p, g, blocks) if blocks else []
                        result["groups"].append(dict(sem=sem, name=g["name"], rows=len(blocks),
                            errors=errors, warnings=warnings, info=info,
                            lack=[dict(sid=st["sid"], text=text) for st, text in lack]))
            return result
        if kind == "split":
            plans = _split_plans(m, p, args)
            return dict(plans=[dict(index=i, names=x["names"], classes=x["classes"], cross=len(x["classes"]["X"])) for i, x in enumerate(plans)])
        if kind == "divisors":
            from . import divisor_compare
            return divisor_compare.compare(m, p, args.get("sem"), args.get("sizes") or [28, 29, 30, 31])
        if kind == "elective_review":
            from . import elective_review
            changes, problems, notes = m.parse_bulk_electives(p, _file(files))
            got = elective_review.review(m, p, changes)
            for row in got["rows"]:
                row["why"] = named(who, row["why"])
            return dict(got, notes=named(who, problems + notes)[:50], help=elective_review.NOTES)
        if kind == "roster":
            from . import roster_changes
            got = roster_changes.preview(m, p, _file(files))
            for row in got["rows"]:
                row["why"] = named(who, row["why"])
            return dict(got, notes=named(who, got["notes"]))
        if kind == "grades":
            table = m.read_grade_table(_file(files))
            found = sum(1 for _r, sid, _h in m.match_grade_records(p, table["records"]) if sid)
            return dict(columns=[dict(key=c["key"], head=c["head"], kind=c["kind"], credit=c.get("credit")) for c in table["columns"]],
                        labels=[x for x in table["labels"] if x], records=len(table["records"]), matched=found, warnings=named(who, table["warnings"]))
    except ValueError as exc:
        raise ValueError(named(who, exc)) from None
    raise ValueError("볼 내용을 확인하세요.")


# ------------------------------------------------------------ 문서
def _attendance(m, p, out, options):
    template = options.get("template")
    cols = options.get("neis_cols") or {}
    cols = {k: str(cols.get(k) or d).strip().upper() for k, d in (("grade", "D"), ("class", "F"), ("number", "G"), ("name", "H"))}
    if any(not re.fullmatch("[A-Z]{1,2}", c) for c in cols.values()) or len(set(cols.values())) != 4:
        raise ValueError("나이스 양식의 열은 D, F처럼 서로 다른 영문 열 이름으로 적으세요.")
    for sem in p.semesters:
        if m.has_assignment(p, sem):
            m.export_attendance(p, sem, str(out), neis_template=str(template) if template else None,
                                neis_cols=cols, start_row=max(1, min(50, int(options.get("start_row") or 2))))


def _move_table(m, p, out, options):
    for sem in p.semesters:
        if m.blocks_of(p, sem):
            m.export_timetable_template(p, sem, str(out / f"이동수업표_{sem}학기.xlsx"))


def _table_form(m, p, out, options):
    """고쳐서 다시 넣는 표. 이동 그룹마다 한 파일이고 [엑셀 표 넣기]에서 같은 그룹을 골라 넣는다."""
    for sem in p.semesters:
        for mg in m.move_groups(p, sem):
            blocks = [] if mg.get("outside") else m.group_blocks(p, sem, mg["mid"])
            if blocks:
                name = re.sub(r"[^\w가-힣]+", "_", str(mg.get("name") or mg["mid"]))
                m.write_t_xlsx(p, sem, str(out / f"이동수업표_고치기_{sem}학기_{name}.xlsx"), blocks)


def _everything(m, p, out, options):
    """원본 [변경 반영 파일 모두 다시 만들기]: 한 학년의 결과 파일 전부. 시간표 연결 파일(.moveplan)은 [내보내기] 작업이 만든다."""
    m.export_class_result(p, str(out / "반편성결과.xlsx"))
    _move_table(m, p, out, options)
    for sem in p.semesters:
        if m.has_assignment(p, sem):
            m.export_move_result(p, sem, str(out / f"이동수업결과_{sem}학기.xlsx"))
    _attendance(m, p, out, options)


def _relation_check(m, p, out, options):
    check = m.relation_check(p)
    options["check"] = check
    m.export_relation_report(p, str(out / "담임요청_실현가능성.xlsx"), check=check)


def _elective_review(m, p, out, options):
    from . import elective_review
    elective_review.export(m, p, _file(options), str(out / "선택과목변경_심의자료.xlsx"))


DOCUMENTS = {
    "everything": ("결과 파일", _everything),
    "table_form": ("이동수업 표 고치기", _table_form),
    "student_form": ("학생 자료 고치기", lambda m, p, out, o: m.build_input_template(str(out / "학생자료_고치기.xlsx"), p)),
    "multi_form": ("학년 통합 양식", lambda m, p, out, o: m.build_multi_template(str(out / "학년통합양식.xlsx"), {int(p.settings.get("target_grade") or 2) - 1: p})),
    "move_table": ("이동수업 표", _move_table),
    "attendance": ("선택과목 출석부", _attendance),
    "class_result": ("반편성 결과", lambda m, p, out, o: m.export_class_result(p, str(out / "반편성결과.xlsx"))),
    "feasibility": ("선택과목 변경 가능 여부", lambda m, p, out, o: m.export_change_feasibility(p, str(out / "선택과목_변경가능여부.xlsx"))),
    "relations": ("담임 요청 보고서", lambda m, p, out, o: m.export_relation_report(p, str(out / "담임요청_보고서.xlsx"), o.get("password") or "")),
    "relation_check": ("담임 요청 실현 가능성", _relation_check),
    "staff": ("진급 담당자 보고서", lambda m, p, out, o: m.export_promotion_staff_report(p, str(out / "진급담당자_보고서.xlsx"), o.get("password") or "")),
    "supplement_form": ("보충 자료 입력 양식", lambda m, p, out, o: m.build_supplement_template(p, str(out / "보충자료_입력양식.xlsx"))),
    "elective_review": ("선택과목 변경 심의 자료", _elective_review),
    "electives_form": ("선택과목 일괄 변경 양식", lambda m, p, out, o: m.bulk_elective_template(p, str(out / "선택과목_일괄변경양식.xlsx"))),
}


def document(path, kind, out: Path, options: dict) -> list[str]:
    """문서를 만들고 파일 목록을 돌려준다. 여러 개면 한 압축 파일로 묶는다."""
    import zipfile
    if kind not in DOCUMENTS:
        raise ValueError("만들 문서를 고르세요.")
    m, p = _open(path)
    title, make = DOCUMENTS[kind]
    work = out / "_만드는중"
    work.mkdir(parents=True)
    make(m, p, work, options)
    made = sorted(f for f in work.rglob("*") if f.is_file())
    if not made:
        raise ValueError("이동수업 배정이 없어 만들 문서가 없습니다. 자동 편성을 먼저 실행하세요.")
    grade = p.settings.get("target_grade")
    if len(made) == 1:
        target = out / f"{grade}학년_{made[0].name}"
        made[0].replace(target)
    else:
        target = out / f"{grade}학년_{title.replace(' ', '_')}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            for f in made:
                z.write(f, f.relative_to(work).as_posix())
    import shutil
    shutil.rmtree(work)
    return [str(target)]


def relation_fix(path, out: Path) -> dict:
    """담임 요청 실현 가능성 보고서와, 화면에서 고를 최소 이동 수정안(학생 ID와 반만)."""
    options = {}
    files = document(path, "relation_check", out, options)
    m, p = _open(path)
    check = options["check"]
    plans = []
    for kind, label in (("main", "편성 그룹 안에서"), ("alt", "편성 그룹 밖까지 허용"), ("hard_relaxed", "필수 요청 일부를 풀어서")):
        got = check.get(kind)
        if not got or got["hard_status"] != "ok" or got.get("mode") != "fix":
            continue
        plans.append({"kind": kind, "label": label, "hard_left": sum(bool(d["hard"]) for d in got["dropped"]), "soft_left": sum(not d["hard"] for d in got["dropped"]),
                      "moves": [{"sid": x["sid"], "from": x["from"], "to": x["to"], "outside": bool(x["outside"])} for x in got["moves"]]})
    return {"files": files, "plans": plans, "input_hash": check["input_hash"]}


def import_multi(excel: Path, new_file) -> list[dict]:
    """학년 통합 양식을 학년마다 새 .mban으로 만든다. new_file(이름) → (참조, 경로)"""
    m = programs.load("placement")
    got = m.read_multi_template(str(excel))
    if got["errors"]:
        raise ValueError("양식을 확인하세요. " + " / ".join(map(str, got["errors"]))[:300])
    if not got["grades"]:
        raise ValueError("학생이 들어 있는 학년 시트가 없습니다.")
    targets = [int(e["settings"].get("target_grade") or g + 1) for g, e in got["grades"].items()]
    if len(set(targets)) != len(targets):
        raise ValueError("설정 시트에서 새 학년이 겹칩니다. 학년마다 다른 새 학년을 적으세요.")
    projects = [(m.project_from_multi(e, got["common"], str(excel))) for _g, e in sorted(got["grades"].items())]
    out = []
    for p in projects:
        grade = int(p.settings.get("target_grade") or 2)
        p.settings["out_dir"] = ""
        new, dst = new_file(f"반편성_{grade}학년.mban")
        p.save(str(dst))
        out.append({"ref": new, "grade": grade, "students": len(p.students), "relations": len(p.relations)})
    return out


def reassign(path, dst: Path, semesters, log=None, mid=None, seconds=None, on_stop=None, stop=None) -> list[str]:
    """표는 그대로 두고 학생 좌석만 다시 배정한다(원본 [학생만 재배정]). 중지하면 아무것도 저장하지 않는다."""
    m, p = _open(path)
    if on_stop:
        on_stop(m.cancel_all)

    def check_stop():
        if stop is not None and stop.is_set():
            raise ValueError("계산을 중지했습니다.")

    report = []
    for sem in semesters or p.semesters:
        for mg in list(m.move_groups(p, _sem(sem))):
            if mid is not None and mg["mid"] != mid:
                continue
            if mg.get("outside") or not m.group_blocks(p, sem, mg["mid"]):
                continue
            check_stop()              # 원본 run_group은 시작할 때 취소 표시를 지운다
            try:
                result = m.run_group(p, sem, mg["mid"], log=log, make_table=False, time_limit=seconds)
            except ValueError as exc:
                check_stop()
                if isinstance(exc, m.TableInfeasible):
                    raise ValueError(anonymous(p, exc)) from None
                raise
            check_stop()
            m.apply_group_result(p, result)
            report += [f"{sem}학기 {mg.get('name') or ''} · {line}" for line in anonymous(p, result["report"])]
    check_stop()
    if not report:
        raise ValueError("다시 배정할 이동수업 표가 없습니다.")
    p.save(str(dst))
    return report
