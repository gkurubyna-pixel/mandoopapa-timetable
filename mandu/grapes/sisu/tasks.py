"""정원·시수 계산 작업. 입력 파일은 고치지 않고 ctx.out 폴더에 새 파일로 만든다. 원본 화면에만 있던 절차를 옮긴 곳에는 '원본:' 표시를 남긴다."""

import re

from mandu.stem import catalog, programs
from mandu.stem.tasks import TaskError, task

from . import workspace
from .workspace import public_warnings
from mandu.stem.rules import enrollment, names as naming, subjects as subject_links

LOST_SHOWN = 20


def _lost_subjects(old, lost):
    """원본 merge_inputs의 '2-1 과목(선택군)' 문자열을 '2학년 1학기 과목'으로 바꾼다.
    과목명·선택군에도 괄호가 있을 수 있어 문자열을 자르지 않고 옛 행과 맞춰 본다."""
    labels = {f"{r['grade']}-{r['sem']} {r['name']}({r.get('block', '')})":
              f"{r['grade']}학년 {r['sem']}학기 {r['name']}" for r in old.rows}
    return [labels.get(x, x) for x in lost]


@task("sisu.import")
def sisu_import(ctx, curriculum, settings=None, staff=None, sheet=None, layout=None, base_sisu=None, blocks_override=None,
                bracket_actions=None, extra_subjects=None, subject_tags=None):
    """편제표 엑셀 → .sisu. staff: {담당: 정교사 수}, layout: 사용자 지정 열·행, base_sisu: 재읽기 시 기존 입력 병합"""
    m = programs.load("sisu")
    p = m.Project()

    def apply_settings():
        for key, value in (settings or {}).items():
            if key not in p.settings:
                raise TaskError(f"알 수 없는 학교 설정입니다: {key}")
            if key == "classes_now":
                workspace.update_classes(m, p, value)
            else:
                p.settings[key] = value

    apply_settings()
    sheet = sheet or m.guess_all_grade_sheet(m.sheet_names(curriculum))
    layout = workspace.normalize_layout(m, layout)
    workspace.check_curriculum(curriculum, sheet, layout)
    report = m.load_curriculum(p, curriculum, sheet, layout=layout or None)
    if not p.rows:
        raise TaskError("읽은 과목이 없습니다. 시트와 자료 시작 행을 확인하세요.")
    m.sync_career_rows(p)
    lost = []
    if base_sisu:
        old = m.Project.load(str(base_sisu))
        if isinstance(bracket_actions, dict) and bracket_actions:
            workspace.align_bracket_inputs(old, p, bracket_actions)
        kept = m.merge_inputs(old, p)
        lost = _lost_subjects(old, p._merge_lost)
        summary = (f"다시 읽기 결과 · 기존 행 연결 {kept}건 · 수동 추가 행 유지 {len(p._merge_manual)}건"
                   f" · 옮기지 못한 입력 {len(lost)}건. 기존 파일은 그대로 남아 있습니다.")
        if lost:
            # 화면은 '다시 읽기 결과' 줄만 확인 창에 띄우므로 과목 이름도 같은 줄에 적는다.
            more = f" 외 {len(lost) - LOST_SHOWN}건" if len(lost) > LOST_SHOWN else ""
            summary += f" 옮기지 못한 과목: {', '.join(lost[:LOST_SHOWN])}{more}"
        report = list(report) + [summary]
        apply_settings()
        m.sync_career_rows(p)
    if bracket_actions is not None:
        applied = workspace.apply_bracket_actions(m, p, bracket_actions)
        if applied:
            report = list(report) + [f"괄호 표기 과목 {applied}건에 선택한 처리 방식을 적용했습니다."]
    if blocks_override is not None:
        before = set(p.curriculum_review)
        workspace.apply_blocks(m, p, blocks_override)
        report = [msg for msg in report if msg not in before.difference(p.curriculum_review)]
    notes = naming.check_sisu(p, extra_subjects, "편제표 ", subject_tags, allow_unknown=True)
    for name, count in (staff or {}).items():
        if p.bucket(name) is None:
            raise TaskError(f"담당 목록에 없는 교과입니다: {name}")
        p.set_staff(name, regular=count)
    out = ctx.out / "정원시수.sisu"
    p.save(str(out))
    return {"file": str(out), "rows": len(p.rows), "review": list(p.curriculum_review), "report": [str(x) for x in report],
            "subject_notes": notes, "lost_subjects": lost}


def _school_name(value):
    return " ".join(str(value or "").split())


def _school_year(value):
    found = re.fullmatch(r"(\d{4})(?:\.0)?\s*(?:학년도)?", str(value or "").strip())
    return found.group(1) if found else ""


def _check_school(sisu_settings, projects):
    """다른 학교·학년도 자료가 섞이지 않게 막는다. 빈 값은 비교하지 않는다(구형 파일).
    학교명은 올해 반편성·원본과 같이 표기가 같아야 한다('고'와 '고등학교'를 같게 보지 않는다)."""
    for mban_key, sisu_key, clean, label, unit in (
            ("school_name", "school_name", _school_name, "학교 이름이", ""),
            ("school_year", "year", _school_year, "학년도가", "학년도")):
        sisu_value = clean(sisu_settings.get(sisu_key))
        first = None
        for project in projects:
            value = clean(project.settings.get(mban_key))
            if not value:
                continue
            grade = int(project.settings.get("target_grade") or 2)
            if sisu_value and value != sisu_value:
                raise TaskError(f"{label} 다릅니다. 정원·시수({sisu_value}{unit})와 반편성 {grade}학년({value}{unit})을 "
                                "확인하세요. 저장하지 않았습니다.")
            if first and value != first[1]:
                raise TaskError(f"반편성 파일끼리 {label} 다릅니다. {first[0]}학년({first[1]}{unit})과 "
                                f"{grade}학년({value}{unit})을 확인하세요. 저장하지 않았습니다.")
            first = first or (grade, value)


def _compare_demand(by_grade, grade, source, snapshot):
    """같은 학년은 첫 파일과 학기·과목 집합, 인원, 분반 수가 전부 같아야 한다."""
    if grade not in by_grade:
        by_grade[grade] = (source, snapshot)
        return
    first, previous = by_grade[grade]
    for key in sorted(previous.keys() | snapshot.keys()):
        if previous.get(key) == snapshot.get(key):
            continue
        sem, name = key
        if key not in previous or key not in snapshot:
            reason = "과목 구성"
        else:
            fields = ("신청 인원", "분반 수")
            reason = ", ".join(k for k, x, y in zip(fields, previous[key], snapshot[key]) if x != y)
        raise TaskError(f"{grade}학년 {sem}학기 입력 {first}번과 입력 {source}번의 자료가 충돌합니다. "
                        f"'{name}' 행의 {reason} 차이를 확인하고 올바른 파일 하나를 다시 선택하세요. "
                        "저장하지 않았습니다.")


@task("sisu.apply_moves")
def sisu_apply_moves(ctx, sisu, placements, subject_pairs=None, extra_subjects=None, subject_tags=None, checked_counts=None):
    """이동수업 결과(.mban 여러 개)의 과목별 인원·강좌 수를 넣은 새 .sisu

    W-056: 시간표와 같은 규칙으로 미연결 선택과목의 개설 후보를 candidates로 돌려
    담당자가 선택한 짝(subject_pairs)으로 다시 실행할 때만 반영한다. 원본 과목 둘이 한 행으로 모이면 저장하지 않는다.
    """
    m = programs.load("sisu")
    p = m.Project.load(sisu)
    pm = programs.load("placement")
    naming.check_sisu(p, extra_subjects, "정원·시수 파일 ", subject_tags, allow_unknown=True)
    try:
        approved = subject_links.approved_map(subject_pairs)
    except ValueError as exc:
        raise TaskError(str(exc)) from None
    tags = enrollment.tags_with_closed(subject_tags)
    missed, closed, candidates, linked = [], [], [], []
    # 같은 대상 행은 파일을 넘어 한 번만 적용한다. 분반 미상(None)과 0은 서로 다르다.
    pending = {}
    remove = set()
    protected = {}
    by_grade = {}
    manual = []
    confirmed = {}
    projects = [pm.Project.load(str(path)) for path in placements]
    _check_school(p.settings, projects)
    naming.prepare_choices(projects, tags, extra_subjects, checked_counts)
    for source, (path, project) in enumerate(zip(placements, projects), 1):
        data = m.read_move_result(str(path))
        for term, names in project.settings["zero_choices"].items():
            subjects = data["sems"].setdefault(int(term), {})
            for name in names:
                subjects.setdefault(name, (0, None))
        grade = data["grade"]
        # 미연결·폐강까지 포함한 학기별 전체 수요를 비교한다. 부분 파일을 합치지 않는다.
        snapshot = {}
        for sem, subjects in sorted(data["sems"].items()):
            rows = [r for r in p.rows if r["grade"] == grade and r["sem"] == sem and not r.get("career")]
            for original, (n, sec) in subjects.items():
                name = catalog.clean(original)
                where = f"{grade}학년 {sem}학기 {name}"
                item = (sem, name)
                if item in snapshot:
                    raise TaskError(f"{where}: 한 파일에서 공백만 다른 과목명이 중복됩니다. 과목명을 확인하세요.")
                snapshot[item] = (n, sec)
                if grade in by_grade and by_grade[grade][1].get(item) == (n, sec):
                    continue
                key = (grade, int(sem), name)
                try:
                    row, status, options = subject_links.match(name, rows, approved.get(key), tags)
                except subject_links.Conflict as exc:
                    raise TaskError(str(exc)) from None
                if status == "approved":
                    if n == 0:
                        raise TaskError(f"{where}: 0명 과목에는 과목 짝을 적용할 수 없습니다.")
                    confirmed[key] = id(row)
                if status in ("none", "candidate") and n > 0:
                    manual.append((dict(grade=grade, semester=int(sem), subject=name,
                                        students=n, sections=sec, options=options), rows))
                target_closed = row is not None and catalog.is_closed(row["name"], tags)
                if n == 0:
                    if sec not in (None, 0):
                        raise TaskError(f"{where}: 0명 과목에 분반이 있습니다.")
                    # 동명 폐강 행만 여러 개라면 아래에서 함께 제외할 수 있다.
                    if status == "ambiguous" and any(not catalog.is_closed(x, tags) for x in options):
                        raise TaskError(f"{where}: 정원·시수 과목 행이 중복되어 0명을 반영할 수 없습니다. "
                                        "중복 행을 확인하세요. 저장하지 않았습니다.")
                    # 별도 폐강 열이 기존 정상 과목의 수요를 덮어쓰지 않도록 한다.
                    if row is not None and (target_closed or not catalog.is_closed(name, tags)):
                        if row.get("students") not in (None, 0):
                            raise TaskError(f"{where}: 기존 신청 인원이 있습니다. 0명 자료와 대조하세요.")
                        if row.get("actual") not in (None, 0):
                            raise TaskError(f"{where}: 0명 과목에 분반이 있습니다.")
                        remove.add(id(row))
                    note = f"{where}: 0명(폐강)"
                    if row is not None and not target_closed and catalog.is_closed(name, tags):
                        protected[len(closed)] = id(row)
                    closed.append(note)
                    continue
                if status == "ambiguous" and any(catalog.is_closed(x, tags) for x in options):
                    raise TaskError(f"{where}: 동명 폐강 행이 여러 개입니다. 과목을 확인하세요.")
                if target_closed:
                    # 구형 .mban은 디스크에 폐강 꼬리표가 남아 정확히 그 행이 선택될 수 있다.
                    opened = enrollment.open_name(row["name"], tags)
                    opened_base = catalog.base(opened, tags)
                    for other in rows:
                        if other is row or catalog.is_closed(other["name"], tags):
                            continue
                        if catalog.base(other["name"], tags) == opened_base:
                            raise TaskError(f"{where}: 폐강 표시를 빼면 정원·시수 과목명이 중복됩니다. "
                                            f"'{row['name']}' 행과 '{other['name']}' 행을 확인하세요. "
                                            "저장하지 않았습니다.")
                    row["name"] = opened
                if row is not None:
                    # 같은 이름의 행도 별개일 수 있어 실제로 연결된 행을 기준으로 비교한다.
                    target = (data["grade"], sem, id(row))
                    if target in pending:
                        first, previous = pending[target]
                        if previous[1] != name:
                            inputs = f"입력 {first}번" if first == source else f"입력 {first}번과 입력 {source}번"
                            raise TaskError(f"{grade}학년 {sem}학기 {inputs}의 자료가 충돌합니다. "
                                            f"서로 다른 과목이 한 과목 '{row['name']}'으로 모입니다. "
                                            "과목명과 연결할 짝을 다시 선택하세요. 저장하지 않았습니다.")
                        continue
                    pending[target] = (source, (row, name, n, sec))
                    if status == "approved":
                        linked.append(f"{where} → {row['name']}(담당자 확인)")
                elif status == "ambiguous":
                    missed.append(f"{where}: {n}명·{sec or 0}분반 — 같은 이름의 편제표 행이 여럿입니다. 중복을 확인하세요.")
        _compare_demand(by_grade, grade, source, snapshot)
    # 명단에 열이 없더라도 반영한 학년·학기의 폐강 표시만 정리한다.
    # 미반영 학기, 공통과목, 단순히 열이 없는 일반 과목은 0명으로 추측하지 않는다.
    covered = {(g, sem) for g, (_, snapshot) in by_grade.items() for sem, _ in snapshot}
    for row in p.rows:
        if ((row["grade"], row["sem"]) in covered and not row.get("career")
                and catalog.is_closed(row["name"], tags)):
            remove.add(id(row))
    if approved.keys() != confirmed.keys() or remove.intersection(confirmed.values()):
        raise TaskError("선택한 과목이 사라졌거나 폐강 대상입니다. 과목 짝을 다시 확인하세요.")
    applied_rows = {id(pair[0]) for _, pair in pending.values()}
    reserved = applied_rows | remove
    for item, rows in manual:
        used = {catalog.clean(r["name"]) for r in rows if id(r) in reserved}
        subject_links.offer(item, rows, tags, used)
        where = f"{item['grade']}학년 {item['semester']}학기 {item['subject']}"
        sections = "분반 미확인" if item["sections"] is None else f"{item['sections']}분반"
        if item["options"]:
            candidates.append(item)
            reason = "동일 과목 확인 전에는 반영하지 않았습니다"
        else:
            reason = "연결 가능한 개설 과목이 없습니다. 편제표의 학점·개설 여부와 기존 연결을 확인하세요."
        missed.append(f"{where}: {item['students']}명·{sections} — {reason}")
    remove.difference_update(applied_rows)
    for index, row_id in protected.items():
        if row_id not in remove and row_id not in applied_rows:
            closed[index] += " — 별도 폐강 열만 제외하고 정원·시수 정상 행의 기존 값은 유지했습니다."
    p.rows[:] = [r for r in p.rows if id(r) not in remove]
    pairs = [pair for _, pair in pending.values()]
    m.apply_move_pairs(pairs)
    applied = len(pairs)
    missed.extend(naming.check_sisu(p, extra_subjects, "반영 결과 ", tags, allow_unknown=True))
    out = ctx.out / "정원시수.sisu"
    p.save(str(out))
    return {"file": str(out), "applied": applied, "missed": missed, "closed": closed, "candidates": candidates, "linked": linked}


@task("sisu.report")
def sisu_report(ctx, sisu):
    """.sisu → 교과별 시수 요약과 엑셀 보고서"""
    m = programs.load("sisu")
    p = m.Project.load(sisu)
    out = ctx.out / "정원시수_보고서.xlsx"
    m.export_excel(p, str(out))
    lines, total, _special = m.summary(p)
    keep = [{"level": x["level"], "dept": x["dept"], "name": x["name"], "teachers": x.get("teachers"),
             "hours": x["hours"]["actual"], "per": (x.get("per") or {}).get("actual")} for x in lines]
    return {"file": str(out), "lines": keep, "total_hours": total["actual"], "total_teachers": total["teachers"],
            "warnings": public_warnings(m, p)}
