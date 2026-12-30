"""Phase 2-2 반편성·이동수업 작업공간 모듈(W-071).

- 1 학생 자료 마법사(ImportWizard) 미리보기 및 import_presets.json 호환 프리셋 관리
- 2 담임 요청(relations) 조회·추가·수정·삭제 및 충족 여부 실시간 점검
- 3 선택 묶음(subjects·groups) 조회·편집
- 4 이동수업 틀(settings.joint: 운영 방식·고정반 최소·교사 자원) 편집
- 6 반 조정(학생 반 이동·남녀/성적/관계 실시간 검사·번호 재부여)
- 8 이동수업 조정(차수·교실별 학생 배정 확인 및 동일 과목 좌석 이동)

개인정보 보호(제6조): 학생 실명·구학번·신학번은 브라우저 응답에 노출하지 않고 sid와 익명 통계만 반환한다.
원본 파일(legacy/)과 기존 작업 파일은 수정하지 않는다.
"""
from __future__ import annotations

import copy
import json
import re
from contextlib import contextmanager
from datetime import datetime
from threading import Lock
from collections import Counter
from pathlib import Path

from mandu.stem.rules import links
from mandu.stem import disk, programs


# 원본 프로그램이 읽는 값은 한글이다. 화면·API는 영문 부호를 쓰고 저장할 때 원본 값으로 바꾼다.
REL_KINDS = {"separate": "분리", "same": "같은반"}
REL_LEVELS = {"hard": "필수", "soft": "희망"}
REL_KIND_CODES = {v: k for k, v in REL_KINDS.items()}
REL_LEVEL_CODES = {v: k for k, v in REL_LEVELS.items()}
VALID_JOINT_OPS = {"전체 이동", "반 묶음 이동"}


def _col_letter(idx0: int) -> str:
    s = ""
    n = int(idx0) + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def _read_presets_file(preset_file: Path) -> dict:
    if not preset_file.is_file():
        return {}
    try:
        data = json.loads(preset_file.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _write_presets_file(preset_file: Path, data: dict) -> None:
    preset_file.parent.mkdir(parents=True, exist_ok=True)
    temp = preset_file.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    disk.swap(temp, preset_file)


def list_wizard_presets(preset_file: Path) -> list[dict]:
    data = _read_presets_file(preset_file)
    out = []
    for sig, st in data.items():
        if not isinstance(st, dict):
            continue
        cols = st.get("columns") or {}
        subj_cnt = sum(1 for v in cols.values() if isinstance(v, dict) and v.get("role") in ("subject", "subject_name"))
        out.append({
            "signature": sig,
            "label": sig.split("::", 1)[-1][:80] or sig[:80],
            "mode": st.get("mode", "students"),
            "data_start": st.get("data_start"),
            "subject_count": subj_cnt,
        })
    return out


def normalize_import_cfg(raw: dict, base_cfg: dict, max_row: int, max_col: int) -> dict:
    """ImportWizard 설정을 검증·정규화한다(0-기반 인덱스)."""
    if not isinstance(raw, dict):
        raise ValueError("가져오기 설정 형식을 확인하세요.")
    cfg = copy.deepcopy(base_cfg)
    for k in ("sem_row", "subject_row", "data_start", "data_end"):
        if k in raw:
            v = raw[k]
            if v in (None, ""):
                if k in ("data_start", "data_end"):
                    raise ValueError(f"{k} 행 번호를 입력하세요.")
                cfg[k] = None
            else:
                n = int(v)
                if not (0 <= n < max_row):
                    raise ValueError(f"행 번호({n + 1}행)가 시트 범위를 벗어났습니다.")
                cfg[k] = n
    if cfg["data_start"] > cfg["data_end"]:
        raise ValueError("자료 시작 행은 끝 행보다 클 수 없습니다.")
    if "header_rows" in raw:
        hrs = raw["header_rows"]
        if not isinstance(hrs, list):
            raise ValueError("머리글 행 목록을 확인하세요.")
        cfg["header_rows"] = sorted({int(x) for x in hrs if 0 <= int(x) < max_row})
    if "exclude_rows" in raw:
        ex = raw["exclude_rows"]
        if not isinstance(ex, list):
            raise ValueError("제외 행 목록을 확인하세요.")
        cfg["exclude_rows"] = sorted({int(x) for x in ex if 0 <= int(x) < max_row})
    if "skip_blank_name" in raw:
        cfg["skip_blank_name"] = bool(raw["skip_blank_name"])
    if "columns" in raw:
        cols_raw = raw["columns"]
        if not isinstance(cols_raw, dict):
            raise ValueError("열 지정 형식을 확인하세요.")
        cols = {}
        for ck, meta in cols_raw.items():
            ci = int(ck)
            if not (0 <= ci < max_col) or not isinstance(meta, dict):
                raise ValueError("열 지정 범위를 확인하세요.")
            role = str(meta.get("role") or "skip")
            entry = {"role": role}
            if role in ("subject", "subject_name"):
                entry["sem"] = str(meta.get("sem") or "1")
                subj = meta.get("subject") if meta.get("subject") is not None else meta.get("name")
                if subj is not None:
                    entry["subject"] = str(subj).strip()
                if meta.get("group"):
                    entry["group"] = str(meta["group"]).strip()
                if meta.get("credits") is not None:
                    entry["credits"] = meta["credits"]
                if meta.get("max_sim") is not None:
                    entry["max_sim"] = meta["max_sim"]
            cols[ci] = entry
        cfg["columns"] = cols
    return cfg


def label(st) -> str:
    """화면에 적는 학생: 새 학번(없으면 지금 학번)과 이름."""
    return f"{st.get('new_id') or st.get('old_id') or ''} {st.get('name') or ''}".strip() or st["sid"]


def labels(p) -> dict:
    return {st["sid"]: label(st) for st in p.students}


def named(who: dict, value):
    """안내 문구에 섞인 학생 ID를 학번과 이름으로 바꾼다. 원본 문구의 이름은 그대로 둔다."""
    if isinstance(value, (list, tuple)):
        return [named(who, x) for x in value]
    if not who:
        return str(value or "")
    pattern = "|".join(re.escape(x) for x in sorted(who, key=len, reverse=True))
    return re.sub(rf"(?<![0-9A-Za-z])(?:{pattern})(?![0-9A-Za-z])", lambda hit: who[hit[0]], str(value or ""))


def wizard_sheet(sheets, sheet):
    if not sheets:
        raise ValueError("시트가 없는 파일입니다.")
    if sheet is not None and sheet not in sheets:
        raise ValueError("선택한 시트를 찾을 수 없습니다.")
    return sheets[0] if sheet is None else sheet


def preview_wizard(path: Path, preset_file: Path, sheet: str | None = None,
                   cfg_override: dict | None = None) -> dict:
    """학생 선택과목 엑셀을 ImportWizard 방식으로 미리보기·검증한다. 열을 맞게 읽었는지 볼 수 있게 이름과 학번도 보인다."""
    m = programs.load("placement")
    sheets = m.sheet_names(str(path))
    chosen = wizard_sheet(sheets, sheet)
    grid, merged = m.read_grid(str(path), chosen)
    if not grid:
        raise ValueError("비어 있는 시트입니다.")
    max_row = len(grid)
    max_col = max((len(r) for r in grid), default=0)
    base_cfg = m.auto_detect(grid, merged)
    sig = m.signature(grid, base_cfg)

    presets_data = _read_presets_file(preset_file)
    matched_preset = False
    if cfg_override is not None:
        cfg = normalize_import_cfg(cfg_override, base_cfg, max_row, max_col)
    elif sig in presets_data and isinstance(presets_data[sig], dict):
        st = copy.deepcopy(presets_data[sig])
        st["columns"] = {int(c): v for c, v in (st.get("columns") or {}).items()}
        st["data_end"] = base_cfg["data_end"]
        cfg = normalize_import_cfg(st, base_cfg, max_row, max_col)
        matched_preset = True
    else:
        cfg = base_cfg

    parsed = m.parse_with_mapping(grid, cfg)

    # 구학번 앞자리 분포로 진급 학년 추천(실제 학번은 반환하지 않음)
    first_digits = Counter()
    zero_choice_rows = []
    for st in parsed.get("students") or []:
        oid = str(st.get("old_id") or "").strip()
        if re.fullmatch(r"\d{4,5}", oid):
            first_digits[oid[0]] += 1
        picks = sum(len(v) for v in (st.get("electives") or {}).values())
        if picks == 0:
            zero_choice_rows.append(st["row"])

    recommended_grade = 2
    grade_reason = "구학번 앞자리를 찾지 못해 기본 2학년으로 제안했습니다. 실제 진급 학년을 확인하세요."
    if first_digits:
        top_digit, top_cnt = first_digits.most_common(1)[0]
        if top_digit == "1":
            recommended_grade = 2
            grade_reason = f"구학번 앞자리 '1'이 {top_cnt}명 → 진급 2학년으로 추천합니다."
        elif top_digit == "2":
            recommended_grade = 3
            grade_reason = f"구학번 앞자리 '2'가 {top_cnt}명 → 진급 3학년으로 추천합니다."
        elif top_digit == "3":
            recommended_grade = 3
            grade_reason = f"구학번 앞자리 '3'이 {top_cnt}명 → 3학년 자료로 보입니다. 진급 학년을 확인하세요."

    # 열 요약과 미리보기 격자
    columns_summary = []
    for c in range(max_col):
        meta = (cfg.get("columns") or {}).get(c) or {"role": "skip"}
        role = meta.get("role", "skip")
        columns_summary.append({
            "index": c,
            "letter": _col_letter(c),
            "role": role,
            "sem": str(meta.get("sem") or ""),
            "name": str(meta.get("subject") or meta.get("name") or ""),
            "group": str(meta.get("group") or ""),
        })

    header_set = set(cfg.get("header_rows") or [])
    preview_rows = []
    end = min(max_row, cfg["data_end"] + 1, cfg["data_start"] + 15)
    for r in range(cfg["data_start"], end):
        vals = []
        for col in columns_summary:
            c = col["index"]
            value = grid[r][c] if c < len(grid[r]) else None
            if not m.text(value):
                vals.append("")
            elif col["role"] == "subject":
                vals.append("✓" if m.is_selected(value) else "–")
            else:
                vals.append(m.text(value)[:40])
        preview_rows.append({"row": r, "row1": r + 1, "is_header": r in header_set, "excluded": r in (cfg.get("exclude_rows") or []), "cells": vals})

    subj_counts = {str(sem): len(subs) for sem, subs in (parsed.get("subjects") or {}).items()}
    return {
        "sheets": sheets,
        "selected_sheet": chosen,
        "max_row": max_row,
        "max_col": max_col,
        "signature": sig,
        "matched_preset": matched_preset,
        "presets": list_wizard_presets(preset_file),
        "cfg": {
            "header_rows": list(cfg.get("header_rows") or []),
            "sem_row": cfg.get("sem_row"),
            "subject_row": cfg.get("subject_row"),
            "data_start": cfg["data_start"],
            "data_end": cfg["data_end"],
            "exclude_rows": list(cfg.get("exclude_rows") or []),
            "skip_blank_name": bool(cfg.get("skip_blank_name", True)),
            "columns": {str(k): v for k, v in (cfg.get("columns") or {}).items()},
        },
        "columns_summary": columns_summary,
        "preview_rows": preview_rows,
        "student_count": len(parsed.get("students") or []),
        "subject_counts": subj_counts,
        "sem_ranges": m.format_sem_ranges(cfg),
        "recommended_grade": recommended_grade,
        "grade_reason": grade_reason,
        "zero_choice_rows": zero_choice_rows[:20],
        "zero_choice_count": len(zero_choice_rows),
        "errors": list(parsed.get("errors") or []),
        "warnings": [str(w) for w in parsed.get("warnings") or []],
        "report": [str(x) for x in (parsed.get("report") or [])],
    }


def save_wizard_preset(preset_file: Path, path: Path, sheet: str | None, cfg_override: dict) -> dict:
    m = programs.load("placement")
    sheets = m.sheet_names(str(path))
    chosen = wizard_sheet(sheets, sheet)
    grid, merged = m.read_grid(str(path), chosen)
    max_row = len(grid)
    max_col = max((len(r) for r in grid), default=0)
    base_cfg = m.auto_detect(grid, merged)
    cfg = normalize_import_cfg(cfg_override, base_cfg, max_row, max_col)
    sig = m.signature(grid, cfg)
    data = _read_presets_file(preset_file)
    store = copy.deepcopy(cfg)
    store["columns"] = {str(c): v for c, v in cfg["columns"].items()}
    store["exclude_rows"] = []
    data[sig] = store
    _write_presets_file(preset_file, data)
    return {"signature": sig, "presets": list_wizard_presets(preset_file)}


def delete_wizard_preset(preset_file: Path, sig: str) -> dict:
    data = _read_presets_file(preset_file)
    if sig not in data:
        raise ValueError("저장된 프리셋을 찾을 수 없습니다.")
    del data[sig]
    _write_presets_file(preset_file, data)
    return {"presets": list_wizard_presets(preset_file)}


# ------------------------------------------------------------ 반편성 프로젝트 작업공간
def _rel_codes(rel: dict) -> tuple[str, str]:
    """관계 한 건의 화면용 부호. 강도가 없는 예전 파일은 원본처럼 필수로 본다."""
    kind, level = rel.get("kind"), rel.get("level")
    return REL_KIND_CODES.get(kind, kind), REL_LEVEL_CODES.get(level, "soft" if level == "soft" else "hard")


def _seat_overflow(m, p) -> dict:
    """정원을 넘긴 이동수업 강좌: {(학기, 차수, 교실): (인원, 정원)}"""
    out = {}
    for sem in ("1", "2"):
        if not m.has_assignment(p, sem):
            continue
        caps = m.block_caps(p, sem)
        for seat, count in m.room_loads(p, sem).items():
            if seat in caps and count > caps[seat]:
                out[(sem, *seat)] = (count, caps[seat])
    return out


def _check_new_overflow(m, p, before: dict, allow_over: bool) -> None:
    """이번 변경으로 정원 초과가 생기거나 늘면 확인을 받는다."""
    worse = [f"{sem}학기 {label}차 {room}교실 {n}/{cap}명"
             for (sem, label, room), (n, cap) in sorted(_seat_overflow(m, p).items())
             if n > before.get((sem, label, room), (cap, cap))[0]]
    if worse and not allow_over:
        raise ValueError("이동수업 정원 초과: " + ", ".join(worse[:6]) + (" …" if len(worse) > 6 else ""))


def _rel_satisfied(rel: dict, by_sid: dict) -> bool | None:
    sa = by_sid.get(rel.get("a"))
    sb = by_sid.get(rel.get("b"))
    if not sa or not sb:
        return None
    ca, cb = sa.get("new_class"), sb.get("new_class")
    if not ca or not cb:
        return None
    kind, _level = _rel_codes(rel)
    if kind == "separate":
        return ca != cb
    if kind == "same":
        return ca == cb
    return None


def _joint_settings(m, p) -> dict:
    """저장된 편성 설정에 없는 항목만 원본 기본값으로 채운다."""
    cfg = m.joint_config()
    cfg["max_cap"] = int(p.settings.get("max_cap") or cfg["max_cap"])
    cfg.update(copy.deepcopy(p.settings.get("joint") or {}))
    return cfg


def serialize_placement_project(p, ref: str) -> dict:
    """반편성 Project(.mban)를 작업공간 JSON으로 만든다. 학생을 알아볼 수 있게 이름과 학번을 넣는다(소유자 2026-12-29)."""
    m = programs.load("placement")
    by_sid = {st["sid"]: st for st in p.students}
    num_classes = int(p.settings.get("num_classes") or 8)

    # 2 담임 요청(relations)
    relations_out = []
    rel_count_by_sid = Counter()
    rel_violations = 0
    for idx, r in enumerate(p.relations or []):
        sat = _rel_satisfied(r, by_sid)
        if sat is False:
            rel_violations += 1
        if r.get("a"):
            rel_count_by_sid[r["a"]] += 1
        if r.get("b"):
            rel_count_by_sid[r["b"]] += 1
        kind, level = _rel_codes(r)
        relations_out.append({
            "idx": idx,
            "a": r.get("a", ""),
            "b": r.get("b", ""),
            "a_class": (by_sid.get(r.get("a")) or {}).get("new_class"),
            "b_class": (by_sid.get(r.get("b")) or {}).get("new_class"),
            "kind": kind,
            "level": level,
            "note": str(r.get("note") or ""),
            "source": str(r.get("source") or ""),
            "satisfied": sat,
        })

    # 3 선택 묶음(subjects + groups)
    subjects_out = {}
    for sem in ("1", "2"):
        dem = p.demand(sem)
        subs = []
        for sname, meta in (p.subjects.get(sem) or {}).items():
            subs.append({
                "name": sname,
                "credits": meta.get("credits"),
                "max_sim": meta.get("max_sim"),
                "sections": meta.get("sections"),
                "group": meta.get("group") or "",
                "demand": int(dem.get(sname, 0)),
            })
        subjects_out[sem] = subs

    groups_out = [{
        "gid": g.get("gid", ""),
        "name": g.get("name", ""),
        "include": [list(x) for x in (g.get("include") or [])],
        "exclude": [list(x) for x in (g.get("exclude") or [])],
        "mode": g.get("mode", "any"),
        "classes": list(g.get("classes") or []),
        "extra_rooms": int(g.get("extra_rooms") or 0),
    } for g in (p.groups or [])]

    # 4 이동수업 틀(settings.joint)
    jcfg = _joint_settings(m, p)
    ops_out = {}
    for sem in ("1", "2"):
        kind, min_fixed = m.jop(jcfg, p, sem)
        ops_out[sem] = {"kind": kind, "min_fixed": min_fixed}
    joint_out = {
        "placement_mode": p.settings.get("placement_mode", "joint"),
        "max_cap": int(jcfg.get("max_cap") or p.settings.get("max_cap") or 35),
        "preset": int(jcfg.get("preset") or 0),
        "ops": ops_out,
        "resources": copy.deepcopy(jcfg.get("resources") or []),
    }

    # 6 반 조정(classes 통계 + 학생 목록)
    class_stats = {c: {"cls": c, "count": 0, "male": 0, "female": 0, "scores": [], "violations": 0}
                   for c in range(1, num_classes + 1)}
    students_out = []
    assigned_count = 0
    for st in p.students:
        nc = st.get("new_class")
        if nc and nc in class_stats:
            assigned_count += 1
            cs = class_stats[nc]
            cs["count"] += 1
            sex = m.normalize_gender(st.get("gender") or st.get("sex"))
            if sex == "남":
                cs["male"] += 1
            elif sex == "여":
                cs["female"] += 1
            if st.get("score") is not None:
                try:
                    cs["scores"].append(float(st["score"]))
                except (TypeError, ValueError):
                    pass
        el = st.get("electives") or {}
        students_out.append({
            "sid": st["sid"],
            "name": st.get("name") or "",
            "old_id": str(st.get("old_id") or ""),
            "new_id": str(st.get("new_id") or ""),
            "sex": m.normalize_gender(st.get("gender") or st.get("sex")),
            "score": st.get("score"),
            "old_class": st.get("old_class"),
            "new_class": nc,
            "choices_1": list(el.get("1") or []),
            "choices_2": list(el.get("2") or []),
            "rel_count": int(rel_count_by_sid.get(st["sid"], 0)),
        })
    for r in relations_out:
        if r["satisfied"] is False:
            if r["a_class"] in class_stats:
                class_stats[r["a_class"]]["violations"] += 1
            if r["b_class"] in class_stats and r["b_class"] != r["a_class"]:
                class_stats[r["b_class"]]["violations"] += 1

    classes_out = [{
        "cls": c,
        "count": cs["count"],
        "male": cs["male"],
        "female": cs["female"],
        "avg_score": round(sum(cs["scores"]) / len(cs["scores"]), 2) if cs["scores"] else None,
        "violations": cs["violations"],
    } for c, cs in sorted(class_stats.items())]

    # 8 이동수업 조정(moves)
    moves_out = {}
    for sem in ("1", "2"):
        mv = (p.moves or {}).get(sem) or {}
        assign = mv.get("assign") or {}
        # 5.0 MovePage.fill_result와 같은 머리글, 차수 코드, 과목 색, 고정반 판정.
        styles = m.subject_style_map(p.subject_names(sem))
        codes = m.order_codes(p, sem)
        home = m.home_only_rooms(p, sem)
        full = m.home_only_rooms(p, sem, policy=False)
        blocks_list = []
        for blk in mv.get("blocks") or []:
            bid = str(blk.get("label") or "")          # 원본의 학생 배정은 {차수 이름: 교실}
            rooms_list = []
            for rm in blk.get("rooms") or []:
                rnum = int(rm.get("room", 0))
                sids = [sid for sid, mapping in assign.items() if isinstance(mapping, dict) and int(mapping.get(bid) or 0) == rnum]
                fixed = rm.get("fixed")
                valid = not fixed or m.fixed_room_check(p, sem, bid, rnum, fixed)[0]
                color, pattern = styles.get(rm["subject"], ("FFFFFF", None))
                rooms_list.append({
                    "color": color, "pattern": pattern, "fixed_class": fixed, "fixed_ok": valid,
                    "home_only": (bid, rnum) in home, "home_full": (bid, rnum) in full,
                    "room": rnum,
                    "subject": rm.get("subject", ""),
                    "fixed": bool(rm.get("fixed", False)),
                    "allowed_classes": list(rm.get("allowed") or []),
                    "allowed": m.format_int_list(rm.get("allowed") or []),
                    "student_count": len(sids),
                    "sids": sids,
                })
            blocks_list.append({
                "bid": bid, "code": codes.get(bid, ""), "outside": bool(blk.get("outside")),
                "kind": blk.get("kind") or "", "unit": blk.get("unit") or "",
                "name": f"{bid}차",
                "time": blk.get("time"),
                "credits": blk.get("credits"),
                "mgroup": blk.get("mgroup", ""),
                "rooms": rooms_list,
            })
        groups = [dict(mid=g["mid"], name=str(g.get("name") or "이동수업"), outside=bool(g.get("outside")),
                       extra=g.get("extra_rooms") or 0, limit=g.get("time_limit") or 30, cap=g.get("max_cap") or 35)
                  for g in mv.get("groups") or []]
        sizes = {c: len(p.class_members(c)) for c in p.class_numbers()}
        n = max(sizes, default=0)
        zones = m.floor_zones(p)
        headers = [m.class_header(p, r, n, sizes, zones, p.settings.get("floor_labels")) for r in range(1, n + 1)]
        demand, common = p.demand(sem), m.sem_common_keys(p, sem)
        owned, excluded = m.subject_owner(p, sem), m.outside_subject_keys(p, sem)
        choices = [dict(name=s, count=demand[s], owned=m.subject_key(s) in owned, excluded=m.subject_key(s) in excluded)
                   for s in p.subject_names(sem) if demand.get(s) and m.subject_key(s) not in common]
        moves_out[sem] = dict(blocks=blocks_list, groups=groups, headers=headers, choices=choices,
                              pinned=[sid for sid, pins in (mv.get("pins") or {}).items() if pins])

    return {
        "ref": ref,
        "uid": p.uid,
        "settings": {
            "school_name": p.settings.get("school_name", ""),
            "school_year": p.settings.get("school_year", ""),
            "target_grade": int(p.settings.get("target_grade") or 2),
            "num_classes": num_classes,
            "numbering": p.settings.get("numbering", "male_first"),
            "placement_mode": p.settings.get("placement_mode", "joint"),
            "max_cap": int(p.settings.get("max_cap") or 35),
            "min_cap": int(p.settings.get("min_cap") or 14),
            "divisor": int(p.settings.get("divisor") or 29),
            "score_low_better": bool(p.settings.get("score_low_better", False)),
            "default_credits": int(p.settings.get("default_credits") or 4),
            "code_split": bool(p.settings.get("code_split", False)),
            "id_locked": bool(m.ids_locked(p)),
            "split_pattern": str(p.settings.get("split_pattern") or "1"),
        },
        "relations": relations_out,
        "subjects": subjects_out,
        "groups": groups_out,
        "joint": joint_out,
        "classes": classes_out,
        "students": students_out,
        "moves": moves_out,
        "stats": {
            "student_count": len(p.students),
            "assigned_count": assigned_count,
            "relation_count": len(relations_out),
            "relation_violations": rel_violations,
            "history_count": len(p.history or []),
        },
    }


def target_grade(path):
    return int(json.loads(Path(path).read_text(encoding="utf-8"))["settings"].get("target_grade") or 2)


_heads = {}           # 저장본은 바뀌지 않는다: 번호 → (학년, 학생 수, 배정된 수)


def grade_files(rows, resolve, each=6):
    """저장본을 학년별로 나눈다. rows는 최근 것부터다."""
    out = {}
    for row in sorted(rows, key=lambda r: r["saved"], reverse=True):
        if row["id"] not in _heads:
            try:
                data = json.loads(Path(resolve(row["ref"])).read_text(encoding="utf-8"))
                students = data["students"]
                _heads[row["id"]] = (int(data["settings"].get("target_grade") or 2), len(students), sum(bool(s.get("new_class")) for s in students))
            except Exception:                       # 읽지 못하는 파일은 목록에서만 뺀다
                continue
        grade, count, assigned = _heads[row["id"]]
        files = out.setdefault(str(grade), [])
        if len(files) < each:
            files.append(dict(ref=row["ref"], id=row["id"], name=row["label"].get("name") or row["name"], saved=row["saved"], students=count, assigned=assigned))
    return out


def load_placement_workspace(path: Path, ref: str) -> dict:
    m = programs.load("placement")
    p = m.Project.load(str(path))
    return serialize_placement_project(p, ref)


def apply_placement_patch(src_path: Path, dst_path: Path, patch: dict, new_ref: str) -> dict:
    """반편성 작업안의 변경 사항을 복사본에 적용해 검증 후 저장한다."""
    m = programs.load("placement")
    p = m.Project.load(str(src_path))
    if not isinstance(patch, dict):
        raise ValueError("변경 내용이 올바르지 않습니다.")

    by_sid = {st["sid"]: st for st in p.students}
    allow_over = patch.get("allow_over") is True

    # 1. 기본 설정
    st_patch = patch.get("settings")
    if isinstance(st_patch, dict):
        for k, v in st_patch.items():
            if k not in m.DEFAULT_SETTINGS:
                raise ValueError(f"알 수 없는 반편성 설정입니다: {k}")
            if k in ("target_grade", "num_classes", "max_cap", "min_cap", "divisor", "default_credits"):
                n = int(v)
                if k == "target_grade" and n not in (1, 2, 3):
                    raise ValueError("진급 학년은 1~3으로 입력하세요.")
                if k == "num_classes" and not (1 <= n <= 30):
                    raise ValueError("학급 수는 1~30으로 입력하세요.")
                if k in ("max_cap", "min_cap", "divisor") and not (1 <= n <= 100):
                    raise ValueError(f"{k} 값을 확인하세요.")
                p.settings[k] = n
            elif k in ("score_low_better", "code_split"):
                p.settings[k] = bool(v)
            else:
                p.settings[k] = str(v or "").strip()

    # 2. 담임 요청(relations)
    if "relations" in patch:
        rels = patch["relations"]
        if not isinstance(rels, list):
            raise ValueError("담임 요청 목록 형식을 확인하세요.")
        cleaned = []
        known = {(r.get("a"), r.get("b")): r for r in p.relations or []}
        for item in rels:
            if not isinstance(item, dict):
                raise ValueError("담임 요청 항목을 확인하세요.")
            a = str(item.get("a") or "").strip()
            b = str(item.get("b") or "").strip()
            kind = str(item.get("kind") or "separate")
            level = str(item.get("level") or "hard")
            if a not in by_sid or b not in by_sid or a == b:
                raise ValueError("담임 요청의 두 학생을 확인하세요.")
            kind, level = REL_KINDS.get(kind, kind), REL_LEVELS.get(level, level)
            if kind not in REL_KIND_CODES or level not in REL_LEVEL_CODES:
                raise ValueError("담임 요청 유형(separate/same)과 강도(hard/soft)를 확인하세요.")
            cleaned.append({
                **known.get((a, b), {}), "a": a, "b": b, "kind": kind, "level": level,
                "note": str(item.get("note") or "").strip()[:120],
                "source": str(item.get("source") or "웹 직접 입력").strip()[:40],
            })
        p.relations = cleaned

    # 3. 선택 과목 설정(subjects)
    subs_patch = patch.get("subjects")
    if isinstance(subs_patch, dict):
        for sem, items in subs_patch.items():
            if sem not in ("1", "2") or not isinstance(items, list):
                raise ValueError("선택 과목 학기(1/2)와 목록을 확인하세요.")
            sem_map = p.subjects.setdefault(sem, {})
            for item in items:
                sname = str(item.get("name") or "").strip()
                if sname not in sem_map:
                    raise ValueError(f"{sem}학기에 없는 과목입니다: {sname}")
                meta = sem_map[sname]
                if "group" in item:
                    meta["group"] = str(item["group"] or "").strip()[:30]
                for nk in ("credits", "max_sim", "sections"):
                    if nk in item:
                        val = item[nk]
                        meta[nk] = None if val in (None, "") else int(val)
                        if meta[nk] is not None and meta[nk] < 0:
                            raise ValueError(f"{sname}의 {nk} 값은 0 이상이어야 합니다.")

    # 3-b. 선택 묶음(groups)
    if "groups" in patch:
        grps = patch["groups"]
        if not isinstance(grps, list):
            raise ValueError("선택 묶음 목록을 확인하세요.")
        new_groups = []
        known_groups = {g.get("gid"): g for g in p.groups or []}
        for g in grps:
            if not isinstance(g, dict) or not str(g.get("name") or "").strip():
                raise ValueError("묶음 이름을 입력하세요.")
            old = known_groups.get(g.get("gid")) or {}
            ng = m.new_group(
                str(g["name"]).strip()[:40],
                include=g.get("include") or [],
                mode="all" if g.get("mode") == "all" else "any",
                classes=[int(c) for c in (g.get("classes") or [])],
                exclude=g.get("exclude") or [],
                extra_rooms=int(g.get("extra_rooms") or 0),
                color=g.get("color", old.get("color")),
                also=g.get("also", old.get("also")),
            )
            if g.get("gid"):
                ng["gid"] = str(g["gid"])
            new_groups.append(ng)
        p.groups = new_groups

    # 4. 이동수업 틀(joint)
    j_patch = patch.get("joint")
    if isinstance(j_patch, dict):
        jcfg = _joint_settings(m, p)
        if "placement_mode" in j_patch:
            pm = str(j_patch["placement_mode"])
            if pm not in ("joint", "sequential"):
                raise ValueError("편성 방식은 joint 또는 sequential만 가능합니다.")
            p.settings["placement_mode"] = pm
        if "max_cap" in j_patch and j_patch["max_cap"] not in (None, ""):
            mc = int(j_patch["max_cap"])
            if not (5 <= mc <= 60):
                raise ValueError("최대 분반 인원은 5~60명 사이로 입력하세요.")
            jcfg["max_cap"] = mc
            p.settings["max_cap"] = mc
        if "ops" in j_patch and isinstance(j_patch["ops"], dict):
            ops = jcfg.setdefault("ops", {})
            for sem, op in j_patch["ops"].items():
                if sem not in ("1", "2") or not isinstance(op, dict):
                    raise ValueError("이동수업 운영 방식 학기(1/2)를 확인하세요.")
                kind = str(op.get("kind") or "전체 이동")
                if kind not in VALID_JOINT_OPS:
                    raise ValueError("운영 방식은 '전체 이동' 또는 '반 묶음 이동'만 가능합니다.")
                min_fixed = max(0, int(op.get("min_fixed") or 0))
                # 묶음·고정반 정책 등 화면에 없는 설정은 그대로 둔다.
                ops[f"{p.uid}:{sem}"] = {**(ops.get(f"{p.uid}:{sem}") or {}), "kind": kind, "min_fixed": min_fixed}
        if "resources" in j_patch and isinstance(j_patch["resources"], list):
            jcfg["resources"] = copy.deepcopy(j_patch["resources"])
        p.settings["joint"] = jcfg

    # 6. 반 조정(student_moves)
    overflow = _seat_overflow(m, p) if patch.get("student_moves") or patch.get("move_seat_changes") else {}
    smoves = patch.get("student_moves")
    if isinstance(smoves, list) and smoves:
        num_cls = int(p.settings.get("num_classes") or 8)
        for mv in smoves:
            if not isinstance(mv, dict):
                raise ValueError("학생 이동 항목을 확인하세요.")
            sid = str(mv.get("sid") or "")
            if sid not in by_sid:
                raise ValueError("학생을 찾을 수 없습니다. 화면을 새로 고친 뒤 다시 하세요.")
            target = int(mv.get("new_class") or 0)
            if not (1 <= target <= num_cls):
                raise ValueError(f"대상 반은 1~{num_cls}반 사이여야 합니다.")
            if by_sid[sid].get("new_class") != target:
                # 원본과 같이 반·학번·이동수업 좌석을 함께 바꾼다. 정원은 전부 옮긴 뒤 한 번에 본다.
                m.apply_move(p, sid, target, allow_over=True, note="웹 반 조정")

    # 8. 이동수업 조정(move_seat_changes)
    seat_changes = patch.get("move_seat_changes")
    if isinstance(seat_changes, list) and seat_changes:
        for ch in seat_changes:
            if not isinstance(ch, dict):
                raise ValueError("이동수업 좌석 이동 항목을 확인하세요.")
            sem = str(ch.get("sem") or "")
            sid = str(ch.get("sid") or "")
            bid = str(ch.get("bid") or "")
            to_room = int(ch.get("to_room") or 0)
            if sem not in ("1", "2") or sid not in by_sid:
                raise ValueError("학기(1/2)와 학생을 확인하세요.")
            mv = (p.moves or {}).get(sem) or {}
            to_bid = str(ch.get("to_bid") or bid)
            blocks = {str(b.get("label") or ""): b for b in mv.get("blocks") or []}
            if bid not in blocks or to_bid not in blocks:
                raise ValueError(f"{sem}학기에 해당 차수가 없습니다.")
            cur_room = (mv.get("assign") or {}).get(sid, {}).get(bid)
            cur_meta = m.room_entry(blocks[bid], cur_room) if cur_room else None
            dst_meta = m.room_entry(blocks[to_bid], to_room) if to_room else None
            if dst_meta is None:
                raise ValueError("이동할 교실 번호를 찾을 수 없습니다.")
            if cur_meta is None:
                raise ValueError("현재 차수에 배정된 교실이 없습니다.")
            if m.subject_key(cur_meta["subject"]) != m.subject_key(dst_meta["subject"]):
                raise ValueError("같은 과목 교실 사이에서만 좌석을 옮길 수 있습니다.")
            m.change_section(p, sem, sid, cur_meta["subject"], to_bid, to_room, pin=True)
    if smoves or seat_changes:
        _check_new_overflow(m, p, overflow, allow_over)

    p.save(str(dst_path))
    return load_placement_workspace(dst_path, new_ref)


# ------------------------------------------------------------ Phase 2-3: 7 담임 의견 회람 & 10 개인 시간표 (W-072)

# 원본은 학생마다 갈 수 있는 반을 볼 때 강좌 정원을 처음부터 다시 센다. 200명이면 1분이 넘게 걸린다.
# 배정을 바꾸지 않는 동안에는 답이 같으므로 이 작업의 정원만 한 번 세어 둔다. 다른 작업의 계산은 원본 그대로 지나간다.
_caps_lock = Lock()


@contextmanager
def steady_caps(m, p):
    with _caps_lock:
        original, kept = m.block_caps, {}

        def caps(project, sem):
            if project is not p:
                return original(project, sem)
            if sem not in kept:
                kept[sem] = original(project, sem)
            return kept[sem]
        m.block_caps = caps
        try:
            yield
        finally:
            m.block_caps = original


def export_homeroom_review_html(src_mban: Path, dst_mban: Path, out_html_path: Path, password: str,
                                html_ref: str, mban_ref: str) -> dict:
    """7 담임 의견: 암호화된 반 수정 회람 HTML을 생성하고 tool_id가 기록된 새 .mban을 저장한다."""
    if not password or len(str(password)) < 4:
        raise ValueError("회람 HTML 비밀번호는 4글자 이상 입력하세요.")
    m = programs.load("placement")
    p = m.Project.load(str(src_mban))
    with steady_caps(m, p):
        made = m.build_review_tool(p, str(out_html_path), str(password))
    p.save(str(dst_mban))
    return {
        "file": html_ref,
        "mban_ref": mban_ref,
        "filename": out_html_path.name,
        "grade": int(p.settings.get("target_grade") or 2),
        "student_count": made["students"],
        "movable_count": made["students"] - made["no_target"],
    }


def _read_and_plan_review(m, p, review_paths: list[Path], password: str, picks: dict | None = None) -> tuple[list[dict], list[str]]:
    """picks: 서로 다른 요청이 온 학생에게서 고른 요청 {sid: options 번호}"""
    if not review_paths:
        raise ValueError("회신 파일(.mbrev)을 한 개 이상 선택하세요.")
    if not password or len(str(password)) < 4:
        raise ValueError("회람 비밀번호(4글자 이상)를 입력하세요.")
    res = m.read_review_files(p, [str(x) for x in review_paths], str(password))
    if isinstance(res, dict):
        requests = list(res.get("requests") or [])
        problems = list(res.get("problems") or [])
        if problems and not requests:
            raise ValueError(f"회신 {len(problems)}건을 대조하지 못했습니다. 회람 기준 파일과 회신을 확인하세요. " + " / ".join(map(str, problems[:3])))
        raw_notes = problems
    elif isinstance(res, tuple):
        requests = list(res[0])
        raw_notes = list(res[1]) if len(res) > 1 and isinstance(res[1], list) else []
    else:
        requests = list(res or [])
        raw_notes = []
    for i, item in enumerate(requests):
        choice = (picks or {}).get(str(item.get("sid")))
        options = item.get("options") or []
        if choice is None:
            continue
        if isinstance(choice, bool) or not isinstance(choice, int) or not 0 <= choice < len(options):
            raise ValueError("받아들일 요청을 다시 고르세요.")
        requests[i] = dict(item, target=options[choice]["target"], reason=options[choice]["reason"], picked=True, pick_i=choice)
    planned = m.plan_class_review(p, requests)
    return planned, raw_notes


def preview_homeroom_review(mban_path: Path, review_paths: list[Path], password: str, picks: dict | None = None) -> dict:
    """7 담임 의견: 회신 파일(.mbrev)을 대조해 판정 표를 반환한다."""
    m = programs.load("placement")
    p = m.Project.load(str(mban_path))
    planned, raw_notes = _read_and_plan_review(m, p, review_paths, password, picks)
    who = labels(p)
    rows = []
    counts = Counter()
    for r in planned:
        st_label = str(r.get("status") or "")
        counts[st_label] += 1
        rows.append({
            "sid": str(r.get("sid") or ""),
            "base_class": r.get("base"),
            "cur_class": r.get("cur"),
            "target_class": r.get("target"),
            "status": st_label,
            "on": bool(r.get("on")),
            "message": named(who, r.get("msg", "")),
            "reason": str(r.get("reason") or ""),
            "options": [{"target": o["target"], "when": o["when"], "who": o.get("who", ""), "reason": o.get("reason", "")} for o in r.get("options") or []],
            "pick": r.get("pick_i"),
        })
    return {
        "rows": rows,
        "notes": named(who, raw_notes),
        "summary": {
            "total": len(rows),
            "ok": counts.get("가능", 0),
            "warn": counts.get("주의", 0),
            "separate": counts.get("분리", 0),
            "blocked": counts.get("불가", 0) + counts.get("정원 초과", 0) + counts.get("서로 다른 요청", 0),
            "changed": counts.get("반 바뀜", 0) + counts.get("이미 반영", 0),
        },
    }


def _record_review(p, items, failed, count):
    """원본 [담임 의견 반영]처럼 고르지 않은 요청과 마지막 반영을 작업 파일에 남긴다. """
    now = datetime.now()
    text = lambda o: f"{o['target']}반({o['who']} {o['when']}{' · ' + o['reason'] if o['reason'] else ''})"
    history = p.settings.setdefault("review_history", [])
    for r in items:
        if not r.get("options") or r["sid"] in failed:
            continue
        k = r.get("pick_i")
        history.append({"time": now.strftime("%Y-%m-%d %H:%M"), "sid": r["sid"], "name": r["name"],
                        "chosen": text(r["options"][k]) if k is not None else f"{r['target']}반",
                        "discarded": [text(o) for j, o in enumerate(r["options"]) if j != k]})
    p.settings["review_last_apply"] = {"time": now.strftime("%m/%d %H:%M"), "count": count}


def apply_homeroom_review(src_mban: Path, dst_mban: Path, review_paths: list[Path], password: str,
                          selected_sids: list[str] | None, allow_over: bool, new_ref: str, picks: dict | None = None) -> dict:
    """7 담임 의견: 선택한 회신 요청을 반편성 사본에 반영하고 저장한다."""
    m = programs.load("placement")
    p = m.Project.load(str(src_mban))
    planned, _ = _read_and_plan_review(m, p, review_paths, password, picks)
    if selected_sids is not None:
        sel = {str(x) for x in selected_sids}
        for r in planned:
            r["on"] = str(r.get("sid") or "") in sel and r.get("status") not in ("불가", "이미 반영", "서로 다른 요청")
    items = [r for r in planned if r.get("on")]
    who = labels(p)
    done_sids, failed_by_sid = m._apply_review_list(p, items, "담임 의견", allow_over=bool(allow_over))
    if done_sids:
        for sem in p.semesters:
            if sem in p.moves:
                p.moves[sem]["dirty_outputs"] = True
    _record_review(p, items, set(failed_by_sid), len(done_sids))
    p.save(str(dst_mban))
    return {
        "ref": new_ref,
        "done_count": len(done_sids),
        "done_sids": list(done_sids),
        "failed": [{"sid": sid, "reason": named(who, why)} for sid, why in failed_by_sid.items()],
        "project": serialize_placement_project(p, new_ref),
    }


# 원본 모듈은 서버 스레드가 공유한다. 요청별 차수 연결 함수 교체와 복원을 직렬화한다.
_match_lock = Lock()


@contextmanager
def _personal_match(m, match):
    with _match_lock:
        original = m.match_timetable
        try:
            m.match_timetable = match
            yield
        finally:
            m.match_timetable = original


def _build_personal_view(m, p, timetable_path: Path, semester: int, links_file: Path | None):
    sem = str(semester)
    parsed = m.parse_timetable_result(str(timetable_path))
    wave_map = links.load_wave_map(str(links_file) if links_file else None)
    notes, unresolved = [], []
    records = links.connection_records(m, str(timetable_path))
    match = links.match_by_id(m, str(timetable_path), notes, unresolved, wave_map, records)
    links.mark_fixed(m, p, sem, wave_map)
    view = links.fixed_subject_view(m, p, sem, parsed, wave_map, records, unresolved)
    with _personal_match(m, match):
        schedules, issues = m.build_personal_schedules(p, sem, view)[:2]
    return view, schedules, issues, notes, unresolved


def preview_personal_timetables(mban_path: Path, timetable_path: Path, semester: int,
                                links_file: Path | None = None, class_filter: int | None = None) -> dict:
    """10 개인 시간표: 재연결 결과를 학급·학생별 격자로 조회한다."""
    if str(semester) not in ("1", "2"):
        raise ValueError("학기는 1 또는 2로 지정하세요.")
    m = programs.load("placement")
    p = m.Project.load(str(mban_path))
    view, schedules, issues, notes, unresolved = _build_personal_view(m, p, timetable_path, int(semester), links_file)

    slots = [f"{day}{period}" for _h, day, period in (view.get("slots") or [])]
    classes_present = sorted({int(st["new_class"]) for st in p.students if st.get("new_class")})

    students_out = []
    for st in p.students:
        sid = st["sid"]
        nc = st.get("new_class")
        if not nc or sid not in schedules:
            continue
        if class_filter is not None and int(nc) != int(class_filter):
            continue
        week = schedules[sid]
        cells = {}
        for _h, day, period in (view.get("slots") or []):
            info = week.get((day, period)) or {}
            cells[f"{day}{period}"] = {
                "subject": str(info.get("subject") or ""),
                "teacher": str(info.get("teacher") or ""),
                "room": info.get("room"),
                "moving": bool(info.get("moving")),
                "code": str(info.get("code") or ""),
            }
        students_out.append({
            "sid": sid,
            "new_class": int(nc),
            "cells": cells,
        })

    who = labels(p)
    issues_out = [{
        "level": str(it[0]),
        "sid": (it[1].get("sid", "") if isinstance(it[1], dict) else ""),
        "slot": str(it[2] or ""),
        "message": named(who, it[3]),
    } for it in issues]
    blocking = sum(1 for x in issues_out if x["level"] in ("오류", "경고"))

    return {
        "grade": int(p.settings.get("target_grade") or 2),
        "semester": int(semester),
        "slots": slots,
        "classes": classes_present,
        "total_students": len(schedules),
        "students": students_out,
        "issues": issues_out,
        "blocking": blocking,
        "unresolved": unresolved,
        "notes": notes,
        "confirmed": (not unresolved) and (blocking == 0),
    }


def numbered_timetables(mban_path: Path, timetable_path: Path, semester: int, links_file: Path | None = None) -> dict:
    """담임 화면에 줄 학생별 시간표: 이름과 학번 대신 반 번호만 붙인다. 확정할 수 없으면 만들지 않는다."""
    out = preview_personal_timetables(mban_path, timetable_path, semester, links_file)
    if not out["confirmed"]:
        raise ValueError(f"{out['grade']}학년은 미해결 차수({len(out['unresolved'])}건) 또는 차단 문제({out['blocking']}건)가 있어 내보낼 수 없습니다. 반편성의 개인 시간표에서 먼저 확인하세요.")
    numbers = {st["sid"]: st.get("new_no") for st in programs.load("placement").Project.load(str(mban_path)).students}
    rows = [{"class": s["new_class"], "no": numbers.get(s["sid"]), "cells": {k: [v["subject"], v["teacher"], str(v["room"] or "")] for k, v in s["cells"].items() if v["subject"]}} for s in out["students"]]
    if any(not r["no"] for r in rows):
        raise ValueError(f"{out['grade']}학년에 번호가 없는 학생이 있습니다. 반편성에서 번호를 먼저 매기세요.")
    return {"grade": out["grade"], "slots": out["slots"], "students": sorted(rows, key=lambda r: (r["class"], r["no"]))}


def export_personal_timetables_file(mban_path: Path, timetable_path: Path, semester: int,
                                    out_xlsx_path: Path, new_ref: str, links_file: Path | None = None) -> dict:
    """10 개인 시간표: 재연결 결과를 로컬 출력용 개인 시간표 엑셀로 내보낸다."""
    if str(semester) not in ("1", "2"):
        raise ValueError("학기는 1 또는 2로 지정하세요.")
    m = programs.load("placement")
    p = m.Project.load(str(mban_path))
    view, schedules, issues, _notes, unresolved = _build_personal_view(m, p, timetable_path, int(semester), links_file)
    blocking = sum(1 for it in issues if str(it[0]) in ("오류", "경고"))
    if unresolved or blocking > 0:
        raise ValueError(f"미해결 차수({len(unresolved)}건) 또는 차단 문제({blocking}건)가 있어 확정 출력할 수 없습니다.")
    wave_map = links.load_wave_map(str(links_file) if links_file else None)
    records = links.connection_records(m, str(timetable_path))
    match = links.match_by_id(m, str(timetable_path), [], [], wave_map, records)
    with _personal_match(m, match):
        m.export_personal_timetables(p, str(semester), view, str(out_xlsx_path))
    return {
        "file": new_ref,
        "filename": out_xlsx_path.name,
        "grade": int(p.settings.get("target_grade") or 2),
        "semester": int(semester),
        "student_count": len(schedules),
    }
