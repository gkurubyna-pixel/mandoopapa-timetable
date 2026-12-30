"""시간표 계산 작업. 입력 파일은 고치지 않고 ctx.out 폴더에 새 파일로 만든다."""
import copy
import sys
import time
from pathlib import Path

from mandu.stem import catalog, programs
from mandu.stem.tasks import TaskError, task

from . import engine_diagnostics, timetable_repair, timetable_runs
from .timetable_ws import ViewCopyError, _open_annual, _own_run, save_annual_checked
from mandu.stem.rules import enrollment, links, names as naming, subjects as subject_links


def _open_timetable(ctx, path):
    """시간표 작업 파일을 연다. 내려받은 조회·배포용 사본으로는 재편성하지 않는다(서버의 원본을 쓴다)."""
    m = programs.load("timetable")
    m.backend()
    links.allow_same_subject(m)
    try:
        return m, _open_annual(m, path, ctx.out.parent)
    except ViewCopyError as exc:
        raise TaskError(str(exc)) from None


def _save_timetable(ctx, m, annual):
    out = ctx.out / "시간표.manduy"
    save_annual_checked(m, out, annual)
    return str(out)


@task("timetable.new")
def timetable_new(ctx, sisu, extra_subjects=None, subject_tags=None):
    """.sisu → 두 학기 시간표 작업(.manduy). 교사 이름은 교과별 임시 이름으로 채운다."""
    subject_tags = enrollment.tags_with_closed(subject_tags)
    sp = programs.load("sisu").Project.load(str(sisu))
    naming.check_sisu(sp, extra_subjects, "정원·시수 파일 ", subject_tags)
    m = programs.load("timetable")
    m.backend()
    preview = m.sisu_preview(str(sisu))
    # 확인된 폐강은 원본 행을 보존하고, 실제 개설 과목 목록에서만 제외한다.
    preview["courses"] = [c for c in preview["courses"] if not catalog.is_closed(c["name"], subject_tags)]
    annual = m.new_annual()
    m.import_sisu(annual, preview, preview["classes"])
    return {"file": _save_timetable(ctx, m, annual), "teachers": {s: len(t["roster"]) for s, t in annual["terms"].items()}}


@task("timetable.import_moves")
def timetable_import_moves(ctx, manduy, moveplan, hours, links_file=None, subject_pairs=None, subject_tags=None):
    """.moveplan의 차수·학생을 두 학기에 넣는다.

    hours: 시간표 담당자가 확정한 학점. 4, {"1": 4, "2": 3}, 또는 학기마다
           {"default": 4, "grades": {"2": 3}, "groups": {...}, "waves": {원본 차수 ID: 학점}} (links.resolve_hours)
    links_file: placement.export가 만든 차수 대응표. 같은 차수를 나눈 행을 합칠 때 꼭 필요하다.

    원본: GuidedWindow 조상의 import_move_path. 학점은 반편성이 정하지 않으므로 여기서 꼭 받는다.
    한 묶음에 같은 과목 교실이 여럿이면 그만큼 교사가 필요하다. 모자란 곳은 shortages로 알린다(가져오기는 된다).
    """
    m, annual = _open_timetable(ctx, manduy)
    enrollment.check_annual(annual, None, subject_tags)
    wave_map = links.load_wave_map(links_file, moveplan)
    try:
        approved = subject_links.approved_map(subject_pairs)
    except ValueError as exc:
        raise TaskError(str(exc)) from None
    done, shortages, weekly = {}, [], []
    all_links, all_unlinked, all_unverified, all_mixed, all_audit, same_subject = [], [], [], [], [], []
    for sem in ("1", "2"):
        term = annual["terms"][sem]
        waves, students = m.read_moveplan(str(moveplan), int(sem), term)
        grades = {w["grade"] for w in waves}
        if not grades:
            raise TaskError(f"{sem}학기에 가져올 이동 차수가 없습니다.")
        chosen = links.resolve_hours(hours, sem, waves, wave_map)
        for wave in waves:
            wave["hours"] = chosen[wave["id"]][0]
        waves, students = links.merge_split_rows(waves, students, wave_map, sem)
        # W-037: 정원·시수와 같은 규칙으로 과목을 잇고(교과 미지정 방지), 학점을 과목 학점과 대조한다(2A)
        try:
            linked, unlinked = subject_links.link(annual, term, sem, waves, students, approved,
                                                  catalog.DEFAULT_TAGS if subject_tags is None else subject_tags)
        except subject_links.Conflict as exc:
            raise TaskError(str(exc)) from None
        problems, unverified = subject_links.check_hours(term, sem, waves, wave_map)
        if problems:
            raise TaskError("학점이 과목 학점과 맞지 않아 가져오지 않았습니다(작업 파일은 그대로입니다).\n" + "\n".join(problems))
        table, subjects = m.decode_books(term)
        proposed = copy.deepcopy(term)
        m.remove_imported_grade_homes(proposed, subjects, grades)
        proposed["waves"] = [w for w in proposed["waves"] if w["grade"] not in grades] + waves
        proposed["students"] = [s for s in proposed["students"] if int(s["grade"]) not in grades] + students
        proposed["source"] = Path(moveplan).name
        links.capture_fixed_links(proposed, sem, grades, waves, wave_map, linked)
        subject_links.rename_choices(proposed, sem, linked)
        m.validate_choice_reference(proposed)
        proposed = m.materialize_fixed_homes(proposed, table, subjects)
        m.validate_moves(proposed, require_teachers=False)
        # W-039: 반편성 묶음과 편제표 선택군이 섞였는지 가져오기 때 알린다(고치지 않는다). 시간표 편성에서 멈추는 구조 검사도 미리 본다
        mixed = [dict(x, semester=int(sem)) for x in subject_links.mixed_blocks(proposed, grades)]
        try:
            audit = m.choice_structure_audit(proposed, annual.get("sisu_source", {}))["issues"]
        except Exception as exc:          # 검사 자체가 못 돌면 그 사실을 알린다(정상으로 보지 않는다)
            audit = [f"선택군 구조 검사를 하지 못했습니다: {str(exc)[:120]}"]
        all_mixed += mixed
        same_subject += [dict(x, semester=int(sem)) for x in links.same_subject_waves(proposed["waves"])]
        if audit:
            all_audit.append({"semester": int(sem), "count": len(audit), "examples": [str(x)[:160] for x in audit[:5]]})
        proposed["moves_dirty"] = proposed["assignment_needs_seed"] = True
        m.invalidate_structural_result(proposed, "이동수업 편성표를 교체했습니다.")
        m.sync_roster(proposed, table, subjects)
        m.encode_books(proposed, table, subjects)
        annual["terms"][sem] = proposed
        done[sem] = {"waves": len(waves), "students": len(students), "fixed": len(proposed.get("detached_fixed", [])),
                     "hours": {w["id"]: w["hours"] for w in waves}}
        shortages += [dict(x, semester=int(sem)) for x in links.teacher_shortages(m, proposed)]
        weekly.append(links.weekly_diagnosis(m, proposed, subjects, table, annual.get("sisu_source", {}), int(sem)))
        all_links += linked
        all_unlinked += unlinked
        all_unverified += unverified
    actual_pairs = {(x["grade"], x["semester"], catalog.clean(x["subject"])): catalog.clean(x["course"])
                    for x in all_links if x["basis"] == "담당자 확인"}
    if actual_pairs != approved:
        raise TaskError("선택한 과목과 실제 연결이 다릅니다. 시간표 과목 짝을 다시 확인하세요.")
    return {"file": _save_timetable(ctx, m, annual), "terms": done, "shortages": shortages, "weekly": weekly,
            "links": all_links, "unlinked": all_unlinked, "hours_unverified": all_unverified,
            "choice_conflicts": all_mixed, "choice_audit": all_audit, "same_subject": same_subject, "choice_options": list(subject_links.CHOICE_OPTIONS) if all_mixed or all_audit else []}


@task("timetable.assign")
def timetable_assign(ctx, manduy, semester, keep_existing=False, seed=None, subject_tags=None):
    """한 학기 전체 수업에 교사를 임의 배정한다.

    원본: UnifiedAssignmentWindow.assign_teachers
    """
    m, annual = _open_timetable(ctx, manduy)
    enrollment.check_annual(annual, semester, subject_tags)
    term = annual["terms"][str(semester)]
    table, subjects = m.decode_books(term)
    m.sync_roster(term, table, subjects)
    shortages = links.teacher_shortages(m, term)
    if shortages:
        unknown = sum(1 for x in shortages if x.get("kind") == "교과 미지정")
        head = f"교사 배정 전 검사에서 멈췄습니다: 교과 미지정 {unknown}곳 · 같은 시간 맡을 교사 부족 {len(shortages) - unknown}곳."
        raise TaskError(head + "\n" + "\n".join(x["message"] for x in shortages))
    attempts, restore = _record_solver(m)
    try:
        plan = m.unified_teacher_assignment_plan(term, subjects, table, annual.get("sisu_source", {}), keep_existing, seed)
    except ValueError as exc:
        last = attempts[-1]["status"] if attempts else ""
        kind = {"INFEASIBLE": "조건을 모두 만족하는 조합이 없음(INFEASIBLE)", "UNKNOWN": "제한 시간 종료(UNKNOWN, 불가능하다는 뜻은 아님)"}.get(last, last or "판정 없음")
        raise TaskError(f"교사 배정 실패 — {kind}.\n{exc}\n시도: " + _attempt_text(attempts) + f" (seed {seed})") from None
    finally:
        restore()
    for change in plan["changes"]:
        if change["kind"] == "normal":
            sheet, row = subjects[change["sheet"]], change["row"]
            for col in range(7, 15):
                sheet.cell(row, col).value = None
            for n, part in enumerate(change["teachers"]):
                sheet.cell(row, 7 + n * 2, part["teacher"])
                sheet.cell(row, 8 + n * 2, part["hours"])
        else:
            wave = next(w for w in term["waves"] if w["id"] == change["wave_id"])
            next(s for s in wave["sections"] if s["id"] == change["section_id"])["teachers"] = change["teachers"]
    if any(c["kind"] in ("moving", "fixed") for c in plan["changes"]):
        term["moves_dirty"] = term["assignment_needs_seed"] = True
    m.encode_books(term, table, subjects)
    return {"file": _save_timetable(ctx, m, annual), "normal": plan["normal_count"], "moving": plan["moving_count"],
            "loads": plan["loads"], "differences": plan["issues"], "attempts": attempts}


def _record_solver(m):
    """교사 배정 CP-SAT 시도마다 걸린 시간·상태·설정을 남긴다(W-038 순서 5). 제약·벌점·설정은 바꾸지 않고 기록만 한다."""
    import time as _time
    from types import SimpleNamespace
    log, original = [], m.cp

    class Recorder(original.CpSolver):
        def Solve(self, model, *args, **kwargs):
            start = _time.monotonic()
            status = super().Solve(model, *args, **kwargs)
            p = self.parameters
            log.append({"seconds": round(_time.monotonic() - start, 2), "status": self.StatusName(status),
                        "max_time": p.max_time_in_seconds, "presolve": bool(p.cp_model_presolve), "random_seed": p.random_seed})
            return status

    proxy = SimpleNamespace(**{k: getattr(original, k) for k in dir(original) if not k.startswith("__")})
    proxy.CpSolver = Recorder
    m.cp = proxy

    def restore():
        m.cp = original
    return log, restore


def _attempt_text(attempts):
    return " / ".join(f"{n}차 {a['seconds']}초 {a['status']}(한도 {a['max_time']:g}초)" for n, a in enumerate(attempts, 1)) or "없음"


class _Catch:
    """원본 준비 작업자의 Signal 자리. emit된 값을 붙잡는다."""

    value = None

    def emit(self, value):
        self.value = value


def _stop_requested(ctx):
    stop = getattr(ctx, "stop", None)
    return ctx.stop_file.exists() or (stop is not None and stop.is_set())


@task("timetable.solve")
def timetable_solve(ctx, manduy, semester, seconds=1800, cores=1, candidates=None, prepare_seconds=20, partial=False, subject_tags=None, legacy_mode=None, resume=False, mode=None, resume_candidate=None):
    """한 학기 시간표를 편성한다(partial=True면 6 시간표 부분 수정 핀을 유지) → 결과 엑셀과 결과를 담은 새 .manduy

    candidates: 비교할 이동수업 배치 수. 생략 시 단일 기준 이어 계산은 기존 배치, 그 외에는 파일 설정을 쓴다.

    원본: GuidedWindow.start_preparation(전체 새 편성 / 부분 수정) → MovementPreparationWorker.run → 엔진(--engine-only)
    """
    m, annual = _open_timetable(ctx, manduy)
    sem = str(semester)
    enrollment.check_annual(annual, semester, subject_tags)
    table, subjects = m.decode_books(annual["terms"][sem])
    # 구버전 기준을 추정하지 않는다. 선택한 학기의 작업 사본에만 적용한다.
    if type(resume) is not bool or resume and partial:
        raise TaskError("이어서 계산과 부분 재편성은 따로 실행하세요.")
    hint = annual["terms"][sem].get("result") if resume else None
    if resume_candidate is not None:
        if not resume or not _own_run(Path(manduy), semester):
            raise TaskError("후보를 만든 작업에서 이어서 계산을 선택하세요.")
        row = timetable_runs.candidate(Path(manduy).parent, resume_candidate)
        if row["digest"] != m.policy_input_digest(table, subjects):
            raise TaskError("입력이 바뀌어 이 후보를 사용할 수 없습니다.")
        hint = str(row["path"])
        if mode is None:
            mode = row["mode"]
    if resume and (not hint or not Path(hint).is_file()):
        raise TaskError("이 학기에 저장된 결과가 없습니다. 새로 계산을 선택하세요.")
    if type(seconds) is not int or not 1 <= seconds <= 86400:
        raise TaskError("계산 시간은 1~86400초로 지정하세요.")
    if candidates is not None and (type(candidates) is not int or not 1 <= candidates <= 12):
        raise TaskError("후보 수는 1~12개로 지정하세요.")
    needs_mode = programs.requires_mode(m, table)
    if needs_mode:
        if legacy_mode not in ("balance", "sum", "worst"):
            raise TaskError("구버전 시간표입니다. 편성 기준을 선택한 뒤 다시 실행하세요.")
        cfg = m.read_json_sheet(table, m.POLICY_SHEET, {})
        m.write_json_sheet(table, m.POLICY_SHEET, dict(cfg, mode=legacy_mode))
    elif mode is not None:
        if mode not in ("sum", "balance", "worst", "compare"):
            raise TaskError("편성 기준을 확인하세요.")
        cfg = m.read_json_sheet(table, m.POLICY_SHEET, {})
        m.write_json_sheet(table, m.POLICY_SHEET, dict(cfg, mode=mode))
    try:
        config = m.policy_config(table, {"total_seconds": seconds})
    except (ValueError, TypeError, KeyError):
        raise TaskError("저장된 편성 설정을 읽을 수 없습니다. 원본 파일과 시간표 버전을 확인하세요.") from None
    term = m.materialize_fixed_homes(copy.deepcopy(annual["terms"][sem]), table, subjects)
    if needs_mode:
        m.encode_books(term, table, subjects)
    m.ensure_choice_metadata(term)
    if partial:
        cfg = m.read_json_sheet(table, m.PARTIAL_EDIT_SHEET, {}) or {}
        if not cfg:
            m.capture_partial_baseline(table, term.get("result", ""))
        m.prepare_partial_edit(term, table, subjects)
        term.update(seed_context="", placement_mode="partial")
    else:
        timetable_runs.prepare_full_search(m, table, subjects)
        term.update(seed_context="", placement_mode="fresh")
    ctx.progress(1, "이동수업 배치 준비")
    worker = m.MovementPreparationWorker(term, table, subjects, copy.deepcopy(annual.get("sisu_source", {})),
                                         m.history_context(annual, int(sem)), prepare_seconds)
    worker.completed, worker.failed = _Catch(), _Catch()
    ctx.on_stop(worker.cancel)
    folder = ctx.out / "편성"
    diagnostics = engine_diagnostics.Diagnostics(folder, ctx.out.parent)
    if _stop_requested(ctx):
        raise diagnostics.error(3, stopped=True)
    worker.run()
    if worker.failed.value:
        diagnostics.record("[입력오류]")
        diagnostics.record_input(worker.failed.value)
        raise diagnostics.error(2, _stop_requested(ctx))
    term, table, subjects = worker.completed.value

    folder.mkdir()
    table.save(folder / "TABLE.xlsx")
    subjects.save(folder / "t2.xlsx")
    sys.argv = ["engine", "--engine-only", "--table", str(folder / "TABLE.xlsx"), "--t2", str(folder / "t2.xlsx"),
                "--output", str(folder), "--stop-file", str(ctx.stop_file), "--workers", str(int(cores)),
                "--budget-seconds", str(int(seconds))]
    focus = resume and candidates is None and config["mode"] in timetable_repair.MODES
    # 새 계산: 규칙만 맞는 이동 배치 하나로 시작해 남은 시간을 모두 개선에 쓴다(W-175). 후보 수를 고르면 예전처럼 여럿을 비교한다
    quick = not resume and not partial and candidates is None and config["mode"] in timetable_repair.MODES and config["adoption"] == "policy"
    candidates = 1 if quick else timetable_runs.search_count(config, candidates, resume)
    base, begun = list(sys.argv), time.monotonic()
    if candidates:
        sys.argv += ["--candidate-count", str(int(candidates))]
    if hint:
        sys.argv += ["--start-from", hint]
    if focus or quick:
        # 배치가 하나면 고를 것이 없다. 짧은 시험·연장·집중으로 나누면 870초에서 끝나므로 받은 시간을 통째로 개선에 쓴다
        sys.argv += ["--search-strategy", "staged"]
    try:
        with diagnostics.capture():
            code = timetable_runs.run_search(m, ctx.out.parent, config, cores, candidates, focus=focus or quick, quick=quick)
            left = int(seconds - (time.monotonic() - begun))
            if quick and code == 3 and left > 0 and not _stop_requested(ctx):
                for failed in folder.glob("비교_*"):
                    failed.rename(failed.with_name("처음_" + failed.name))
                config = dict(config, total_seconds=left)
                sys.argv = base[:-1] + [str(left)]
                diagnostics.reasons.clear()
                code = timetable_runs.run_search(m, ctx.out.parent, config, cores, None)
    except Exception as exc:
        diagnostics.record("[실행오류]")
        diagnostics.record(type(exc).__name__)
        raise diagnostics.error(4, _stop_requested(ctx)) from None
    if code != 0:
        raise diagnostics.error(code, _stop_requested(ctx))
    try:
        winner = timetable_runs.winner(m, folder, config)
    except (ValueError, KeyError, OSError, IndexError) as exc:
        diagnostics.record("[실행오류]")
        diagnostics.record(type(exc).__name__)
        raise diagnostics.error(4, _stop_requested(ctx)) from None
    links.write_subject_links(winner["path"], annual["terms"][sem])     # W-037: 과목 연결 기록(재연결용)
    m.encode_books(term, table, subjects)
    term["result"] = winner["path"]
    term["result_signature"] = m.work_signature(term, table, subjects)
    annual["terms"][sem] = term
    audit = m.student_timetable_audit(term, winner["path"], table, subjects)
    term["result_unconfirmed"] = bool(audit["issues"])
    term["result_unconfirmed_count"] = len(audit["issues"])
    if term["result_unconfirmed"]:
        # 검토 후보는 결과 다운로드와 다른 업무의 파일 참조 범위 밖에 보관한다.
        relative = Path(winner["path"]).resolve().relative_to(folder.resolve())
        private = folder.rename(ctx.out.parent / "미확정편성")
        term["result"] = str(private / relative)
    kinds = {}
    for issue in audit["issues"]:
        row = issue.get("row") or []
        kind = str(row[3]) if len(row) > 3 else "기타"
        kinds[kind] = kinds.get(kind, 0) + 1
    # student_issues(원문: 학번·이름 포함)는 서버 안 대조용이다. 브라우저로는 종류별 건수만 나간다(redact, W-033 ①)
    saved = _save_timetable(ctx, m, annual)
    ctx.progress(100, "미확정 · 학생 검증 필요" if term["result_unconfirmed"] else "편성 완료 · 결과 시간표 보기")
    return {"file": saved, "timetable": term["result"], "unconfirmed": term["result_unconfirmed"],
            "students": len(audit.get("rows", [])), "student_issues": [i["detail"] for i in audit["issues"]], "student_issue_kinds": kinds,
            "heavy": {k: int(winner["metrics"][k]) for k in ("run4", "day6", "lunch3") if k in winner["metrics"]}}    # 확정 규칙(설계노트 0-2)에 어긋나게 남은 건수. 점수는 넣지 않는다
