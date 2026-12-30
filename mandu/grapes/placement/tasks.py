"""반편성·이동수업 계산 작업. 입력 파일은 고치지 않고 ctx.out 폴더에 새 파일로 만든다."""
import copy
import json
import math
from pathlib import Path

from mandu.stem import programs
from mandu.stem.tasks import TaskError, task

from . import placement_tools, placement_ws
from .placement_tools import complete_history
from mandu.stem.rules import links, names as naming


def _placement_files(ctx, m, projects):
    files = []
    for p in projects:
        out = ctx.out / f"{p.settings.get('target_grade')}학년.mban"
        p.save(str(out))
        files.append(str(out))
    return files


@task("placement.import")
def placement_import(ctx, students, settings=None, sheet=None, import_cfg=None, extra_subjects=None, subject_tags=None, checked_counts=None):
    """학생 선택과목 엑셀 → .mban (선택적으로 ImportWizard의 sheet·import_cfg 지정 가능)"""
    m = programs.load("placement")
    p = m.Project()
    for key, value in (settings or {}).items():
        if key not in m.DEFAULT_SETTINGS:
            raise TaskError(f"알 수 없는 반편성 설정입니다: {key}")
        p.settings[key] = value
    if import_cfg is not None:
        sheets = m.sheet_names(students)
        chosen = placement_ws.wizard_sheet(sheets, sheet)
        grid, merged = m.read_grid(students, chosen)
        base_cfg = m.auto_detect(grid, merged)
        cfg = placement_ws.normalize_import_cfg(import_cfg, base_cfg, len(grid), max((len(r) for r in grid), default=0))
        parsed = m.parse_with_mapping(grid, cfg)
        if parsed["errors"]:
            raise TaskError("\n".join(parsed["errors"]))
        relations, rel_report = [], []
        if not str(students).lower().endswith(".csv"):
            import openpyxl
            wb = openpyxl.load_workbook(students, data_only=True)
            try:
                relations, rel_report = m._read_relations(wb, chosen or wb.worksheets[0].title, parsed["students"])
            finally:
                wb.close()
        report = m.apply_students(p, parsed, students, relations, rel_report)
        m.finish_numbers(p)
    else:
        report = m.load_file_auto(p, students, sheet=sheet)
    naming.prepare_choices([p], subject_tags, extra_subjects, checked_counts)
    notes = naming.check_names(naming.mban_items(p), p.settings.get("school_year"), extra_subjects, "학생 명단 ", subject_tags)
    return {"files": _placement_files(ctx, m, [p]), "students": len(p.students), "report": [str(x) for x in report], "subject_notes": notes}


@task("placement.solve")
def placement_solve(ctx, placements, seconds=600, seed=None, extra_subjects=None, subject_tags=None, checked_counts=None):
    """.mban 한 개(한 학년) 또는 두 개(두 학년 동시) → 반 배정과 이동수업 표를 함께 계산한 새 .mban

    원본: JointPage.config / run / apply — 저장된 편성 설정 위에 시간만 바꿔 계산하고 최고 안을 적용한다.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, (int, float)) or not (1 <= seconds <= 3600 and math.isfinite(seconds)):
        raise TaskError("계산 시간은 1~3600초(최대 1시간)로 정하세요.")
    m = programs.load("placement")
    projects = sorted((m.Project.load(str(x)) for x in placements), key=lambda p: int(p.settings.get("target_grade") or 0))
    naming.prepare_choices(projects, subject_tags, extra_subjects, checked_counts)
    config = m.joint_config()
    shared, conflicts = {}, []
    for p in projects:
        saved = p.settings.get("joint") or {}
        for key, value in saved.items():
            if key in ("ops", "tables"):              # 학년·학기별 키(작업 고유번호:학기)라 서로 겹치지 않는다
                config[key].update(copy.deepcopy(value))
            elif key in ("seconds", "seed", "mode"):  # 이번 실행에서 정하는 값
                continue
            elif key in shared and shared[key][1] != value:
                conflicts.append(f"{key}: {shared[key][0]}학년 {shared[key][1]!r} / {p.settings.get('target_grade')}학년 {value!r}")
            else:
                shared.setdefault(key, (p.settings.get("target_grade"), copy.deepcopy(value)))
    if conflicts:
        raise TaskError("두 학년의 공통 편성 설정이 서로 다릅니다. 한쪽으로 맞춘 뒤 다시 계산하세요.\n" + "\n".join(sorted(conflicts)))
    config.update({key: value for key, (_grade, value) in shared.items()})
    config.update(seconds=float(seconds), mode=len(projects))
    if seed is not None:
        config["seed"] = int(seed)
    m.joint_validate(projects, config)

    def progress(info):
        elapsed = info.get("seconds", 0)
        ctx.progress(min(99, 100 * elapsed / max(1, seconds)), info.get("stage") or f"{info.get('round', '')}회차 개선")

    ctx.on_stop(m.cancel_all)
    result = m.joint_search(copy.deepcopy(projects), config, ctx.stop, progress)
    if not result.get("best"):
        raise TaskError("첫 안이 나오기 전에 멈춰 저장할 결과가 없습니다.")
    result.setdefault("config", config)
    m.apply_joint_result(projects, result)
    score = result["best"]["score"]
    # 원본 점검 결과는 (수준, 학생, 문구)다. 학생 정보는 빼고 수준과 문구만 남긴다(W-033 ①)
    counted = {}
    for p in projects:
        for sem in p.semesters:
            for x in m.move_assignment_issues(p, sem):
                key = f"{p.settings.get('target_grade')}학년 {sem}학기: {x[0]} · {x[2]}"
                counted[key] = counted.get(key, 0) + (1 if x[1] else 0)
    issues = [f"{k} ({n}명)" if n > 1 else k for k, n in counted.items()]
    short = []                           # 요청한 최소 고정반 수와 실제로 만들어진 수
    for p in projects:
        for sem in p.semesters:
            need = m.jfixneed(config, p, sem)[0]
            made = {(b["label"], int(e["room"])) for b in m.blocks_of(p, sem) for e in b["rooms"] if e.get("fixed")} | set(m.home_only_rooms(p, sem))
            if len(made) < need:
                short.append(f"{p.settings.get('target_grade')}학년 {sem}학기: 고정반을 {need}개 이상 요청했지만 {len(made)}개만 만들어졌습니다.")
    return {"files": _placement_files(ctx, m, projects), "valid": bool(score["valid"]), "unassigned": score.get("unassigned", 0),
            "first": score["first"], "second": score["second"], "issues": issues,
            "fixed_short": short, "errors": list(result["best"].get("errors", []))}


@task("placement.export")
def placement_export(ctx, placements, extra_subjects=None, subject_tags=None, checked_counts=None):
    """.mban → 반편성 결과·이동수업 결과 엑셀, 시간표로 넘길 .moveplan과 그 차수 대응표(D3)"""
    m = programs.load("placement")
    projects = [m.Project.load(str(x)) for x in placements]
    for p in projects:
        complete_history(p)
    naming.prepare_choices(projects, subject_tags, extra_subjects, checked_counts)
    files = []
    for p in projects:
        grade = p.settings.get("target_grade")
        out = ctx.out / f"반편성결과_{grade}학년.xlsx"
        m.export_class_result(p, str(out))
        files.append(str(out))
        for sem in p.semesters:
            out = ctx.out / f"이동수업결과_{grade}학년_{sem}학기.xlsx"
            m.export_move_result(p, sem, str(out))
            files.append(str(out))
    plan = ctx.out / "이동수업.moveplan"
    report = m.export_timetable_moveplan(projects, str(plan))
    mapping = ctx.out / "이동수업.moveplan.차수대응.json"
    mapping.write_text(json.dumps(links.wave_map(m, projects, plan), ensure_ascii=False, indent=1), encoding="utf-8")
    return {"files": files, "moveplan": str(plan), "links": str(mapping), "report": report}


@task("placement.check_relations")
def placement_check_relations(ctx, placement):
    """담임 요청(분리·같은반)을 모두 지킬 수 있는지 계산해 보고서로 남긴다. 반 배정은 바꾸지 않는다."""
    return placement_tools.relation_fix(placement, ctx.out)


@task("placement.reassign")
def placement_reassign(ctx, placement, semesters=None, mid=None, seconds=None):
    """이동수업 표는 그대로 두고 학생 좌석만 다시 배정한 새 .mban"""
    if seconds is not None and (type(seconds) is not int or not 5 <= seconds <= 600):
        raise TaskError("계산 시간은 5~600초로 정하세요.")
    dst = ctx.out / Path(placement).name
    return {"report": placement_tools.reassign(placement, dst, semesters, mid=mid, seconds=seconds,
                                               on_stop=ctx.on_stop, stop=ctx.stop), "files": [str(dst)]}


BLOCKING = ("오류", "경고")


def _issue(item):
    """원본의 (수준, 학생, 시간, 문구)에서 학생 정보는 sid만 남긴다(W-005 L2)."""
    level, student, slot, text = item
    return {"level": level, "sid": (student or {}).get("sid"), "slot": str(slot or ""), "text": text}


@task("placement.read_timetable")
def placement_read_timetable(ctx, placements, timetable, semester, links_file=None):
    """완성 시간표를 차수 ID로 반편성에 이어 학생별 이동수업 시간을 만든다.

    confirmed는 차수가 모두 근거 있게 이어졌고(unresolved 없음) 학생별 차단 문제(오류·경고)가 없을 때만 True다.
    False인 결과는 확인 전에 확정·출력하지 않는다. issues에는 학생 ID(sid)와 문구만 남긴다(이름·구학번 없음).
    """
    m = programs.load("placement")
    parsed = m.parse_timetable_result(str(timetable))
    wave_map = links.load_wave_map(links_file)
    notes, unresolved = [], []
    records = links.connection_records(m, str(timetable))
    match = links.match_by_id(m, str(timetable), notes, unresolved, wave_map, records)
    out = []
    for path in placements:
        p = m.Project.load(str(path))
        links.mark_fixed(m, p, str(semester), wave_map)
        view = links.fixed_subject_view(m, p, str(semester), parsed, wave_map, records, unresolved)
        original = m.match_timetable
        try:
            m.match_timetable = match
            schedules, issues = m.build_personal_schedules(p, str(semester), view)[:2]
        finally:
            m.match_timetable = original
        out.append({"grade": p.settings.get("target_grade"), "students": len(schedules), "issues": [_issue(x) for x in issues],
                    "names": {st["sid"]: st["name"] for st in p.students},
                    "schedules": {sid: {f"{day}{period}": [x["subject"], x["teacher"], x["room"]] for (day, period), x in week.items() if x["moving"]}
                                  for sid, week in schedules.items()}})
    blocking = sum(1 for g in out for x in g["issues"] if x["level"] in BLOCKING)
    return {"grades": out, "notes": notes, "unresolved": unresolved, "blocking": blocking, "confirmed": not unresolved and not blocking}
