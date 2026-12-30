"""시간표 작업별 최고 기록, 결과 확인 및 이어 계산. 점수 내역은 작업 프로세스 안에 둔다."""
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

from mandu.stem import disk, jobs, redact, timetable_penalty
from . import timetable_repair, timetable_swap

START_SHARE = 0.6               # 첫 완성 시간표를 찾는 데 쓸 수 있는 몫. 이 안에 못 찾으면 원래 방식으로 다시 한다
SCORES = {"balance": "balance", "sum": "total", "worst": "max_cost"}


def lunch_runs(E, meta, solver, puzzles, x, slots):
    """점심을 사이에 둔 3시간 연속(기본 3·4·5, 4·5·6교시) 건수. 원본의 4연강 집계는 점심에서 끊어 세므로 따로 센다."""
    at, pa = {s["slot_id"]: (s["day"], s["period"]) for s in slots}, meta["policy_W"]["pa"]
    owner = {p["id"]: p["teacher"] for p in puzzles}
    busy = {(t, *at[s]) for (t, s), rows in E.TEACHER_FIXED_DETAILS.items()
            if t in meta["policy_cost"] and any(d.get("source") in ("반별 이동수업", "이동수업 전체 교사", "회의") for d in rows)}
    busy |= {(owner[pid], *at[s]) for (pid, s), var in x.items()
             if owner.get(pid) in meta["policy_cost"] and solver.Value(var)}
    return sum((t, d, p + 1) in busy and (t, d, p + 2) in busy for t, d, p in busy if p <= pa < p + 2)


def prepare_full_search(m, table, subjects):
    """전체·이어 계산 사본에서만 부분 편성 임시 핀을 해제한다."""
    if m.PARTIAL_EDIT_SHEET in table:
        del table[m.PARTIAL_EDIT_SHEET]
    m.clear_normal_positions(table, subjects)


def search_count(config, candidates, resume):
    """이어 계산의 기본값은 기존 배치 집중 개선. 명시한 후보 수와 비교 설정은 유지한다."""
    if resume and candidates is None and config["mode"] != "compare":
        return 1
    return candidates


def run_search(m, folder, config, workers, candidates, *, focus=False, quick=False):
    """웹 작업의 인자와 시간 예산을 그대로 원본 엔진에 한 번 전달한다."""
    with observe(m, folder, config, workers, candidates, focus=focus, quick=quick):
        return m.main()


def manifests(folder):
    for base in (folder / "출발", folder):
        files = list(base.glob("비교_*/비교실행.json"))
        if len(files) == 1:
            yield files[0], json.loads(files[0].read_text(encoding="utf-8"))


def winner(m, folder, config):
    entries = list(manifests(folder))
    if len({data["input_digest"] for _, data in entries}) != 1:
        raise ValueError("출발 시간표와 탐색 결과의 입력이 다릅니다.")
    choices = [data["winners"][0] for _, data in entries if data["winners"]]
    best = min(choices, key=lambda row: m.policy_rank(row["metrics"], row["mode"], config))
    if len(entries) > 1:
        for path, data in entries:
            data["winners"] = [row for row in data["winners"] if row["id"] == best["id"]]
            temp = path.with_suffix(".tmp")
            temp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            disk.swap(temp, path)
    return best


def together(E, make, indexes):
    """이동 후보 여럿을 동시에 만든다(W-175). 후보마다 풀이 한도와 일꾼 하나, 난수는 차례로 만들 때와 같다.

    모델을 만드는 동안은 엔진의 전역 설정을 쓰므로 한 번에 하나씩만 하고, 푸는 동안에만 자리를 내준다.
    """
    lock, solve = threading.Lock(), E.solve_with_stop

    def solving(*args):
        lock.release()
        try:
            return solve(*args)
        finally:
            lock.acquire()

    def one(index):
        with lock:
            return make(index)

    E.solve_with_stop = solving
    try:
        with ThreadPoolExecutor(len(indexes)) as pool:
            return dict(zip(indexes, pool.map(one, indexes)))
    finally:
        E.solve_with_stop = solve


@contextmanager
def movement_search(m, candidates, state, publish, *, workers=1, total=None):
    """웹에서 지정한 회차 수만 반영하고 이동 후보 생성 결과를 집계한다. total: 이번 탐색이 만들 후보 수(단계별 탐색이면 비움)."""
    generate, staged = m.solve_movement_candidate, m.staged_config
    known, made = dict(total=total), {}

    def settings(book):
        cfg = staged(book)
        # 단계별 탐색은 --candidate-count 대신 rounds를 읽는다.
        cfg = dict(cfg, rounds=candidates) if candidates else cfg
        known["total"] = total or cfg["rounds"]
        return cfg

    def counted(*args, **kwargs):
        result = generate(*args, **kwargs)
        state["generated"] += int(result["status"] in ("FEASIBLE", "OPTIMAL"))
        publish()
        return result

    def movement(*args, **kwargs):
        if len(args) != 7 or kwargs:            # 엔진의 후보 만들기가 아니면 그대로
            return counted(*args, **kwargs)
        d, plan, puzzles, cfg, previous, excluded, index = args
        if index not in made:
            made.clear()
            if index == 0:
                known["end"] = (known["total"] or 0) - len(excluded)          # 준비된 배치가 있으면 그만큼 덜 만든다
            batch = range(index, index + max(1, min(workers, known.get("end", 0) - index)))
            if len(batch) == 1:
                return counted(*args)
            before = list(excluded)
            made.update(together(m.backend(), lambda i: counted(d, plan, puzzles, cfg, previous, before, i), batch))
        result = made.pop(index)
        if result.get("placement") in excluded:     # 앞 후보와 똑같으면 원래 방식으로 다른 것을 찾는다
            state["generated"] -= 1
            return counted(*args)
        return result

    m.solve_movement_candidate, m.staged_config = movement, settings
    try:
        yield
    finally:
        m.solve_movement_candidate, m.staged_config = generate, staged


def restore(original, E, model, x, meta, puzzles, slots, mode, seed, stop, seen):
    """계산 도중 본 시간표를 그대로 고정해 원본의 필수 조건 확인을 거친 결과로 만든다. 통과하지 못하면 None."""
    fixed = model.Clone()
    for key, value in seen.items():
        fixed.Add(x[key] == value)
    try:
        return original(E, fixed, x, meta, puzzles, slots, 5.0, mode, seed, stop, seen)[0]
    except RuntimeError:
        return None


@contextmanager
def observe(m, folder, config, workers=1, candidates=None, *, focus=False, quick=False):
    """원본이 검증한 완성 해에서만 같은 기준의 개선 기록을 갱신한다."""
    path = Path(folder) / "편성진행.json"
    start = time.monotonic()
    original, measure = m.optimize_policy, m.policy_metrics
    load, write = getattr(m, "policy_active_input", None), getattr(m, "write_policy_candidate", None)
    source, chosen, seen = {}, {}, {}
    modes = list(SCORES) if config["mode"] == "compare" else [config["mode"]]
    budget = config["total_seconds"] * (len(modes) if config["budget_mode"] == "per_mode" else 1)
    state = dict(start=time.time(), budget=budget, trends={}, trial=0, workers=workers, generated=0, compare=len(modes) > 1,
                 rules=timetable_penalty.RULES)
    cpu_start = time.process_time()
    lock = threading.Lock()
    stopped = threading.Event()

    def publish():
        with lock:
            elapsed = time.monotonic() - start
            state["cpu"] = round((time.process_time() - cpu_start) / max(0.1, elapsed), 2)
            write_state()

    def monitor():
        while not stopped.wait(3):
            publish()

    def write_state():
        try:
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(state), encoding="utf-8")
            disk.swap(tmp, path)
        except OSError:
            pass  # 진행 표시의 쓰기 실패가 편성을 중단시키지 않게 한다.

    def measured(*args, **kwargs):
        result = measure(*args, **kwargs)
        try:
            result = dict(result, lunch3=lunch_runs(*args))
        except (KeyError, TypeError, AttributeError):
            pass  # 안내용 건수를 세지 못해도 편성은 계속한다. 건수만 생략된다.
        mode = state["mode"]
        score = int(result[SCORES[mode]])
        points = state["trends"].setdefault(mode, [])
        if not points or score < points[-1][1]:
            points.append([round(time.monotonic() - start, 1), score])
            publish()
        if not focus and score < seen.get("score", score + 1):
            _engine, _meta, solver, _puzzles, x, _slots = args
            seen.update(score=score, at={key: int(solver.Value(var)) for key, var in x.items()})
        return result

    def first_table(E, model, x, meta, puzzles, slots, seconds, mode, seed, stop, _initial=None, on_seed=None):
        """첫 완성 시간표를 모든 코어로 찾고, 찾는 즉시 멈춘다. (결과, 기록, 걸린 초)"""
        at, found, solve = time.monotonic(), threading.Event(), m.policy_solve_with_stop

        def wide(solver, model, requested, callback):
            solver.parameters.num_search_workers = max(1, int(workers))
            on_solution = callback.on_solution_callback

            def hit():
                on_solution()
                found.set()                     # 점수를 줄이는 단계에서 처음 나와도 곧바로 멈춘다

            callback.on_solution_callback = hit
            try:
                return solve(solver, model, requested, callback)
            finally:
                callback.on_solution_callback = on_solution

        def ready(assignment):
            found.set()
            if on_seed:
                on_seed(assignment)

        m.policy_solve_with_stop = wide
        try:
            best, steps = original(E, model, x, meta, puzzles, slots, seconds * START_SHARE, mode, seed, lambda: stop() or found.is_set(), None, ready)
        finally:
            m.policy_solve_with_stop = solve
        return best, steps, time.monotonic() - at

    def failed(error):
        print(f"[실행오류] 개선 중 오류: {type(error).__name__}: {error} · 찾아 둔 시간표에서 이어 갑니다.", flush=True)
        return dict(stage="개선 오류", status="ERROR", seconds=0, seed=0, workers=0, bound=None, objective=None, why=type(error).__name__)

    def improve(E, model, x, meta, puzzles, slots, seconds, mode, view, args, kwargs):
        """있는 시간표에서 이어서 개선한다. 이동수업 자리도 함께 옮긴다."""
        if source.get("plan") and source["plan"]["units"] and seconds >= timetable_swap.MIN_SECONDS and args[2]:
            best, steps, used = timetable_swap.optimize(original, m, E, dict(source), model, x, meta, puzzles, slots, seconds, mode,
                                                        *args[:3], args[3] if len(args) > 3 else None, lambda *now: view.__setitem__(slice(None), now))
            if best:
                chosen.update(result=best, state=used)
                return best, steps
        return timetable_repair.optimize(original, E, model, x, meta, puzzles, slots, seconds, mode, *args, **kwargs)

    def optimize(E, model, x, meta, puzzles, slots, seconds, mode, *args, **kwargs):
        state["mode"] = mode
        state["trial"] += 1
        publish()
        # 긴 개선 단계에서도 엔진 자체의 독립 대조를 통과한 해만 표본으로 남긴다.
        solve = m.policy_solve_with_stop
        last = 0.0
        seen.clear()                            # 이동 배치마다 따로 기억한다
        view = [meta, puzzles, x, slots]        # 블록 교환으로 이동 배치가 바뀌면 표본도 새 모델을 본다

        def watching(solver, model, requested, callback=None):
            if callback is None:
                return solve(solver, model, requested, callback)
            on_solution = callback.on_solution_callback

            def sample():
                nonlocal last
                on_solution()
                now = time.monotonic()
                if now - last >= 2:
                    last = now
                    try:
                        measured(E, view[0], callback, *view[1:])
                    except (RuntimeError, ValueError, TypeError, AttributeError):
                        # 중간 표본만 생략. 단계 종료 시 원본 검증은 그대로 실행한다.
                        pass

            callback.on_solution_callback = sample
            try:
                return solve(solver, model, requested, callback)
            finally:
                callback.on_solution_callback = on_solution

        m.policy_solve_with_stop = watching
        try:
            if quick and not args[2]:
                begun, steps, spent = first_table(E, model, x, meta, puzzles, slots, seconds, mode, *args)
                if not begun or args[1]():
                    return begun, steps
                args, base = (*args[:2], begun["assignment"], *args[3:]), source.get("placement")
                seconds = max(0.1, seconds - spent)
                at, spare = time.monotonic(), None
                try:
                    best, more = improve(E, model, x, meta, puzzles, slots, seconds, mode, view, args, kwargs)
                except Exception as error:      # 개선이 오류로 끝나도 찾아 둔 시간표는 잃지 않는다
                    best, more, spare = None, [failed(error)], dict(source)
                if spare:
                    chosen.clear()
                    view[:] = [meta, puzzles, x, slots]
                    try:                        # 이동수업은 처음 자리에 두고 남은 시간 동안 일반수업만 고친다
                        load(E, spare["d"], spare["plan"], base, spare["args"])
                        best, rest = timetable_repair.optimize(original, E, model, x, meta, puzzles, slots,
                                                               max(0.1, seconds - (time.monotonic() - at)), mode, *args, **kwargs)
                        more += rest
                    except Exception as error:
                        best, more = None, more + [failed(error)]
                if not best or begun["key"] < best["key"]:
                    chosen.clear()
                    return begun, steps + more
                best["last_improvement"] = (best.get("last_improvement") or 0) + spent
                return best, steps + more
            if focus and mode in timetable_repair.MODES and config["adoption"] == "policy":
                return improve(E, model, x, meta, puzzles, slots, seconds, mode, view, args, kwargs)
            got = original(E, model, x, meta, puzzles, slots, seconds, mode, *args, **kwargs)
            if not seen or config.get("adoption") != "policy":
                return got
            best, steps = got
            # 솔버의 마지막 해가 도중에 본 해보다 실제 점수가 나쁠 때가 있다. 화면에 보인 최고 점수의 시간표를 저장한다(W-142).
            if best and seen["score"] < best["metrics"][SCORES[mode]]:
                m.policy_solve_with_stop = solve
                sure = restore(original, E, model, x, meta, puzzles, slots, mode, args[0], lambda: False, seen["at"])
                if sure and sure["key"] < best["key"]:
                    best.update({k: sure[k] for k in ("solver", "metrics", "key", "assignment")})
            return best, steps
        finally:
            m.policy_solve_with_stop = solve

    def loaded(E, d, plan, placement, args):
        got = load(E, d, plan, placement, args)
        source.update(d=d, plan=plan, placement=placement, args=args, active=got[0])
        return got

    def written(E, d, puzzles, x, result, meta, *rest):
        if chosen.get("result") is result:      # 이동 배치가 바뀐 결과는 그 배치의 입력과 모델로 저장한다
            now = chosen["state"]
            d = load(E, source["d"], source["plan"], now["placement"], source["args"])[0]
            puzzles, x, meta = now["puzzles"], now["x"], now["meta"]
        return write(E, d, puzzles, x, result, meta, *rest)

    publish()
    thread = threading.Thread(target=monitor, daemon=True)
    thread.start()
    m.optimize_policy, m.policy_metrics = optimize, measured
    if focus and load and write:
        m.policy_active_input, m.write_policy_candidate = loaded, written
    try:
        same = config["mode"] == "compare" and config.get("compare_scope") == "same"
        total = 1 if same else (candidates or config["candidates"]) if config.get("search") == "screen" else None
        with movement_search(m, candidates, state, publish, workers=workers, total=total):
            yield
    finally:
        stopped.set()
        thread.join()
        m.optimize_policy, m.policy_metrics = original, measure
        if focus and load and write:
            m.policy_active_input, m.write_policy_candidate = load, write
        state["end"] = time.time()
        publish()


def progress(folder):
    try:
        raw = json.loads((Path(folder) / "편성진행.json").read_text(encoding="utf-8"))
        trends = {}
        for mode in SCORES:
            points = raw["trends"].get(mode, [])
            if points:
                trends[mode] = [[float(t), int(v)] for t, v in points[:1] + points[1:][-59:]]
        result = dict(start=float(raw["start"]), budget=int(raw["budget"]), end=float(raw.get("end", 0)),
                    trial=int(raw["trial"]), mode=raw.get("mode") if raw.get("mode") in SCORES else None,
                    trends=trends, compare=bool(raw.get("compare")), rules=int(raw.get("rules", 1)))
        if "workers" in raw:
            result.update(workers=int(raw["workers"]), generated=int(raw["generated"]), cpu=float(raw["cpu"]))
        return result
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def candidates(folder):
    """현재 작업의 편성 폴더만 조회한다. 복원된 과거 비교 기록과 구분한다."""
    public = (Path(folder) / "편성").resolve()
    private = public.parent.parent / "미확정편성"
    base = private if private.is_dir() else public
    try:
        entries = list(manifests(base))
    except (OSError, ValueError):
        return []
    rows = []
    for file, manifest in entries:
        for rec in manifest.get("attempts", []):
            if not rec.get("path") or rec.get("mode") not in SCORES:
                continue
            path = Path(rec["path"]).resolve()
            # 편성 중 기록한 경로는 학생 검증 뒤 비공개 폴더로 옮긴 위치에서 읽는다.
            if base == private and public in path.parents:
                path = (private / path.relative_to(public)).resolve()
            if file.parent not in path.parents or path.suffix != ".xlsx" or not path.is_file():
                continue
            rows.append(dict(index=len(rows), mode=rec["mode"], seconds=round(rec["seconds"], 1),
                             recommended=any(w["id"] == rec["id"] for w in manifest.get("winners", [])),
                             heavy=redact.heavy_counts(dict(heavy=rec.get("metrics"))),
                             path=path, digest=manifest["input_digest"], identity=rec["id"]))
    return rows


def public_candidates(folder):
    return [{k: row[k] for k in ("index", "mode", "seconds", "recommended", "heavy")} for row in candidates(folder)]


def candidate(folder, index):
    rows = candidates(folder)
    if type(index) is not int or not 0 <= index < len(rows):
        raise ValueError("해당 작업에서 저장된 후보를 찾을 수 없습니다.")
    return rows[index]


def adopt(m, annual, semester, row, reason):
    term = annual["terms"][str(semester)]
    table, subjects = m.decode_books(term)
    path = str(row["path"])
    book = m.load_workbook(path, read_only=True)
    try:
        identity = m.read_json_sheet(book, "편성후보정보", {})
    finally:
        book.close()
    if not reason.strip() or len(reason) > 200:
        raise ValueError("채택 사유를 1~200자로 입력하세요.")
    if (identity.get("id") != row["identity"] or identity.get("input_digest") != row["digest"]
            or row["digest"] != m.policy_input_digest(table, subjects)):
        raise ValueError("후보의 입력과 작업안이 다릅니다. 원래 편성 결과에서 다시 선택하세요.")
    audit = m.student_timetable_audit(term, path, table, subjects)
    if audit.get("issues"):
        raise ValueError("학생 시간표 검증 오류가 있어 이 후보를 채택할 수 없습니다.")
    term["result"] = path
    term["result_unconfirmed"] = False
    term["result_unconfirmed_count"] = 0
    term["result_signature"] = term["adopted_work_signature"] = m.work_signature(term, table, subjects)
    term["adopted_candidate"] = dict(identity, reason=reason.strip(), adopted_at=time.strftime("%Y-%m-%d %H:%M:%S"))
    term["metrics"] = m.result_metrics(path, term["roster"], term["settings"])


def detail(job, full):
    """작업 목록에 더하는 진행 상황."""
    run, results = progress(job.folder), job.folder / "결과"
    if job.state == jobs.RUNNING and run is not None:
        run["saved"] = len(candidates(results))
    return {"run": run, "options": public_candidates(results)} if full else {"run": run}
