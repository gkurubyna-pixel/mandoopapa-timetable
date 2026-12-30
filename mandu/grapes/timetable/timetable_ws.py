"""Phase 2-2/2-3 시간표 작업공간 모듈(W-071·W-072).

- 2 학교·교사: 학교명·학년도·학급 수·요일별 교시 수·창체 시간·점심 기준 및 교사 명단 편집
- 3 학교 지정 과목: 본반 과목별 담당 교사·시수 직접 지정, 복수 교사 분배(최대 4명), 행 추가·삭제
- 4 이동수업: 차수별 분반 교사 및 담당 시수 수정
- 5 제약 설정·점검: 교사 금지 교시(배치금지), 블록타임(2+1/2+2) 설정, 사전 점검 요약
- 6 시간표 부분 수정: 반별 시간표 격자 조회, 셀 비우기/값 지정/맞교환/고정 토글, 이동수업 연쇄 해제 확인(`prepare_partial_edit`), 부분 재편성 준비

개인정보·보안(제6조 4항): 벌점 시트와 세부 점수 구조는 절대 읽거나 브라우저로 보내지 않는다.
조회·배포용 사본(.manduy)은 작업 파일로 열 수 없다.
"""
from __future__ import annotations

import copy
from contextlib import contextmanager
import json
import os
import re
import shutil
import tempfile
from pathlib import Path
from types import SimpleNamespace

from mandu.stem.rules import links
from mandu.stem import disk, programs, redact
from . import timetable_runs

DAYS = ("월", "화", "수", "목", "금")
BAN_SCOPE_RE = re.compile(r"^(전체|[1-3]학년|[1-3]-[1-9]\d?)$")


MAX_ANNUAL_BYTES = 150 * 1024 * 1024
VIEW_COPY_ERROR = "조회·배포용 사본은 열거나 편집할 수 없습니다. 로컬 원본 시간표 파일을 열어 주세요."
STALE_RESULT_ERROR = "입력이 바뀌어 옛 시간표는 출력할 수 없습니다. 다시 편성하세요."
UNCONFIRMED_RESULT_ERROR = "학생 검증 오류가 남아 있는 미확정 시간표는 출력하거나 넘길 수 없습니다."
ANNUAL_SIZE_ERROR = "저장할 시간표 파일이 150MB를 넘어 다시 열 수 없습니다. 이전 결과나 불필요한 자료를 정리한 뒤 다시 저장하세요."


class ViewCopyError(ValueError):
    pass


def read_annual(path: Path) -> dict:
    path = Path(path)
    with path.open("rb") as stream:
        size = os.fstat(stream.fileno()).st_size
        if size > MAX_ANNUAL_BYTES:
            raise ValueError("연간 작업 파일이 너무 큽니다(150MB 제한).")
        content = stream.read(size + 1)
        if len(content) > size:
            raise ValueError("연간 작업 파일이 읽는 동안 바뀌었습니다. 다시 열어 주세요.")
    raw = json.loads(content.decode("utf-8-sig"))
    if not isinstance(raw, dict):
        raise ValueError("연간 작업 파일(.manduy)을 선택하세요.")
    if raw.get("redacted") or redact.is_view_copy(raw):
        raise ViewCopyError(VIEW_COPY_ERROR)
    return raw


def _open_annual(m, path: Path, tmp_dir: Path) -> dict:
    read_annual(path)
    return programs.load_timetable(m, path, tmp_dir)


def save_annual_checked(m, path, annual, limit=MAX_ANNUAL_BYTES):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        staged = Path(tmp) / path.name
        m.save_annual(str(staged), annual)
        if staged.stat().st_size > limit:
            raise ValueError(ANNUAL_SIZE_ERROR)
        if path.is_file():
            backup = path.with_name(path.name + ".bak")
            staged_backup = staged.with_name(backup.name)
            shutil.copy2(path, staged_backup)
            disk.swap(staged_backup, backup)
        disk.swap(staged, path)


def result_stale(m, term, table, subjects):
    signature = term.get("result_signature")
    return bool(signature) and signature != m.work_signature(term, table, subjects)


def check_result(m, term, table=None, subjects=None, *, for_output, current=True):
    if for_output and term.get("result_unconfirmed"):
        raise ValueError(UNCONFIRMED_RESULT_ERROR)
    if current and term.get("result_signature"):
        opened = table is None
        if opened:
            table, subjects = m.decode_books(term)
        try:
            if result_stale(m, term, table, subjects):
                raise ValueError(STALE_RESULT_ERROR)
        finally:
            if opened:
                table.close()
                subjects.close()


def _serialize_term_grid(m, table) -> dict:
    """table['Sheet1']의 반별 격자와 이동수업·부분수정 핀 정보를 반환한다(벌점 시트 미접근)."""
    E = m.backend()
    ws = table["Sheet1"]
    slots = []
    col_map = {}
    for cell in ws[1][1:]:
        sk = E.slot_key(cell.value)
        if sk:
            label = f"{sk[0]}{sk[1]}"
            slots.append({"label": label, "day": sk[0], "period": int(sk[1]), "col": cell.column})
            col_map[cell.column] = label

    meta = m.read_json_sheet(table, "연간이동구조", {}) or {}
    occ_list = meta.get("occurrences") or []
    occ_by_code = {(o["grade"], o["code"]): o for o in occ_list}
    partial_cfg = m.read_json_sheet(table, m.PARTIAL_EDIT_SHEET, {}) or {}
    pins = partial_cfg.get("pins") or {}
    pinned_pos = {(int(v["grade"]), str(v["day"]), int(v["period"])) for v in pins.values() if isinstance(v, dict)}
    explicit_locks = E.read_move_locks(table)

    # 이동수업 연쇄 해제 미리보기(각 (학년, 코드) 해제 시 함께 풀리는 칸 목록)
    move_links = {}
    if occ_list:
        pos_by_id = m.occurrence_positions(table)
        occ_by_id = {o["id"]: o for o in occ_list}
        for (g, code), o in occ_by_code.items():
            rel_ids = m.partial_release_closure(table, {o["id"]})
            affected = []
            for oid in sorted(rel_ids):
                oo = occ_by_id.get(oid)
                pos = pos_by_id.get(oid)
                if not oo or not pos:
                    continue
                sl = f"{pos[0]}{int(pos[1])}"
                for c_num in oo.get("participants") or []:
                    affected.append({"class_label": f"{oo['grade']}-{c_num}", "slot": sl, "code": oo["code"]})
            move_links[f"{g}:{code}"] = affected

    rows = []
    for row in ws.iter_rows(min_row=2):
        ck = E.class_key(row[0].value)
        if not ck:
            continue
        grade, cls = int(ck[0]), int(ck[1])
        class_label = str(row[0].value).strip()
        cells = []
        for s in slots:
            val = str(ws.cell(row[0].row, s["col"]).value or "").strip()
            occ = occ_by_code.get((grade, val)) if val else None
            cells.append({
                "slot": s["label"],
                "value": val,
                "is_move": bool(occ) or bool(val and E.is_ascii_move_code(val)),
                "is_block": bool(val and E.is_block_label(val)),
                "pinned": bool(occ) and occ["id"] in pins and (grade, s["day"], s["period"]) in pinned_pos,
                "locked": (grade, s["day"], s["period"]) in explicit_locks,
            })
        rows.append({"class_label": class_label, "grade": grade, "cls": cls, "cells": cells})

    return {
        "slots": [s["label"] for s in slots],
        "rows": rows,
        "partial_active": bool(partial_cfg.get("active")),
        "released_count": len(partial_cfg.get("released") or []),
        "pinned_count": len(pins),
        "move_links": move_links,
    }


def _serialize_normal_courses(m, subjects) -> list[dict]:
    """subjects 워크북에서 본반(일반) 과목 행과 담당 교사·시수 배분을 읽는다."""
    E = m.backend()
    out = []
    for sheet in E.subject_sheet_names(subjects):
        ws = subjects[sheet]
        for row in range(2, ws.max_row + 1):
            vals = [ws.cell(row, c).value for c in range(1, 15)]
            if not any(v is not None for v in vals) or vals[5]:
                continue
            teachers = []
            for idx in range(6, 14, 2):
                tname = str(vals[idx] or "").strip()
                thrs = vals[idx + 1]
                if tname:
                    try:
                        h = int(thrs) if thrs not in (None, "") else 0
                    except (TypeError, ValueError):
                        h = 0
                    teachers.append({"teacher": tname, "hours": h})
            try:
                grade = int(vals[0]) if vals[0] not in (None, "") else 1
            except (TypeError, ValueError):
                grade = 1
            try:
                hours = int(vals[3]) if vals[3] not in (None, "") else 0
            except (TypeError, ValueError):
                hours = 0
            try:
                home = int(vals[4]) if vals[4] not in (None, "") else 1
            except (TypeError, ValueError):
                home = 1
            out.append({
                "sheet": sheet,
                "row": row,
                "grade": grade,
                "bucket": str(vals[1] or "").strip(),
                "subject": str(vals[2] or "").strip(),
                "hours": hours,
                "home": home,
                "teachers": teachers,
            })
    return out


def _serialize_constraints(m, table, term: dict) -> dict:
    """교사 금지 교시(배치금지) 및 블록타임 설정(블록타임설정)을 읽는다."""
    bans = []
    if "배치금지" in table.sheetnames:
        ws = table["배치금지"]
        for row in ws.iter_rows(min_row=2, values_only=True):
            if not row or not any(v is not None for v in row):
                continue
            teacher = str(row[0] or "").strip()
            scope = str(row[1] or "전체").strip()
            day = str(row[2] or "").strip()
            try:
                period = int(row[3])
            except (TypeError, ValueError):
                continue
            reason = str(row[4] or "").strip() if len(row) > 4 else ""
            if teacher and day in DAYS:
                bans.append({"teacher": teacher, "scope": scope, "day": day, "period": period, "reason": reason})
    blocks = m.block_config(table)
    waves = [{
        "id": str(w.get("id") or ""),
        "label": str(w.get("label") or w.get("id") or ""),
        "grade": int(w.get("grade") or 2),
        "hours": int(w.get("hours") or 0),
    } for w in (term.get("waves") or [])]
    return {
        "bans": bans,
        "blocks": blocks,
        "block_patterns": list(m.BLOCK_PATTERNS.keys()),
        "waves": waves,
    }


def _moving_choices(m, term, section):
    return m.teachers_for(section["subject"], section["bucket"], term["roster"],
                          term.get("extras", {}).get(section["id"], []))


def _moving_sections(m, term):
    conflicts = {ref["section_id"] for issue in m.moving_teacher_conflicts(term) for ref in issue["refs"]}
    rows = []
    for wave in term["waves"]:
        for section in wave["sections"]:
            rows.append({
                "wave": wave["id"], "id": section["id"], "grade": wave["grade"],
                "label": wave["label"], "hours": wave["hours"], "room": section["room"],
                "fixed": section.get("fixed"), "subject": section["subject"], "bucket": section["bucket"],
                "choices": _moving_choices(m, term, section),
                "teachers": [{"teacher": part["teacher"], "hours": part["hours"]}
                             for part in section.get("teachers", []) if part.get("teacher")],
                "conflict": section["id"] in conflicts,
            })
    return rows


def _change_moving_teachers(m, term, updates):
    if not isinstance(updates, list) or not updates:
        raise ValueError("변경할 이동수업 분반을 선택하세요.")
    sections = {(w["id"], s["id"]): (w, s) for w in term["waves"] for s in w["sections"]}
    for row in updates:
        if not isinstance(row, dict):
            raise ValueError("분반 입력을 확인하세요.")
        target = sections.pop((str(row.get("wave")), str(row.get("id"))), None)
        if not target:
            raise ValueError("존재하지 않거나 중복된 차수·분반입니다.")
        wave, section = target
        hours = int(wave["hours"])
        limit = min(hours, 4) if section.get("fixed") else hours
        parts = row.get("teachers")
        if not isinstance(parts, list) or len(parts) > limit:
            raise ValueError(f"이 분반에는 최대 {limit}명까지 배정할 수 있습니다.")
        allowed = _moving_choices(m, term, section)
        teachers = []
        for part in parts:
            if not isinstance(part, dict) or part.get("teacher") not in allowed:
                raise ValueError("해당 분반의 담당 가능 교사 중에서 선택하세요.")
            n = part.get("hours")
            if type(n) is not int or not 1 <= n <= hours:
                raise ValueError(f"담당 시수는 1~{hours} 사이의 정수로 입력하세요.")
            teachers.append({"teacher": part["teacher"], "hours": n})
        if teachers and sum(t["hours"] for t in teachers) != hours:
            raise ValueError(f"교사별 시수 합계를 {hours}시간으로 맞추세요.")
        section["teachers"] = teachers
    # 교사 맞교환도 가능하도록 모든 변경을 반영한 뒤 동시 담당을 확인한다.
    conflicts = m.moving_teacher_conflicts(term)
    if conflicts:
        refs = conflicts[0]["refs"]
        locations = ", ".join(f'{r["grade"]}학년 {r["caption"]} {r["room"]}실' for r in refs)
        raise ValueError(f"같은 시간에 교사 배정이 겹칩니다. {locations}")
    term["moves_dirty"] = term["assignment_needs_seed"] = True
    m.invalidate_structural_result(term, "이동수업 담당 교사가 변경되었습니다. 다시 편성하세요.")


def _serialize_preflight(m, term: dict, normal_courses: list[dict], constraints: dict, grid: dict) -> dict:
    """5 점검·자동 편성용 사전 점검 요약을 반환한다(벌점 세부값 미노출)."""
    normal_total = len(normal_courses)
    normal_assigned = sum(1 for c in normal_courses if c["teachers"] and sum(t["hours"] for t in c["teachers"]) >= c["hours"] and c["hours"] > 0)
    normal_unassigned = normal_total - normal_assigned

    moving_total = 0
    moving_assigned = 0
    for w in term.get("waves") or []:
        for s in w.get("sections") or []:
            moving_total += 1
            tlist = s.get("teachers") or []
            if tlist and sum(int(t.get("hours") or 0) for t in tlist) >= int(w.get("hours") or 0):
                moving_assigned += 1
    moving_unassigned = moving_total - moving_assigned

    shortages = links.teacher_shortages(m, term)
    return {
        "normal_total": normal_total,
        "normal_assigned": normal_assigned,
        "normal_unassigned": normal_unassigned,
        "moving_total": moving_total,
        "moving_assigned": moving_assigned,
        "moving_unassigned": moving_unassigned,
        "shortage_count": len(shortages),
        "shortages": shortages,
        "ban_count": len(constraints["bans"]),
        "block_normal_count": len(constraints["blocks"].get("normal") or []),
        "block_moving_count": len(constraints["blocks"].get("moving") or {}),
        "partial_active": grid["partial_active"],
        "released_count": grid["released_count"],
        "pinned_count": grid["pinned_count"],
        "ready": normal_unassigned == 0 and moving_unassigned == 0 and len(shortages) == 0,
    }


def serialize_timetable_project(m, annual: dict, ref: str, semester: int = 1) -> dict:
    sem = str(semester) if str(semester) in ("1", "2") else "1"
    other_sem = "2" if sem == "1" else "1"
    term = annual["terms"][sem]
    other_term = annual["terms"][other_sem]
    table, _subjects = m.decode_books(term)
    E = m.backend()
    settings = E.read_settings(table)[0]

    roster_out = [{
        "id": str(t.get("id") or ""),
        "name": str(t.get("name") or ""),
        "bucket": str(t.get("bucket") or ""),
        "link": str(t.get("link") or ""),
        "auto_link": bool(t.get("auto_link", True)),
        "childcare": str(t.get("childcare") or "없음"),
        "childcare_days": str(t.get("childcare_days") or ""),
        "target": int(19 if t.get("target") in (None, "") else t["target"]),
        "note": str(t.get("note") or ""),
    } for t in (term.get("roster") or [])]

    other_roster = [{
        "id": str(t.get("id") or ""),
        "name": str(t.get("name") or ""),
        "bucket": str(t.get("bucket") or ""),
    } for t in (other_term.get("roster") or [])]

    gp = term.get("grade_periods") or m.term_periods(int(sem))
    class_counts = settings.get("class_counts") or {"1": 8, "2": 8, "3": 8}
    activities = settings.get("activities") or {"1": [], "2": [], "3": []}
    grid = _serialize_term_grid(m, table)
    normal_courses = _serialize_normal_courses(m, _subjects)
    constraints = _serialize_constraints(m, table, term)
    moving = _moving_sections(m, term)
    preflight = _serialize_preflight(m, term, normal_courses, constraints, grid)
    if any(row["conflict"] for row in moving):
        preflight["ready"] = False

    return {
        "ref": ref,
        "semester": int(sem),
        "school": str(annual.get("school") or settings.get("school_name") or ""),
        "year": int(annual.get("year") or settings.get("year") or 2027),
        "history_weight": int(1 if annual.get("history_weight") in (None, "") else annual["history_weight"]),
        "settings": {
            "class_counts": {g: int(class_counts.get(g, 8)) for g in ("1", "2", "3")},
            "grade_periods": {g: {d: int((gp.get(g) or {}).get(d, 7)) for d in DAYS} for g in ("1", "2", "3")},
            "activities": {g: list(activities.get(g) or []) for g in ("1", "2", "3")},
            "lunch_after": int(settings.get("lunch_after") or 4),
            "pe_max": int(settings.get("pe_max") or 2),
            "childcare_last": str(settings.get("childcare_last") or "7교시"),
            "block_labels": list(settings.get("block_labels") or []),
        },
        "roster": roster_out,
        "other_roster": other_roster,
        "childcare_options": list(E.CHILDCARE_TYPES),
        "waves_count": len(term.get("waves") or []),
        "courses_count": len(term.get("courses") or []),
        "has_result": bool(term.get("result")),
        "result_stale": result_stale(m, term, table, _subjects),
        "result_unconfirmed": bool(term.get("result_unconfirmed")),
        "requires_mode": programs.requires_mode(m, table),
        "placement_mode": str(term.get("placement_mode") or "fresh"),
        "normal_courses": normal_courses,
        "moving_sections": moving,
        "subject_sheets": list(E.subject_sheet_names(_subjects)),
        "constraints": constraints,
        "preflight": preflight,
        "grid": grid,
    }


def load_timetable_workspace(path: Path, ref: str, semester: int = 1) -> dict:
    m = programs.load("timetable")
    with tempfile.TemporaryDirectory() as tmp:
        annual = _open_annual(m, path, Path(tmp))
        result = serialize_timetable_project(m, annual, ref, semester=semester)
        result["options"] = timetable_runs.public_candidates(path.parent) if _own_run(path, semester) else []
        return result


def _own_run(path, semester):
    try:
        order = json.loads((path.parent.parent / "작업.json").read_text(encoding="utf-8"))
        return order["task"] == "timetable.solve" and int(order["args"]["semester"]) == int(semester)
    except (OSError, ValueError, KeyError, TypeError):
        return False


@contextmanager
def result_book(src, semester, index, tmp, for_output=True):
    m = programs.load("timetable")
    annual = _open_annual(m, src, tmp)
    term = annual["terms"][str(semester)]
    check_result(m, term, for_output=for_output, current=index is None)
    if index is None:
        path = Path(term.get("result") or "")
    elif _own_run(src, semester):
        path = timetable_runs.candidate(src.parent, index)["path"]
    else:
        raise ValueError("이 작업에서 해당 학기 후보를 찾을 수 없습니다.")
    if not path.is_file():
        raise ValueError("저장된 시간표 결과가 없습니다.")
    yield path, {**grid_labels(term), "result_unconfirmed": bool(term.get("result_unconfirmed"))}


def grid_labels(term):
    settings = term["settings"]
    classes = {f"{g}-{c}" for g, n in settings["class_counts"].items() for c in range(1, int(n) + 1)}
    teachers = {t["name"] for t in term["roster"] if t.get("name")}
    slots = {f"{d}{n}교시" for d, count in settings["periods"].items() for n in range(1, int(count)+1)}
    return {"반시간표": classes, "교사시간표": teachers, "slots": slots}


def _replace_roster(m, E, annual, sem, table, subjects, roster):
    """교사 명단을 바꾼다. 이름을 바꾸면 배정된 수업·금지·결과표도, 연결된 다른 학기 교사도 함께 바꾼다(원본 roster_changed와 같음)."""
    term, other = annual["terms"][sem], annual["terms"]["2" if sem == "1" else "1"]
    before = {t["id"]: t for t in term.get("roster") or [] if t.get("id")}
    now = {t["id"]: t for t in roster}
    names = [t["name"] for t in roster if t["name"]]
    if len(names) != len(set(names)):
        raise ValueError("같은 학기의 교사 이름이 중복됩니다.")
    for ident, old in before.items():
        if ident in now and old.get("name") and not now[ident]["name"]:
            raise ValueError("기존 이름은 빈칸 대신 새 이름으로 바꾸세요. 뺄 때는 삭제를 사용하세요.")

    for ident, old in before.items():
        if ident in now:
            continue
        if old.get("name"):
            if any(p["teacher"] == old["name"] for w in term.get("waves") or [] for s in w["sections"] for p in s["teachers"]):
                raise ValueError("이동수업 담당을 변경한 뒤 교사를 삭제하세요.")
            E.delete_teacher(table, subjects, old["name"])
        term["roster"] = [t for t in term["roster"] if t.get("id") != ident]
        for t in other.get("roster") or []:
            if t.get("link") == ident:
                t["link"], t["auto_link"] = "", False

    # 연결은 양쪽 학기에 같이 적는다.
    mates = {t["id"]: t for t in other.get("roster") or [] if t.get("id")}
    taken = [t["link"] for t in roster if t.get("link")]
    if len(taken) != len(set(taken)):
        raise ValueError("다른 학기의 한 교사에 여러 명을 연결할 수 없습니다.")
    for t in roster:
        if t.get("link") and t["link"] not in mates:
            t["link"] = ""
        if t.get("link") == (before.get(t["id"]) or {}).get("link", ""):
            continue
        t["auto_link"] = False
        for x in mates.values():
            if x.get("link") == t["id"]:
                x["link"] = ""
        if t.get("link"):
            mates[t["link"]]["link"] = t["id"]

    pairs = [(before[i]["name"], t["name"]) for i, t in now.items() if i in before and before[i].get("name") and before[i]["name"] != t["name"]]
    mate_pairs = [(before[i]["name"], t["name"], mates[t["link"]]) for i, t in now.items()
                  if t.get("link") and i in before and before[i].get("name") and before[i]["name"] != t["name"]
                  and mates[t["link"]].get("name") == before[i]["name"]]

    def rename(target, a, b, changes):
        # 두 사람의 이름을 맞바꿔도 섞이지 않게 임시 이름을 거친다.
        steps = [(old, "임시" + m.uid()[:12], new) for old, new in changes]
        if steps:
            m.sync_roster(target, a, b)          # 엑셀 명단에 옛 이름이 있어야 원본 함수가 이름을 바꾼다
        for old, temp, _new in steps:
            m.rename_term_references(target, a, b, old, temp)
        for _old, temp, new in steps:
            m.rename_term_references(target, a, b, temp, new)
        if steps:
            target["moves_dirty"] = True

    def fresh(target, a, b):
        return bool(target.get("result_signature")) and target["result_signature"] == m.work_signature(target, a, b)

    only_names = set(before) == set(now) and all(
        {k: v for k, v in t.items() if k not in ("name", "link", "auto_link")}
        == {k: v for k, v in before[i].items() if k not in ("name", "link", "auto_link")} for i, t in now.items())
    was_fresh = only_names and fresh(term, table, subjects)
    rename(term, table, subjects, pairs)
    term["roster"] = roster
    m.sync_roster(term, table, subjects)
    if was_fresh:
        term["result_signature"] = m.work_signature(term, table, subjects)
    if mate_pairs:
        a, b = m.decode_books(other)
        was_fresh = fresh(other, a, b)
        rename(other, a, b, [(old, new) for old, new, _t in mate_pairs])
        for _old, new, t in mate_pairs:
            t["name"] = new
        m.sync_roster(other, a, b)
        if was_fresh:
            other["result_signature"] = m.work_signature(other, a, b)
        m.encode_books(other, a, b)


def apply_timetable_patch(src_path: Path, dst_path: Path, patch: dict, new_ref: str, semester: int = 1) -> dict:
    """시간표 작업안(.manduy)의 학교·교사·부분 수정 변경을 검증 후 새 파일로 저장한다."""
    m = programs.load("timetable")
    E = m.backend()
    sem = str(semester) if str(semester) in ("1", "2") else "1"
    other_sem = "2" if sem == "1" else "1"
    if not isinstance(patch, dict):
        raise ValueError("변경 내용이 올바르지 않습니다.")

    with tempfile.TemporaryDirectory() as tmp:
        annual = _open_annual(m, src_path, Path(tmp))
        term = annual["terms"][sem]
        table, subjects = m.decode_books(term)
        settings = copy.deepcopy(E.read_settings(table)[0])

        if "adopt" in patch:
            if set(patch) != {"adopt", "reason"} or not _own_run(src_path, semester) or not isinstance(patch["reason"], str):
                raise ValueError("해당 편성 결과에서 후보와 채택 사유를 확인하세요.")
            row = timetable_runs.candidate(src_path.parent, patch["adopt"])
            timetable_runs.adopt(m, annual, semester, row, patch["reason"])
            save_annual_checked(m, dst_path, annual)
            return load_timetable_workspace(dst_path, new_ref, semester=int(sem))

        # 1. 학교 기본 정보 및 학급·교시 설정
        sch = patch.get("school")
        if isinstance(sch, dict):
            before = copy.deepcopy(settings)
            old_periods = copy.deepcopy(term.get("grade_periods"))
            if "school" in sch:
                annual["school"] = str(sch["school"] or "").strip()[:40]
                settings["school_name"] = annual["school"]
            if "year" in sch and sch["year"] not in (None, ""):
                yr = int(sch["year"])
                if not (2000 <= yr <= 2200):
                    raise ValueError("학년도는 2000~2200 사이로 입력하세요.")
                annual["year"] = yr
                settings["year"] = yr
            if "history_weight" in sch and sch["history_weight"] not in (None, ""):
                hw = int(sch["history_weight"])
                if not (0 <= hw <= 3):
                    raise ValueError("학기간 반영 강도는 0~3 사이로 입력하세요.")
                annual["history_weight"] = hw
            if isinstance(sch.get("class_counts"), dict):
                cc = dict(settings.get("class_counts") or {"1": 8, "2": 8, "3": 8})
                for g in ("1", "2", "3"):
                    if g in sch["class_counts"]:
                        n = int(sch["class_counts"][g])
                        if not (1 <= n <= 20):
                            raise ValueError(f"{g}학년 학급 수는 1~20 사이로 입력하세요.")
                        cc[g] = n
                settings["class_counts"] = cc
            if isinstance(sch.get("grade_periods"), dict):
                gp = copy.deepcopy(term.get("grade_periods") or m.term_periods(int(sem)))
                for g in ("1", "2", "3"):
                    if isinstance(sch["grade_periods"].get(g), dict):
                        for d in DAYS:
                            if d in sch["grade_periods"][g]:
                                n = int(sch["grade_periods"][g][d])
                                if not (1 <= n <= 9):
                                    raise ValueError("요일별 교시 수는 1~9 사이로 입력하세요.")
                                gp.setdefault(g, {})[d] = n
                term["grade_periods"] = gp
                settings["periods"] = {d: max(gp[g][d] for g in ("1", "2", "3")) for d in DAYS}
            if isinstance(sch.get("activities"), dict):
                acts = dict(settings.get("activities") or {"1": [], "2": [], "3": []})
                for g in ("1", "2", "3"):
                    if g in sch["activities"]:
                        raw_a = sch["activities"][g]
                        if isinstance(raw_a, str):
                            acts[g] = [x.strip() for x in raw_a.split(",") if x.strip()]
                        elif isinstance(raw_a, list):
                            acts[g] = [str(x).strip() for x in raw_a if str(x).strip()]
                settings["activities"] = acts
            if "lunch_after" in sch and sch["lunch_after"] not in (None, ""):
                la = int(sch["lunch_after"])
                if not (1 <= la <= 7):
                    raise ValueError("점심 전 마지막 교시는 1~7 사이로 입력하세요.")
                settings["lunch_after"] = la
            if "pe_max" in sch and sch["pe_max"] not in (None, ""):
                pm = int(sch["pe_max"])
                if not (1 <= pm <= 20):
                    raise ValueError("체육 동시 최대 학급은 1~20 사이로 입력하세요.")
                settings["pe_max"] = pm
                for rule in settings.get("subject_rules", []):
                    if rule.get("name") == "체육관":
                        rule["max"] = pm

            # 원본 apply_school과 같은 순서로 격자와 학년별 수업없음 칸을 맞춘다.
            if old_periods != term.get("grade_periods") or any(
                before.get(k) != settings.get(k) for k in ("class_counts", "activities", "periods")
            ):
                E.resize_books(table, subjects, settings)
                term.setdefault("grade_periods", m.term_periods(int(sem)))
                legacy = SimpleNamespace(table=table, settings=settings)
                m.GuidedWindow.apply_grade_limits(SimpleNamespace(term=term, legacy=legacy))

            if "school" in sch or "year" in sch:
                other_term = annual["terms"][other_sem]
                other_table, other_subjects = m.decode_books(other_term)
                other_settings = E.read_settings(other_table)[0]
                for key in ("school_name", "year"):
                    if key in settings:
                        other_settings[key] = settings[key]
                E.write_settings(other_table, other_settings)
                m.encode_books(other_term, other_table, other_subjects)

        # 2. 교사 명단(roster)
        if patch.get("copy_roster_from_other"):
            other = annual["terms"][other_sem].get("roster") or []
            term["roster"] = [dict(copy.deepcopy(t), id=m.uid(), link=t.get("id", "")) for t in other]
            for t, copied in zip(other, term["roster"]):
                t["link"] = copied["id"]
            m.sync_roster(term, table, subjects)
        elif "roster" in patch:
            raw_roster = patch["roster"]
            if not isinstance(raw_roster, list):
                raise ValueError("교사 명단 형식을 확인하세요.")
            existing = {t["id"]: t for t in term.get("roster", []) if t.get("id")}
            seen = set()
            new_roster = []
            for item in raw_roster:
                if not isinstance(item, dict):
                    raise ValueError("교사 항목 형식을 확인하세요.")
                target = int(item.get("target") if item.get("target") not in (None, "") else 19)
                if not (0 <= target <= 40):
                    raise ValueError("권장 시수는 0~40 사이로 입력하세요.")
                teacher_id = str(item.get("id") or m.uid())
                if teacher_id in seen:
                    raise ValueError("교사 ID가 중복됩니다.")
                seen.add(teacher_id)
                old = existing.get(teacher_id, {})
                care = str(item.get("childcare") or "없음").strip()
                if care not in E.CHILDCARE_TYPES and care != old.get("childcare"):
                    raise ValueError("육아시간 유형을 확인하세요.")
                new_roster.append({
                    **old,
                    "id": teacher_id,
                    "name": str(item.get("name") or "").strip()[:30],
                    "bucket": str(item.get("bucket") or "교양").strip()[:30],
                    "link": str(item.get("link") or "").strip(),
                    "auto_link": bool(item.get("auto_link", old.get("auto_link", True))),
                    "childcare": care,
                    "childcare_days": str(item.get("childcare_days") or "").strip()[:20],
                    "target": target,
                    "note": str(item.get("note") or "").strip()[:80],
                })
            _replace_roster(m, E, annual, sem, table, subjects, new_roster)

        # 3. 학교 지정 과목(normal_courses: 본반 과목·담당 교사·복수 교사 분배)
        nc_patch = patch.get("normal_courses")
        if isinstance(nc_patch, dict):
            valid_sheets = set(E.subject_sheet_names(subjects))
            cc_now = settings.get("class_counts") or {"1": 8, "2": 8, "3": 8}

            def _validate_teachers(tlist, max_hours: int) -> list[tuple[str, int]]:
                if not isinstance(tlist, list) or len(tlist) > 4:
                    raise ValueError("담당 교사는 최대 4명까지 지정할 수 있습니다.")
                pairs = []
                total_h = 0
                for item in tlist:
                    if not isinstance(item, dict):
                        raise ValueError("교사 배분 형식을 확인하세요.")
                    tname = str(item.get("teacher") or "").strip()
                    if not tname:
                        continue
                    m.assert_registered(tname, term.get("roster") or [])
                    h = int(item.get("hours") if item.get("hours") not in (None, "") else max_hours)
                    if not (1 <= h <= 12):
                        raise ValueError("교사 시수는 1~12 사이로 입력하세요.")
                    total_h += h
                    pairs.append((tname, h))
                if pairs and max_hours and total_h != max_hours:
                    raise ValueError(f"교사 배분 시수 합({total_h})이 과목 학점({max_hours})과 다릅니다.")
                return pairs

            for upd in nc_patch.get("updates") or []:
                if not isinstance(upd, dict):
                    raise ValueError("과목 수정 형식을 확인하세요.")
                sh = str(upd.get("sheet") or "").strip()
                rnum = int(upd.get("row") or 0)
                if sh not in valid_sheets:
                    raise ValueError(f"없는 교과 시트입니다: {sh}")
                ws_s = subjects[sh]
                if not (2 <= rnum <= ws_s.max_row) or ws_s.cell(rnum, 6).value:
                    raise ValueError(f"수정할 수 없는 본반 과목 행입니다: {sh} {rnum}행")
                if "grade" in upd and upd["grade"] not in (None, ""):
                    g = int(upd["grade"])
                    if g not in (1, 2, 3):
                        raise ValueError("학년은 1~3으로 입력하세요.")
                    ws_s.cell(rnum, 1).value = g
                g_cur = int(ws_s.cell(rnum, 1).value or 1)
                if "bucket" in upd:
                    ws_s.cell(rnum, 2).value = str(upd["bucket"] or "분배 필요").strip()[:30]
                if "subject" in upd:
                    s_name = str(upd["subject"] or "").strip()[:40]
                    if not s_name:
                        raise ValueError("과목명을 입력하세요.")
                    ws_s.cell(rnum, 3).value = s_name
                if "hours" in upd and upd["hours"] not in (None, ""):
                    hrs = int(upd["hours"])
                    if not (1 <= hrs <= 12):
                        raise ValueError("학점은 1~12 사이로 입력하세요.")
                    ws_s.cell(rnum, 4).value = hrs
                hrs_cur = int(ws_s.cell(rnum, 4).value or 1)
                if "home" in upd and upd["home"] not in (None, ""):
                    hm = int(upd["home"])
                    max_c = int(cc_now.get(str(g_cur), 20))
                    if not (1 <= hm <= max_c):
                        raise ValueError(f"반 번호는 1~{max_c} 사이로 입력하세요.")
                    ws_s.cell(rnum, 5).value = hm
                if "teachers" in upd:
                    pairs = _validate_teachers(upd["teachers"], hrs_cur)
                    for col in range(7, 15):
                        ws_s.cell(rnum, col).value = None
                    for idx, (tname, h) in enumerate(pairs):
                        ws_s.cell(rnum, 7 + idx * 2).value = tname
                        ws_s.cell(rnum, 8 + idx * 2).value = h
                term["assignment_needs_seed"] = True

            for add in nc_patch.get("adds") or []:
                if not isinstance(add, dict):
                    raise ValueError("추가할 과목 형식을 확인하세요.")
                g = int(add.get("grade") or 1)
                if g not in (1, 2, 3):
                    raise ValueError("학년은 1~3으로 입력하세요.")
                max_c = int(cc_now.get(str(g), 20))
                hm = int(add.get("home") or 1)
                if not (1 <= hm <= max_c):
                    raise ValueError(f"반 번호는 1~{max_c} 사이로 입력하세요.")
                bucket = str(add.get("bucket") or "분배 필요").strip()[:30]
                s_name = str(add.get("subject") or "").strip()[:40]
                if not s_name:
                    raise ValueError("과목명을 입력하세요.")
                hrs = int(add.get("hours") or 1)
                if not (1 <= hrs <= 12):
                    raise ValueError("학점은 1~12 사이로 입력하세요.")
                pairs = _validate_teachers(add.get("teachers") or [], hrs)
                sheet_name = {"국어": "국어", "영어": "영어", "수학": "수학", "사회": "사회", "과학": "과학"}.get(
                    bucket.split("(")[0], "교양"
                )
                if sheet_name not in valid_sheets:
                    sheet_name = next(iter(E.subject_sheet_names(subjects)))
                row_vals = [g, bucket, s_name, hrs, hm, None] + [None] * 8
                for idx, (tname, h) in enumerate(pairs):
                    row_vals[6 + idx * 2] = tname
                    row_vals[7 + idx * 2] = h
                subjects[sheet_name].append(row_vals)
                term["assignment_needs_seed"] = True

            dels = nc_patch.get("deletes") or []
            if dels:
                by_sh: dict[str, list[int]] = {}
                for item in dels:
                    if not isinstance(item, dict):
                        raise ValueError("삭제할 과목 형식을 확인하세요.")
                    sh = str(item.get("sheet") or "").strip()
                    rnum = int(item.get("row") or 0)
                    if sh not in valid_sheets:
                        raise ValueError(f"없는 교과 시트입니다: {sh}")
                    ws_s = subjects[sh]
                    if not (2 <= rnum <= ws_s.max_row) or ws_s.cell(rnum, 6).value:
                        raise ValueError(f"삭제할 수 없는 본반 과목 행입니다: {sh} {rnum}행")
                    by_sh.setdefault(sh, []).append(rnum)
                for sh, rnums in by_sh.items():
                    for rnum in sorted(set(rnums), reverse=True):
                        subjects[sh].delete_rows(rnum)
                term["assignment_needs_seed"] = True

        # 4. 제약 설정(constraints: 교사 금지 교시 배치금지 + 블록타임 설정)
        c_patch = patch.get("constraints")
        if isinstance(c_patch, dict):
            if "bans" in c_patch:
                raw_bans = c_patch["bans"]
                if not isinstance(raw_bans, list):
                    raise ValueError("교사 금지 교시 목록 형식을 확인하세요.")
                cleaned_bans = []
                for item in raw_bans:
                    if not isinstance(item, dict):
                        raise ValueError("교사 금지 항목 형식을 확인하세요.")
                    tname = str(item.get("teacher") or "").strip()
                    m.assert_registered(tname, term.get("roster") or [])
                    scope = str(item.get("scope") or "전체").strip()
                    if not BAN_SCOPE_RE.match(scope):
                        raise ValueError(f"금지 범위 형식을 확인하세요(전체 / N학년 / N-M): {scope}")
                    day = str(item.get("day") or "").strip()
                    if day not in DAYS:
                        raise ValueError(f"요일을 확인하세요: {day}")
                    period = int(item.get("period") or 0)
                    if not (1 <= period <= 9):
                        raise ValueError("교시는 1~9 사이로 입력하세요.")
                    reason = str(item.get("reason") or "").strip()[:80]
                    cleaned_bans.append([tname, scope, day, period, reason])
                if "배치금지" in table.sheetnames:
                    del table["배치금지"]
                ws_b = table.create_sheet("배치금지")
                ws_b.append(list(E.BAN_HEADERS))
                for b in cleaned_bans:
                    ws_b.append(b)
                term["assignment_needs_seed"] = True

            if "blocks" in c_patch:
                raw_blk = c_patch["blocks"]
                if not isinstance(raw_blk, dict):
                    raise ValueError("블록타임 설정 형식을 확인하세요.")
                cur_blk = m.block_config(table)
                new_normal = []
                seen_norm = set()
                for row in raw_blk.get("normal") if "normal" in raw_blk else cur_blk.get("normal", []):
                    if not isinstance(row, dict):
                        raise ValueError("일반 과목 블록타임 형식을 확인하세요.")
                    g = int(row.get("grade") or 0)
                    hm = int(row.get("home") or 0)
                    subj = str(row.get("subject") or "").strip()
                    pat = str(row.get("pattern") or "").strip()
                    if g not in (1, 2, 3) or not (1 <= hm <= 60) or not subj:
                        raise ValueError("블록타임 학년·반·과목을 확인하세요.")
                    if pat not in m.BLOCK_PATTERNS:
                        raise ValueError("블록타임 패턴은 2+1 또는 2+2만 지원합니다.")
                    key = (g, hm, subj)
                    if key in seen_norm:
                        raise ValueError(f"중복된 블록타임 과목입니다: {g}-{hm} {subj}")
                    seen_norm.add(key)
                    new_normal.append({"grade": g, "home": hm, "subject": subj, "pattern": pat})

                new_moving = {}
                wave_ids = {str(w.get("id")) for w in (term.get("waves") or [])}
                raw_mv = raw_blk.get("moving") if "moving" in raw_blk else cur_blk.get("moving", {})
                if not isinstance(raw_mv, dict):
                    raise ValueError("이동수업 블록타임 형식을 확인하세요.")
                for wid, pat in raw_mv.items():
                    pat_s = str(pat or "").strip()
                    if not pat_s:
                        continue
                    if str(wid) not in wave_ids:
                        raise ValueError(f"없는 이동수업 차수 ID입니다: {wid}")
                    if pat_s not in m.BLOCK_PATTERNS:
                        raise ValueError("블록타임 패턴은 2+1 또는 2+2만 지원합니다.")
                    new_moving[str(wid)] = pat_s

                new_cfg = {"schema": 1, "normal": new_normal, "moving": new_moving}
                if new_cfg != cur_blk:
                    m.write_json_sheet(table, m.BLOCK_TIME_SHEET, new_cfg)
                    term["moves_dirty"] = True
                    term["assignment_needs_seed"] = True

        # 5. 시간표 부분 수정(partial)
        p_patch = patch.get("partial")
        if isinstance(p_patch, dict):
            ws = table["Sheet1"]
            cols = {f"{E.slot_key(c.value)[0]}{E.slot_key(c.value)[1]}": c.column
                    for c in ws[1] if E.slot_key(c.value)}
            rows = {str(row[0].value).strip(): row[0].row
                    for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)}

            if p_patch.get("reset"):
                if m.PARTIAL_EDIT_SHEET in table.sheetnames:
                    del table[m.PARTIAL_EDIT_SHEET]
                term["placement_mode"] = "fresh"
            else:
                if p_patch.get("adopt_result"):
                    res_path = Path(str(term.get("result") or ""))
                    if not res_path.is_file():
                        raise ValueError("불러올 완성 시간표 결과 파일이 없습니다. 먼저 시간표 편성을 실행하세요.")
                    res_wb = m.load_workbook(str(res_path), data_only=True)
                    try:
                        grid_sheet = next((sn for sn in ("반시간표", "학급시간표") if sn in res_wb.sheetnames), None)
                        if not grid_sheet:
                            raise ValueError("결과 엑셀에 '반시간표' 시트가 없습니다.")
                        rws = res_wb[grid_sheet]
                        rcols = {f"{E.slot_key(c.value)[0]}{E.slot_key(c.value)[1]}": c.column
                                 for c in rws[1] if E.slot_key(c.value)}
                        for rrow in rws.iter_rows(min_row=2):
                            cl = str(rrow[0].value or "").strip()
                            if cl not in rows:
                                continue
                            for sl, rcol in rcols.items():
                                if sl in cols:
                                    val = rws.cell(rrow[0].row, rcol).value
                                    ws.cell(rows[cl], cols[sl]).value = str(val).strip() if val not in (None, "") else None
                        if "연간이동구조" in res_wb.sheetnames:
                            res_meta = m.read_json_sheet(res_wb, "연간이동구조", {}) or {}
                            if res_meta:
                                m.write_json_sheet(table, "연간이동구조", res_meta)
                    finally:
                        res_wb.close()
                    m.capture_partial_baseline(table, str(res_path))
                    m.prepare_partial_edit(term, table, subjects)
                if m.PARTIAL_EDIT_SHEET not in table.sheetnames:
                    m.capture_partial_baseline(table, term.get("result", ""))
                changed_any = False
                for key in ("clear_cells", "set_cells"):
                    for item in p_patch.get(key) or []:
                        if not isinstance(item, dict):
                            raise ValueError("시간표 칸 형식을 확인하세요.")
                        cl = str(item.get("class_label") or "").strip()
                        sl = str(item.get("slot") or "").strip()
                        if cl not in rows or sl not in cols:
                            raise ValueError(f"없는 시간표 칸입니다: {cl} {sl}")
                        val = str(item.get("value") or "").strip() if key == "set_cells" else ""
                        changes = m.partial_edit_changes(
                            table, subjects, settings, [(rows[cl], cols[sl])], val)
                        for (row, col), value in changes.items():
                            ws.cell(row, col).value = value
                        changed_any = True

                for sw in p_patch.get("swap_cells") or []:
                    if not isinstance(sw, dict) or not isinstance(sw.get("a"), dict) or not isinstance(sw.get("b"), dict):
                        raise ValueError("맞교환할 두 칸 정보를 확인하세요.")
                    cl_a, sl_a = str(sw["a"].get("class_label") or "").strip(), str(sw["a"].get("slot") or "").strip()
                    cl_b, sl_b = str(sw["b"].get("class_label") or "").strip(), str(sw["b"].get("slot") or "").strip()
                    if cl_a not in rows or sl_a not in cols or cl_b not in rows or sl_b not in cols:
                        raise ValueError("맞교환할 시간표 칸을 찾을 수 없습니다.")
                    va = str(ws.cell(rows[cl_a], cols[sl_a]).value or "").strip()
                    vb = str(ws.cell(rows[cl_b], cols[sl_b]).value or "").strip()
                    if any(v and (E.is_ascii_move_code(v) or E.is_block_label(v)) for v in (va, vb)):
                        raise ValueError("이동수업·창체·수업없음 칸은 직접 맞교환할 수 없습니다. 칸을 비운 뒤 부분 재편성을 실행하세요.")
                    ws.cell(rows[cl_a], cols[sl_a]).value = vb or None
                    ws.cell(rows[cl_b], cols[sl_b]).value = va or None
                    changed_any = True

                for tp in p_patch.get("toggle_pins") or []:
                    if not isinstance(tp, dict):
                        raise ValueError("고정 토글 형식을 확인하세요.")
                    cl = str(tp.get("class_label") or "").strip()
                    sl = str(tp.get("slot") or "").strip()
                    want_pin = bool(tp.get("pin"))
                    if cl not in rows or sl not in cols:
                        raise ValueError(f"없는 시간표 칸입니다: {cl} {sl}")
                    if not want_pin:
                        changes = m.partial_edit_changes(table, subjects, settings, [(rows[cl], cols[sl])], "")
                        for (row, col), value in changes.items():
                            ws.cell(row, col).value = value
                        changed_any = True
                    else:
                        # 격자에 이동수업 코드가 살아 있으면 핀 유지 상태로 prepare_partial_edit 재계산
                        val = str(ws.cell(rows[cl], cols[sl]).value or "").strip()
                        if not val:
                            raise ValueError("이미 비워진 칸은 고정으로 되돌릴 수 없습니다. 부분 재편성 또는 초기화를 사용하세요.")
                        cfg_p = m.read_json_sheet(table, m.PARTIAL_EDIT_SHEET, {}) or {}
                        meta = m.read_json_sheet(table, "연간이동구조", {}) or {}
                        g_num = int(E.class_key(ws.cell(rows[cl], 1).value)[0])
                        occ = next((o for o in meta.get("occurrences", []) if o["grade"] == g_num and o["code"] == val), None)
                        if occ and occ["id"] in (cfg_p.get("released") or []):
                            cfg_p["released"] = [x for x in cfg_p["released"] if x != occ["id"]]
                            m.write_json_sheet(table, m.PARTIAL_EDIT_SHEET, cfg_p)
                        changed_any = True

                if changed_any:
                    m.prepare_partial_edit(term, table, subjects)

        if "moving_sections" in patch:
            _change_moving_teachers(m, term, patch["moving_sections"])
        E.write_settings(table, settings)
        m.encode_books(term, table, subjects)
        annual["terms"][sem] = term
        save_annual_checked(m, dst_path, annual)

    return load_timetable_workspace(dst_path, new_ref, semester=int(sem))
