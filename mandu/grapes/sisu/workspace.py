"""Phase 2 통합 작업공간 보조 모듈(W-069).

- 편제표 시트·셀·열 미리보기 및 사전 해석(저장 없이 검증)
- 정원·시수(.sisu) 작업안 구조화 조회·편집·기존 학교정보 불러오기·교양/진로 자동 배정
- 학생 선택명단 엑셀 사전 점검(진급 학년 자동 제안, 선택 0건 행 주소 안내 — 개인정보 미노출)
- 파일 형식 자동 판별(확장자를 몰라도 알맞은 업무로 안내)

원본 파일(legacy/)과 기존 업로드 파일은 절대 수정하지 않는다.
"""
from __future__ import annotations

import copy
import re
from collections import Counter
from pathlib import Path

from mandu.stem import catalog, programs, redact


def _col_letter(idx: int) -> str:
    s = ""
    n = int(idx)
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


# ------------------------------------------------------------ 정원·시수 편제표 미리보기
def _check_sheet(wb, sheet, layout=None):
    if sheet not in wb.sheetnames:
        raise ValueError("선택한 시트가 없습니다.")
    if set(wb.sheetnames).intersection((*redact.PENALTY_SHEETS, "교사시간표", "반시간표", "전체 교사", "전체 반")):
        raise ValueError("시간표 결과는 편제표로 열 수 없습니다.")
    ws = wb[sheet]
    for row in ws.iter_rows(max_row=min(ws.max_row, 60), max_col=min(ws.max_column, 60), values_only=True):
        headers = {re.sub(r"\s", "", str(x)) for x in row if x}
        if headers.intersection({"학번", "구학번", "신학번", "이름", "성명", "학생명", "학생이름", "학생성명"}):
            raise ValueError("명단이 포함된 시트입니다. 학생 명단은 반편성에서 열어 주세요.")
    for key, n in (layout or {}).items():
        if n > (ws.max_row if key in ("header", "start") else ws.max_column):
            raise ValueError("지정한 행이나 열이 시트 범위를 벗어났습니다.")


def check_curriculum(path, sheet, layout):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        _check_sheet(wb, sheet, layout)
    finally:
        wb.close()


def preview_sisu_sheets(path: Path, sheet: str | None = None, max_rows: int = 60, max_cols: int = 18) -> dict:
    """편제표 엑셀의 시트 목록, 선택 시트 미리보기(병합 정보 포함), 자동 인식 layout을 반환한다."""
    import openpyxl
    m = programs.load("sisu")
    wb = openpyxl.load_workbook(path, data_only=True)
    try:
        names = list(wb.sheetnames)
        recommended = m.guess_all_grade_sheet(names)
        chosen = sheet if sheet is not None else recommended
        _check_sheet(wb, chosen)
        sheets_info = []
        for sn in names:
            ws_i = wb[sn]
            sheets_info.append({
                "name": sn,
                "rows": ws_i.max_row,
                "cols": ws_i.max_column,
                "hidden": ws_i.sheet_state != "visible",
                "recommended": sn == recommended,
            })
        ws = wb[chosen]
        merges = []
        for rng in ws.merged_cells.ranges:
            if rng.min_row <= max_rows and rng.min_col <= max_cols:
                merges.append({
                    "r1": rng.min_row, "c1": rng.min_col,
                    "r2": min(rng.max_row, max_rows), "c2": min(rng.max_col, max_cols),
                    "ref": str(rng),
                })
        has_block_sheet = "선택군이수" in names
    finally:
        wb.close()

    lay, grid, err = m.detect_layout(str(path), chosen, max_rows=max_rows, max_cols=max_cols)
    roles = [{"key": k, "label": lab, "required": bool(req)} for k, lab, req in m.LAYOUT_ROLES]
    col_count = max((len(r) for r in grid), default=0)
    cols = [{"index": i, "letter": _col_letter(i)} for i in range(1, col_count + 1)]
    clean_lay = {k: int(v) for k, v in (lay or {}).items() if v is not None}
    problems = m.layout_problems(clean_lay) if clean_lay else ([err] if err else ["자동으로 열을 찾지 못했습니다. 미리보기 셀을 눌러 직접 지정하세요."])
    return {
        "sheets": sheets_info,
        "selected_sheet": chosen,
        "has_block_sheet": has_block_sheet,
        "roles": roles,
        "cols": cols,
        "grid": grid,
        "merges": merges,
        "layout": clean_lay,
        "detect_error": err or "",
        "problems": problems,
    }


def normalize_layout(m, raw_layout: dict | None) -> dict:
    if raw_layout is None:
        return {}
    if not isinstance(raw_layout, dict):
        raise ValueError("열 지정을 확인하세요.")
    allowed = {"header", "start"} | {k for k, _, _ in m.LAYOUT_ROLES}
    out = {}
    for k, v in raw_layout.items():
        if k not in allowed or v in (None, ""):
            continue
        n = m.metadata_number(v, "행·열 번호", whole=True)
        if not 1 <= n <= (1048576 if k in ("header", "start") else 16384):
            raise ValueError("행·열 번호가 엑셀 범위를 벗어났습니다.")
        out[k] = n
    if not out.get("header") or not out.get("start") or out["header"] >= out["start"]:
        raise ValueError("머리글과 자료 시작 행을 순서대로 지정하세요.")
    problems = m.layout_problems(out)
    if problems:
        raise ValueError(" / ".join(problems))
    return out


def update_classes(m, p, counts):
    if not isinstance(counts, dict):
        raise ValueError("학년별 학급 수를 확인하세요.")
    for grade, value in counts.items():
        n = m.metadata_number(value, "학급 수", whole=True)
        if grade not in ("1", "2", "3") or n > 60:
            raise ValueError("1~3학년 학급 수는 0~60 정수로 입력하세요.")
        p.settings["classes_now"][grade] = n


def apply_blocks(m, p, changes):
    if not isinstance(changes, list) or not all(isinstance(item, dict) for item in changes):
        raise ValueError("선택군 학점 목록을 확인하세요.")
    known = {(r.get("block"), r["grade"], r["sem"]) for r in p.rows
             if str(r.get("block")).startswith("선택군")}
    blocks = {(b["block"], b["grade"], b["sem"]): b for b in p.blocks}
    confirmed = set()
    for item in changes:
        key = (item.get("block"), m.metadata_number(item.get("grade"), "학년", True),
               m.metadata_number(item.get("sem"), "학기", True))
        credits = m.metadata_number(item.get("credits"), "이수학점")
        if key not in known or key in confirmed or credits <= 0:
            raise ValueError("편제표의 선택군·학년·학기를 확인하고 양수 학점을 한 번만 입력하세요.")
        blocks[key] = dict(block=key[0], grade=key[1], sem=key[2], credits=credits)
        confirmed.add(key)
    p.blocks = list(blocks.values())
    p.curriculum_review = [msg for msg in p.curriculum_review
                           if not any(str(key) in msg for key in confirmed)]


_BRACKET_RE = re.compile(r"\([^()]*\)|\[[^\[\]]*\]")


def strip_subject_brackets(name: str) -> str:
    """과목명의 괄호 표기('(경남온)', '(공동)' 등)를 떼어 내고 공백을 정리한다."""
    raw = re.sub(r"\s+", " ", str(name or "")).strip()
    cleaned = re.sub(r"\s+", " ", _BRACKET_RE.sub(" ", raw)).strip()
    return cleaned or raw


def bracket_row_key(r: dict) -> str:
    return f"{int(r.get('grade') or 0)}:{int(r.get('sem') or 0)}:{int(r.get('src_row') or 0)}:{str(r.get('name') or '')}"


def extract_bracket_items(rows: list[dict]) -> list[dict]:
    """편제표 과목 중 괄호 표기가 있는 행을 찾아 사용자 선택용 목록을 만든다(창체 자동 행 제외)."""
    items = []
    for r in rows or []:
        if r.get("career"):
            continue
        name = str(r.get("name") or "").strip()
        if not _BRACKET_RE.search(name):
            continue
        stripped = strip_subject_brackets(name)
        items.append({
            "key": bracket_row_key(r),
            "grade": int(r.get("grade") or 0),
            "sem": int(r.get("sem") or 0),
            "src_row": r.get("src_row"),
            "block": r.get("block", ""),
            "name": name,
            "stripped_name": stripped,
            "default_include": bool(r.get("include", True)),
            "default_action": "exclude",
            "note": str(r.get("note") or ""),
        })
    return items


def align_bracket_inputs(old, new, actions):
    """재읽기에서 이전에 괄호를 뺀 행만 원문과 연결한다. 같은 묶음에 중복 후보가 있으면 추측하지 않는다."""
    def index(project):
        groups = {}
        for r in project.rows:
            if r.get("career"):
                continue
            key = (r["grade"], r["sem"], r.get("block", ""), strip_subject_brackets(r["name"]))
            groups.setdefault(key, []).append(r)
        return groups

    previous = index(old)
    for key, rows in index(new).items():
        matches = previous.get(key, [])
        if len(rows) != 1 or len(matches) != 1:
            continue
        r, before = rows[0], matches[0]
        if (before["name"] == key[-1] and before.get("src_row") and
                (bracket_row_key(r) in actions or r["name"] in actions)):
            before["name"] = r["name"]


def apply_bracket_actions(m, p, actions: dict | None) -> int:
    """사용자가 선택한 괄호 과목 처리 방식을 Project.rows에 적용한다.

    action 값:
      - 'exclude': 편제표에는 괄호 포함 원문 유지, 시수·시간표 편성 제외(include=False)
      - 'strip':   괄호 제거한 과목명으로 본교 시수·편성에 포함(include=True, 담당 재추정)
      - 'keep':    괄호 포함 과목명 그대로 본교 시수·편성에 포함(include=True)
    """
    if actions is None:
        return 0
    if not isinstance(actions, dict):
        raise ValueError("괄호 과목 처리 지정 형식을 확인하세요.")
    valid = {"exclude", "strip", "keep"}
    eligible = extract_bracket_items(p.rows)
    keys = {item[field] for item in eligible for field in ("key", "name")}
    for k, act in actions.items():
        if k not in keys:
            raise ValueError("괄호 과목이 미리보기와 다릅니다. 다시 확인하세요.")
        if not isinstance(act, str) or act not in valid:
            raise ValueError("괄호 과목 처리 방식은 exclude, strip, keep 중 하나여야 합니다.")
    applied = 0
    for r in p.rows:
        if r.get("career"):
            continue
        key = bracket_row_key(r)
        act = actions.get(key)
        if act is None:
            act = actions.get(str(r.get("name") or ""))
        if act is None:
            continue
        applied += 1
        if act == "exclude":
            r["include"] = False
            note = str(r.get("note") or "")
            if "비편성" not in note and "제외" not in note:
                r["note"] = "; ".join(t for t in [note, "편제표 표시용(실제 편성 제외)"] if t)
        elif act == "strip":
            new_name = strip_subject_brackets(r.get("name", ""))
            if new_name == r["name"] or catalog.is_closed(r["name"]):
                raise ValueError("과목명이 비거나 폐강 표시가 사라지는 괄호 제거는 할 수 없습니다.")
            r["name"] = new_name
            r["include"] = True
            dept, _why = m.guess_bucket(r.get("area", ""), new_name)
            if dept:
                r["dept"] = dept
                p.ensure_bucket(dept)
        elif act == "keep":
            r["include"] = True
    return applied


def preview_sisu_parse(path: Path, sheet: str, layout: dict | None = None, classes_now: dict | None = None) -> dict:
    """사용자 지정 시트·열·학급 수로 편제표를 메모리에서만 시험 해석한다(저장 없음)."""
    m = programs.load("sisu")
    p = m.Project()
    try:
        lay = normalize_layout(m, layout)
        if classes_now is not None:
            update_classes(m, p, classes_now)
        check_curriculum(path, sheet, lay)
        report = m.load_curriculum(p, str(path), sheet, layout=lay or None)
        m.sync_career_rows(p)
        if not p.rows:
            raise ValueError("읽은 과목이 없습니다. 시트와 자료 시작 행을 확인하세요.")
    except Exception as exc:
        return {"ok": False, "problems": [redact.workspace_error(exc)], "row_count": 0, "career_count": 0,
                "review": [], "sample_rows": [], "bracket_items": []}
    career_count = sum(1 for r in p.rows if r.get("career"))
    sample = [{
        "src_row": r.get("src_row"), "grade": r.get("grade"), "sem": r.get("sem"),
        "block": r.get("block"), "area": r.get("area"), "dept": r.get("dept"),
        "name": r.get("name"), "credits": r.get("credits"), "mode": r.get("mode"), "career": bool(r.get("career")),
    } for r in p.rows[:18]]
    return {
        "ok": True,
        "problems": [],
        "row_count": len(p.rows),
        "career_count": career_count,
        "review": list(p.curriculum_review),
        "report": [str(x) for x in report],
        "sample_rows": sample,
        "bracket_items": extract_bracket_items(p.rows),
    }


# ------------------------------------------------------------ 정원·시수 작업안 조회·편집
def public_warnings(m, p):
    # 겸임·강사 호환성 경고에는 원본이 이름을 붙인다.
    prefixes = sorted((x["name"] + ":" for x in p.external_staff), key=len, reverse=True)
    result = []
    for message in map(str, m.warnings(p)):
        for prefix in prefixes:
            if message.startswith(prefix):
                message = "겸임·강사:" + message[len(prefix):]
                break
        result.append(message)
    return result


def _classify_warnings(m, p) -> list[dict]:
    """원본 warnings() 문구에 수정 위치(stage/target)를 붙여 경고→수정 점프를 가능하게 한다."""
    raw = public_warnings(m, p)
    out = []
    for text in raw:
        if "선택군 이수학점" in text:
            out.append({"code": "block_credits", "stage": "curriculum", "target": "", "text": text})
        elif "② 화면" in text:
            out.append({"code": "general", "stage": "curriculum", "target": "", "text": text})
        elif not text.startswith("⑥") and ("교사 수가 0" in text or "그 학기 교사가 0명" in text):
            match = re.search(r"'([^']+)'", text)
            bucket = match.group(1) if match else ""
            code = "staff_unentered" if bucket not in p.teachers else "staff_zero_explicit"
            out.append({"code": code, "stage": "school", "target": bucket, "text": text})
        elif "선택 인원과 분반 수" in text or "이동수업" in text:
            out.append({"code": "moves_empty", "stage": "moves", "target": "", "text": text})
        elif any(term in text for term in ("분배", "교양", "진로", "비율로 줄여 계산")):
            out.append({"code": "alloc_needed", "stage": "alloc", "target": "", "text": text})
        else:
            out.append({"code": "general", "stage": "report", "target": "", "text": text})
    return out


def serialize_sisu_project(p, ref: str) -> dict:
    """정원·시수 Project를 웹 작업공간용 구조 JSON으로 변환한다(개인정보·절대경로 없음)."""
    m = programs.load("sisu")
    staff_initialized = bool(p.teachers) or bool(getattr(p, "external_staff", None))
    buckets = []
    for b in p.buckets:
        name = b["name"]
        reg = float(p.regular(name))
        tmp = float(p.temp(name))
        t1, t2 = p.temp_s(name)
        total = float(p.teachers.get(name, 0.0))
        if b.get("excl_avg") or name in ("진로전담", "수석교사"):
            status = "excluded_avg"
        elif name not in p.teachers:
            status = "unentered"
        elif total == 0:
            status = "zero_explicit"
        else:
            status = "entered"
        buckets.append({
            "dept": b.get("dept", ""),
            "name": name,
            "regular": reg,
            "temp": tmp,
            "s1": float(t1),
            "s2": float(t2),
            "total": total,
            "kind": b.get("kind", ""),
            "used": sum(1 for r in p.rows if r.get("dept") == name) + sum(1 for k in (p.alloc or {}) if m.alloc_of(p, k)[1].get(name)),
            "s1_avail": reg + tmp + float(t1),
            "s2_avail": reg + tmp + float(t2),
            "status": status,
        })
    lines, total, _special = m.summary(p)
    summary_lines = [{
        "level": x["level"], "dept": x["dept"], "name": x["name"],
        "teachers": x.get("teachers"), "hours": x["hours"]["actual"],
        "per": (x.get("per") or {}).get("actual"),
    } for x in lines]
    # 미확인 선택군 추출
    confirmed_blocks = {(b["block"], int(b["grade"]), int(b["sem"])): float(b["credits"]) for b in (p.blocks or [])}
    choice_groups = {}
    for r in p.rows:
        blk = r.get("block") or ""
        if not blk.startswith("선택군"):
            continue
        key = (blk, int(r["grade"]), int(r["sem"]))
        entry = choice_groups.setdefault(key, {"block": blk, "grade": int(r["grade"]), "sem": int(r["sem"]),
                                               "subjects": [], "credits_set": set(),
                                               "confirmed_credits": confirmed_blocks.get(key)})
        entry["subjects"].append(r.get("name", ""))
        entry["credits_set"].add(r.get("credits"))
    choice_list = [{
        "block": v["block"], "grade": v["grade"], "sem": v["sem"],
        "subject_count": len(v["subjects"]),
        "sample_subjects": v["subjects"][:4],
        "candidate_credits": sorted(x for x in v["credits_set"] if x is not None),
        "confirmed_credits": v["confirmed_credits"],
        "needs_confirm": v["confirmed_credits"] is None,
    } for _k, v in sorted(choice_groups.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][0]))]

    rows_out = [{
        "id": r.get("id"), "grade": r.get("grade"), "sem": r.get("sem"),
        "block": r.get("block", ""), "area": r.get("area", ""), "dept": r.get("dept", ""),
        "name": r.get("name", ""), "credits": r.get("credits", 0), "mode": r.get("mode", ""),
        "students": r.get("students"), "actual": r.get("actual"),
        "include": bool(r.get("include", True)), "career": bool(r.get("career", False)),
        "src_row": r.get("src_row"), "note": r.get("note", ""),
        "hours": round(float(m.row_calc(p, r)["h_actual"] or 0), 2), "liberal": bool(m.is_liberal_row(r)),
    } for r in p.rows]

    alloc_rows = [r for r in rows_out if r["dept"] == "분배 필요" and r["include"]]
    alloc_out = {}
    for rid, items in (p.alloc or {}).items():
        alloc_out[str(rid)] = copy.deepcopy(items)

    warnings_list = _classify_warnings(m, p)
    stage_warns = Counter(w["stage"] for w in warnings_list)

    # ⑥ 정원 조정 시나리오(조정 전·후 비교)
    sc = p.scenarios[0] if getattr(p, "scenarios", None) else {"name": "조정안", "delta": {}}
    sp = m.scenario_project(p, sc)
    adj_lines, adj_total, _adj_sp = m.summary(sp)
    cur_by_name = {x["name"]: x for x in lines if x.get("level") == "bucket"}
    adj_by_name = {x["name"]: x for x in adj_lines if x.get("level") == "bucket"}
    scenario_rows = []
    for b in p.buckets:
        if b.get("kind") not in ("normal", "special"):
            continue
        bn = b["name"]
        reg, tmp, s1, s2 = m.sc_counts(p, sc, bn)
        cur_line = cur_by_name.get(bn) or {}
        adj_line = adj_by_name.get(bn) or {}
        scenario_rows.append({
            "dept": b.get("dept", ""),
            "name": bn,
            "cur_regular": float(p.regular(bn)),
            "cur_temp": float(p.temp(bn)),
            "cur_s1": float(p.temp_s(bn)[0]),
            "cur_s2": float(p.temp_s(bn)[1]),
            "cur_total": float(p.teachers.get(bn, 0.0)),
            "delta_reg": float(m.sc_delta(sc, bn, "reg")),
            "delta_tmp": float(m.sc_delta(sc, bn, "tmp")),
            "delta_s1": float(m.sc_delta(sc, bn, "s1")),
            "delta_s2": float(m.sc_delta(sc, bn, "s2")),
            "adj_regular": float(reg),
            "adj_temp": float(tmp),
            "adj_s1": float(s1),
            "adj_s2": float(s2),
            "adj_total": float(reg + tmp + 0.5 * (s1 + s2)),
            "cur_per": (cur_line.get("per") or {}).get("actual"),
            "adj_per": (adj_line.get("per") or {}).get("actual"),
            "hours": (adj_line.get("hours") or {}).get("actual", [0.0, 0.0]),
        })
    scenario_out = {
        "name": str(sc.get("name") or "조정안"),
        "active": int(getattr(p, "active", -1)),
        "has_delta": bool(m.sc_has_delta(sc)),
        "negative": list(m.sc_negative(p, sc)),
        "rows": scenario_rows,
        "cur_total_teachers": total["teachers"],
        "adj_total_teachers": adj_total["teachers"],
        "cur_total_hours": total["actual"],
        "adj_total_hours": adj_total["actual"],
    }
    return {
        "ref": ref,
        "settings": {
            "school_name": p.settings.get("school_name", ""),
            "year": p.settings.get("year"),
            "classes_now": dict(p.settings.get("classes_now") or {"1": 8, "2": 8, "3": 8}),
            "divisor": dict(p.settings.get("divisor") or {}),
            "criteria": dict(p.settings.get("criteria") or {}),
        },
        "staff_initialized": staff_initialized,
        "buckets": buckets,
        "rows": rows_out,
        "blocks": list(p.blocks or []),
        "choice_groups": choice_list,
        "review": list(p.curriculum_review or []),
        "alloc_rows": alloc_rows,
        "alloc": alloc_out,
        "external": copy.deepcopy(list(getattr(p, "external_staff", None) or [])),
        "summary": {
            "lines": summary_lines,
            "total_hours": total["actual"],
            "total_teachers": total["teachers"],
        },
        "scenario": scenario_out,
        "warnings": warnings_list,
        "stage_warns": dict(stage_warns),
        "source_sheet": (p.source or {}).get("sheet", ""),
    }


def load_sisu_workspace(path: Path, ref: str) -> dict:
    m = programs.load("sisu")
    p = m.Project.load(str(path))
    return serialize_sisu_project(p, ref)


def create_blank_sisu_project(dst_path: Path, new_ref: str, *, school_name: str = "",
                              year: int | None = None, classes_now: dict | None = None) -> dict:
    """엑셀 편제표 없이 수동 입력으로 시작할 빈 정원·시수(.sisu) 작업안을 만든다."""
    m = programs.load("sisu")
    p = m.Project()
    if school_name:
        p.settings["school_name"] = str(school_name).strip()[:40]
    if year not in (None, ""):
        p.settings["year"] = m.metadata_number(year, "학년도", True)
    if classes_now is not None:
        update_classes(m, p, classes_now)
    p.source = {"sheet": "직접 입력"}
    p.save(str(dst_path))
    return load_sisu_workspace(dst_path, new_ref)


def preview_school_info(current_sisu: Path | None, source_path: Path) -> dict:
    m = programs.load("sisu")
    p = m.Project.load(str(current_sisu)) if current_sisu else m.Project()
    if re.search(r"\.sisu\s+(복사본|copy)", source_path.name, re.I):
        old = m.Project.load(str(source_path))
        info = dict(teachers=old.teachers, temps=old.temps, temps_s=old.temps_s,
                    settings={k: old.settings[k] for k in m.SETTING_KEYS},
                    buckets=old.buckets, notes=[])
    else:
        info = m.read_school_info(p, str(source_path))
    info["source"] = Path(source_path).name
    return info


def change_buckets(m, p, items):
    """담당 추가·삭제·차례 옮기기(원본 ① 학교 정보). 쓰는 과목이나 배정이 있으면 지우지 않는다."""
    if not isinstance(items, list):
        raise ValueError("담당 변경 내용을 확인하세요.")
    for x in items:
        name, op = str(x.get("name") or "").strip(), x.get("op")
        at = next((i for i, b in enumerate(p.buckets) if b["name"] == name), None)
        if op == "add":
            kind = x.get("kind") or "normal"
            why = m.bucket_name_problem(p, name, kind)
            if why or kind not in ("normal", "common", "special"):
                raise ValueError(why or "담당 구분을 확인하세요.")
            dept = str(x.get("dept") or "").strip()[:20] or name
            same = [i for i, b in enumerate(p.buckets) if b["dept"] == dept]
            tail = next((i for i, b in enumerate(p.buckets) if b["kind"] in ("pending", "special")), len(p.buckets))
            p.buckets.insert(len(p.buckets) if kind == "special" else same[-1] + 1 if same else tail, {"name": name, "dept": dept, "kind": kind})
        elif at is None:
            raise ValueError("담당을 확인하세요.")
        elif op == "move":
            to = at + (1 if int(x.get("by") or 0) > 0 else -1)
            if 0 <= to < len(p.buckets):
                p.buckets[at], p.buckets[to] = p.buckets[to], p.buckets[at]
        elif op == "remove":
            if p.buckets[at]["kind"] == "pending":
                raise ValueError("분배 필요 칸은 지울 수 없습니다.")
            used = sum(1 for r in p.rows if r["dept"] == name)
            shared = sum(1 for k in p.alloc if m.alloc_of(p, k)[1].get(name))
            if used or shared:
                raise ValueError(f"'{name}'을(를) 담당으로 쓰는 과목 {used}개·배정 {shared}개가 있어 지울 수 없습니다.")
            p.remove_bucket(name)
        else:
            raise ValueError("담당 변경 내용을 확인하세요.")


def split_hours(m, p, items):
    targets = {b["name"] for b in p.buckets if b["kind"] in ("normal", "special")}
    if not isinstance(items, dict):
        raise ValueError("나눌 시수를 확인하세요.")
    for rid, given in items.items():
        row = p.row_by_id(int(rid))
        if not row or not row["include"] or m.is_liberal_row(row) or not isinstance(given, dict):
            raise ValueError("시수를 나눌 과목을 확인하세요.")
        parts = {k: float(m.metadata_number(v, "나눌 시수")) for k, v in given.items() if v not in (None, "", 0)}
        if any(k not in targets or k == row["dept"] for k in parts):
            raise ValueError("원래 담당이 아닌 교과·수석교사·진로전담교사에게만 나눌 수 있습니다.")
        total = float(m.row_calc(p, row)["h_actual"] or 0)
        if sum(parts.values()) > total + 1e-9:
            raise ValueError(f"나눈 시간 {sum(parts.values()):g}이 과목 전체 {total:g}시간보다 많습니다.")
        p.alloc.pop(str(rid), None)
        if parts:
            p.alloc[str(rid)] = {"unit": "시간", "parts": parts, "auto": False}


def new_year(src_path: Path, dst_path: Path, year, keep, new_ref: str) -> dict:
    """전년도 파일은 그대로 두고 학교 정보만 가져온 새 학년도 작업을 만든다."""
    m = programs.load("sisu")
    known = {k for k, _label, _on in m.NEW_YEAR_ITEMS}
    year = m.metadata_number(year, "학년도", True)
    if not 2000 <= year <= 2100 or not isinstance(keep, list) or set(keep) - known:
        raise ValueError("새 학년도와 가져올 항목을 확인하세요.")
    p = m.new_year_project(m.Project.load(str(src_path)), year, set(keep))
    p.source = {"sheet": "직접 입력"}
    p.save(str(dst_path))
    return load_sisu_workspace(dst_path, new_ref)


def import_move_form(src_path: Path, form: Path, dst_path: Path, new_ref: str) -> dict:
    """채워 넣은 이동수업 입력 양식을 읽어 선택 인원·분반 수를 넣는다."""
    m = programs.load("sisu")
    p = m.Project.load(str(src_path))
    done, notes = m.read_input_template(p, str(form))
    if not done:
        raise ValueError("양식에서 넣을 과목을 찾지 못했습니다. " + " / ".join(notes[:3]))
    p.save(str(dst_path))
    return {"ref": new_ref, "project": load_sisu_workspace(dst_path, new_ref), "done": done, "notes": notes[:50]}


def sisu_document(src_path: Path, kind: str, out: Path) -> Path:
    import zipfile
    m = programs.load("sisu")
    if kind == "move_form":
        p = m.Project.load(str(src_path))
        if not any(r["mode"] == "선택인원" for r in p.rows):
            raise ValueError("선택 인원을 넣을 과목이 없습니다. 편제표를 먼저 입력하세요.")
        path = out / f"선택과목_입력양식_{p.settings.get('year', '')}.xlsx"
        m.export_input_template(p, str(path))
        return path
    if kind != "ai_guide":
        raise ValueError("만들 문서를 고르세요.")
    guide, blank, path = out / "편제표_AI변환_지침.md", out / "편제표_AI변환_빈양식.xlsx", out / "편제표_AI변환.zip"
    m.export_curriculum_md(str(guide))
    m.export_curriculum_template(str(blank))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in (guide, blank):
            z.write(f, f.name)
            f.unlink()
    return path


def apply_sisu_patch(src_path: Path, dst_path: Path, patch: dict, new_ref: str) -> dict:
    """정원·시수 작업안의 변경 사항을 복사본에 적용해 검증 후 저장한다."""
    m = programs.load("sisu")
    p = m.Project.load(str(src_path))
    if not isinstance(patch, dict):
        raise ValueError("변경 내용이 올바르지 않습니다.")

    # 1. 학교 설정
    st = patch.get("settings")
    if isinstance(st, dict):
        if "school_name" in st:
            p.settings["school_name"] = str(st["school_name"] or "").strip()[:40]
        if "year" in st and st["year"] not in (None, ""):
            p.settings["year"] = m.metadata_number(st["year"], "학년도", True)
        if "classes_now" in st:
            update_classes(m, p, st["classes_now"])
        if isinstance(st.get("divisor"), dict):
            div = dict(p.settings.get("divisor") or {})
            for k, v in st["divisor"].items():
                if v not in (None, ""):
                    div[str(k)] = m.metadata_number(v, "분반 기준")
            p.settings["divisor"] = div

    if "buckets" in patch:
        change_buckets(m, p, patch["buckets"])

    # 2. 교사 수(정교사·기간제·1/2학기 기간제)
    staff_list = patch.get("staff")
    if isinstance(staff_list, list):
        for item in staff_list:
            if not isinstance(item, dict) or not item.get("name"):
                raise ValueError("담당 이름을 확인하세요.")
            name = str(item["name"]).strip()
            if p.bucket(name) is None:
                raise ValueError("현재 작업안에 없는 담당입니다. 담당 목록을 확인하세요.")
            p.set_staff(name, **{k: m.metadata_number(item[k], "교사 수")
                                 for k in ("regular", "temp", "s1", "s2") if k in item})

    valid_modes = {"학급수", "학급수/2(올림)", "학급수/2(내림)", "선택인원", "직접"}
    valid_buckets = {b["name"] for b in p.buckets}
    rows_changed = False

    # 3-A. 과목 행 삭제 (수동 편제표 편집)
    rows_del = patch.get("rows_delete")
    if isinstance(rows_del, list) and rows_del:
        del_ids = {str(x) for x in rows_del}
        existing_ids = {str(r.get("id")) for r in p.rows}
        missing = del_ids - existing_ids
        if missing:
            raise ValueError("삭제할 과목 행을 찾을 수 없습니다.")
        for r in p.rows:
            if str(r.get("id")) in del_ids and r.get("career"):
                raise ValueError("자동 생성된 창체 진로 행은 직접 삭제할 수 없습니다(포함 해제 또는 ① 기준 변경 사용).")
        p.rows = [r for r in p.rows if str(r.get("id")) not in del_ids]
        for rid in del_ids:
            p.alloc.pop(rid, None)
        rows_changed = True

    # 3-B. 과목 행 추가 (수동 편제표 입력)
    rows_add = patch.get("rows_add")
    if isinstance(rows_add, list) and rows_add:
        next_id = max([int(r.get("id") or 0) for r in p.rows] + [0]) + 1
        for item in rows_add:
            if not isinstance(item, dict):
                raise ValueError("추가할 과목 형식을 확인하세요.")
            grade = int(m.metadata_number(item.get("grade"), "학년", True))
            sem = int(m.metadata_number(item.get("sem"), "학기", True))
            if grade not in (1, 2, 3) or sem not in (1, 2):
                raise ValueError("학년(1~3)과 학기(1~2)를 확인하세요.")
            name = str(item.get("name") or "").strip()[:60]
            if not name:
                raise ValueError("과목명을 입력하세요.")
            credits = float(m.metadata_number(item.get("credits"), "학점"))
            if credits <= 0 or credits > 20:
                raise ValueError("학점은 0보다 크고 20 이하로 입력하세요.")
            area = str(item.get("area") or "").strip()[:40]
            block = str(item.get("block") or "").strip()[:30]
            mode = str(item.get("mode") or ("선택인원" if block.startswith("선택군") else "학급수")).strip()
            if mode not in valid_modes:
                raise ValueError("운영 방식(학급수·교차이수·선택인원·직접)을 확인하세요.")
            dept = str(item.get("dept") or "").strip()
            if not dept:
                dept, _note = m.guess_bucket(area, name)
            if dept not in valid_buckets:
                raise ValueError(f"알 수 없는 담당 교과입니다: {dept}")
            note = str(item.get("note") or "").strip()[:120]
            p.rows.append(m.new_row(
                id=next_id, grade=grade, sem=sem, block=block, area=area, name=name,
                credits=credits, mode=mode, dept=dept,
                include=bool(item.get("include", True)), note=note, career=False,
            ))
            next_id += 1
        rows_changed = True

    # 4. 과목 행 수정 (포함 여부, 선택 인원, 분반 수, 담당, 학점, 편제표 속성)
    rows_patch = patch.get("rows")
    if isinstance(rows_patch, list):
        by_id = {str(r.get("id")): r for r in p.rows}
        for item in rows_patch:
            if not isinstance(item, dict) or str(item.get("id")) not in by_id:
                raise ValueError("현재 편제표에 없는 과목 행입니다.")
            row = by_id[str(item["id"])]
            if "include" in item:
                if not isinstance(item["include"], bool):
                    raise ValueError("과목 포함 여부를 확인하세요.")
                row["include"] = item["include"]
            if "students" in item:
                v = item["students"]
                row["students"] = None if v in (None, "") else m.metadata_number(v, "인원·분반", whole=True)
            if "actual" in item:
                v = item["actual"]
                row["actual"] = None if v in (None, "") else m.metadata_number(v, "인원·분반", whole=True)
            if "credits" in item and item["credits"] not in (None, ""):
                cr = float(m.metadata_number(item["credits"], "학점"))
                if cr <= 0 or cr > 20:
                    raise ValueError("학점은 0보다 크고 20 이하로 입력하세요.")
                row["credits"] = cr
            if "dept" in item and item["dept"]:
                dept = str(item["dept"]).strip()
                if dept not in valid_buckets:
                    raise ValueError(f"알 수 없는 담당 교과입니다: {dept}")
                row["dept"] = dept
            if "name" in item and not row.get("career"):
                nm = str(item["name"] or "").strip()[:60]
                if not nm:
                    raise ValueError("과목명을 입력하세요.")
                row["name"] = nm
            if "area" in item and not row.get("career"):
                row["area"] = str(item["area"] or "").strip()[:40]
            if "block" in item and not row.get("career"):
                row["block"] = str(item["block"] or "").strip()[:30]
            if "mode" in item and not row.get("career"):
                md = str(item["mode"] or "").strip()
                if md not in valid_modes:
                    raise ValueError("운영 방식을 확인하세요.")
                row["mode"] = md
            if "grade" in item and not row.get("career"):
                g = int(m.metadata_number(item["grade"], "학년", True))
                if g not in (1, 2, 3):
                    raise ValueError("학년은 1~3으로 입력하세요.")
                row["grade"] = g
            if "sem" in item and not row.get("career"):
                s = int(m.metadata_number(item["sem"], "학기", True))
                if s not in (1, 2):
                    raise ValueError("학기는 1 또는 2로 입력하세요.")
                row["sem"] = s
            if "note" in item:
                row["note"] = str(item["note"] or "").strip()[:120]
        rows_changed = True

    if rows_changed:
        # 사라진 선택군의 블록 확정 항목 정리
        active_choice_keys = {(r.get("block"), int(r["grade"]), int(r["sem"])) for r in p.rows
                              if str(r.get("block") or "").startswith("선택군")}
        p.blocks = [b for b in (p.blocks or [])
                    if (b.get("block"), int(b["grade"]), int(b["sem"])) in active_choice_keys]
        m.sync_career_rows(p)
        m.reassign_auto(p)

    if "blocks" in patch:
        apply_blocks(m, p, patch["blocks"])

    # 5. 교양·진로 자동 배정 또는 수동 배정
    if patch.get("auto_alloc"):
        m.auto_assign(p)
    elif isinstance(patch.get("alloc"), dict):
        targets = {b["name"] for b in p.buckets if b["kind"] in ("normal", "common", "special")}
        for rid, items in patch["alloc"].items():
            row = p.row_by_id(int(rid))
            if not row or not row["include"] or not m.is_liberal_row(row) or not isinstance(items, dict):
                raise ValueError("배정할 교양·진로 과목을 확인하세요.")
            unit, _ = m.alloc_of(p, rid)
            parts = {}
            for name, value in items.items():
                n = m.metadata_number(value, "배정", whole=unit == "반")
                if name not in targets or (unit == "반" and n > 60):
                    raise ValueError("배정 대상과 반 수(0~60)를 확인하세요.")
                if n:
                    parts[name] = n
            p.alloc[str(rid)] = {"unit": unit, "parts": parts, "auto": False}

    # 5-B. 학기별 겸임·강사(정원에 넣지 않고 담당 시수만 뺀다). 검사는 원본 규칙을 쓴다.
    if "external" in patch:
        items = patch["external"]
        if not isinstance(items, list) or len(items) > 300 or any(not isinstance(x, dict) for x in items):
            raise ValueError("겸임·강사 목록을 확인하세요.")
        if any(len(str(x.get("name") or "")) > 40 for x in items):
            raise ValueError("겸임·강사 이름은 40자까지 쓸 수 있습니다.")
        p.external_staff = [{"sem": x.get("sem"), "name": str(x.get("name") or ""), "kind": x.get("kind"), "bucket": x.get("bucket"),
                             "hours": m.metadata_number(x.get("hours"), "주당 시수")} for x in items]
        m.validate_external_staff(p)

    # 5-C. 과목 시수 나누기(여러 담당이 시간 단위로 나눠 맡음)
    if "split" in patch:
        split_hours(m, p, patch["split"])

    # 6. 정원 조정 시나리오 (⑥ 정원 조정)
    sc_patch = patch.get("scenario")
    if isinstance(sc_patch, dict):
        if not getattr(p, "scenarios", None):
            p.scenarios = [{"name": "조정안", "delta": {}}]
        sc = p.scenarios[0]
        if sc_patch.get("reset"):
            sc["delta"] = {}
            sc["delta_t"] = {}
            sc["delta_s1"] = {}
            sc["delta_s2"] = {}
            p.active = -1
        else:
            if "name" in sc_patch and str(sc_patch["name"] or "").strip():
                sc["name"] = str(sc_patch["name"]).strip()[:30]
            valid_buckets = {b["name"] for b in p.buckets if b.get("kind") in ("normal", "special")}
            for part_key, sc_key in (("delta", "delta"), ("delta_t", "delta_t"), ("delta_s1", "delta_s1"), ("delta_s2", "delta_s2")):
                if part_key not in sc_patch:
                    continue
                raw_map = sc_patch[part_key]
                if not isinstance(raw_map, dict):
                    raise ValueError("정원 조정 증감 형식을 확인하세요.")
                cleaned = {}
                for bname, val in raw_map.items():
                    if bname not in valid_buckets:
                        raise ValueError(f"조정할 수 없는 담당입니다: {bname}")
                    if val in (None, "", 0, "0"):
                        continue
                    try:
                        num = float(val)
                    except (TypeError, ValueError):
                        raise ValueError("증감 교사 수는 숫자로 입력하세요.") from None
                    if not (-30 <= num <= 30):
                        raise ValueError("증감 교사 수는 -30 ~ +30 범위로 입력하세요.")
                    if abs(num) > 1e-9:
                        cleaned[bname] = num
                sc[sc_key] = cleaned
            if "active" in sc_patch:
                act = int(sc_patch["active"])
                if act not in (-1, 0):
                    raise ValueError("적용할 조정안 선택이 올바르지 않습니다.")
                p.active = act
        m.reassign_auto(p)

    p.save(str(dst_path))
    return load_sisu_workspace(dst_path, new_ref)
