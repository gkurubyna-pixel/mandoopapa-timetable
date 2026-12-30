"""W-101: 현행 웹 sum · Repair-Sum · E2를 같은 원본·시드·시간축으로 비교한다(T-023 1~3항). 운영 코드는 바꾸지 않는다.

W-095 측정과 다른 점
- 원본 점수는 저장된 시간표를 그대로 복원한 첫 검증값이다. 초기 풀이로 좋아진 점수와 섞지 않는다.
- 세 방식 모두 시드를 실제로 넣고, 서버 작업과 같은 코어 제한·코어 우선순위를 쓴다(W-095의 현행 웹은 시드를 받지 않았다).
- 시간은 모두 엔진의 예산 시작 시각부터 잰다. 첫 풀이도 예산에 들어간다. 엔진 밖 준비 시간은 따로 적는다.
결과에는 이름·학번을 넣지 않는다.
"""
import argparse
import json
import os
import random
try:
    import resource                      # Windows에는 없다(메모리 기록만 빠진다)
except ImportError:
    resource = None
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from mandu.stem import programs, tasks, worker

from mandu.grapes.timetable import tasks as timetable_tasks, timetable_repair, timetable_runs

from .phase2_variants import build_lunch_day_pair
from .policy_nn import build_neighborhood, count_run_patterns

METHODS = ("web", "repair", "e2")
SEEDS = (101, 202, 303, 404, 505)
STATUS = Path(__file__).resolve().parent / "서버상태.json"     # 공개판에는 서버가 없어 늘 비어 있다


# ------------------------------------------------------------ 방식
def web(solve, engine, model, x, meta, puzzles, slots, budget, seed, stop, initial, on_seed, note):
    return solve(engine, model, x, meta, puzzles, slots, budget, "sum", seed, stop, initial, on_seed)


def repair(solve, engine, model, x, meta, puzzles, slots, budget, seed, stop, initial, on_seed, note):
    """운영의 부분 개선을 그대로 쓰고 목적만 sum으로 바꾼다. 운영 함수는 balance일 때만 부분 개선을 한다."""
    def as_sum(engine, model, x, meta, puzzles, slots, seconds, _mode, *rest):
        return solve(engine, model, x, meta, puzzles, slots, seconds, "sum", *rest)
    return timetable_repair.optimize(as_sum, engine, model, x, meta, puzzles, slots, budget, "balance", seed, stop, initial, on_seed)


def e2_choice(step, gains):
    """W-095 E2의 전환 순서. 전환식은 시도당 3초를 가정한다(실제 소요와 다르며 바꾸지 않았다)."""
    last = gains[-6:]
    if step < 12 or sum(last) / max(1.0, len(last) * 3.0) > 12.0:
        return ("conflict_classes", 1, 1, 3.0) if step % 3 == 2 else ("random_classes", 0, step % 3, 2.2)
    return {0: ("lunch_day_pair", None, None, 5.5), 1: ("day_pair", 2, 2, 5.0), 2: ("lunch_day_pair", None, None, 5.5),
            3: ("day_pair", 2, 2, 5.0), 4: ("random_classes", 0, 2, 3.0)}[step % 5]


def e2(solve, engine, model, x, meta, puzzles, slots, budget, seed, stop, initial, on_seed, note):
    from ortools.sat.python import cp_model
    args = (x, meta, puzzles, slots)
    classes = {p["id"]: (p["grade"], p["class"]) for p in puzzles}
    pool, rng, begin = sorted(set(classes.values())), random.Random(seed), time.monotonic()
    note("start")
    best, records = solve(engine, model, *args, 3.0, "sum", seed, stop, initial, on_seed)
    if not best:
        note("fallback")
        left = budget - (time.monotonic() - begin)
        return (best, records) if stop() or left <= 0 else solve(engine, model, *args, left, "sum", seed, stop, initial, on_seed)
    step, gains = 0, []
    while best["status"] != cp_model.OPTIMAL and not stop():
        left = budget - (time.monotonic() - begin)
        if left <= 0.6:
            break
        name, op, scale, quota = e2_choice(step, gains)
        pins = (build_lunch_day_pair(engine, best, puzzles, slots, rng, meta["policy_W"]["pa"]) if op is None
                else build_neighborhood(op, scale, best, puzzles, slots, classes, pool, step, rng))
        note(name)
        trial = model.Clone()
        for key in pins:
            trial.Add(x[key] == 1)
        elapsed = time.monotonic() - begin
        result, rows = solve(engine, trial, *args, min(quota, budget - elapsed), "sum", seed + 17 * step + 5, stop, best["assignment"])
        records.extend(rows)
        better = bool(result and result["key"] < best["key"])
        gains.append(best["key"][0] - result["key"][0] if better else 0)
        if better:
            result["status"] = cp_model.FEASIBLE          # 부분 문제의 최적성을 전체 증명으로 쓰지 않는다
            result["solver"].bound = None
            result["last_improvement"] += elapsed
            best = result
        step += 1
    best["seconds"], best["stages"] = time.monotonic() - begin, records
    if best["status"] != cp_model.OPTIMAL:
        best["end_reason"] = "사용자 중단" if stop() and time.monotonic() - begin < budget - 0.6 else "제한시간 종료"
    return best, records


RUN = {"web": web, "repair": repair, "e2": e2}


# ------------------------------------------------------------ 집계(가상 자료로 시험하는 순수 함수)
def first_hit(points, target):
    return None if target is None else next((t for t, score in points if score <= target), None)


def at(points, limit):
    return min((score for t, score in points if t <= limit), default=None)


def summarize_trials(trials):
    """시도 기록 → 연산별 호출·성공·초·개선점. 합계는 시도 기록과 늘 같다."""
    out = {}
    for row in trials:
        cell = out.setdefault(row["op"], dict(calls=0, wins=0, secs=0.0, gain=0))
        cell["calls"] += 1
        cell["wins"] += row["gain"] > 0
        cell["secs"] = round(cell["secs"] + row["secs"], 3)
        cell["gain"] += row["gain"]
    return out


def problems(row, source):
    """합격 전제: 하나라도 있으면 그 회차는 채택 근거가 되지 않는다."""
    if row.get("error"):
        return [row["error"]]
    out = []
    if not row["restored"] or row["source_total"] != source["total"]:
        out.append("원본 복원 불일치")
    if not row["moves_kept"]:
        out.append("이동 배치 변경")
    if not row["saved_match"]:
        out.append("저장본과 최선 해 불일치")
    if row["worst"] > source["worst"]:
        out.append("개인 최대 악화")
    if row["run4"]:
        out.append(f"4연강 {row['run4']}건")
    if row["day6"]:
        out.append(f"하루 6시간 이상 {row['day6']}건")
    return out


def judge(rows, sources, candidate="e2", controls=("web", "repair"), seeds=SEEDS):
    """입력·대조군별 쌍 비교. 5쌍 중 4승 이상이고 쌍별 개선 중앙값이 대조군 사분위 범위(포함 방식)를 넘어야 후보다."""
    out = []
    for name, source in sources.items():
        cell = {(r["method"], r["seed"]): r for r in rows if r["dataset"] == name}
        good = {k: r for k, r in cell.items() if not r.get("error")}
        bad = {f"{candidate}/{s}": problems(cell[candidate, s], source) if (candidate, s) in cell else ["누락"] for s in seeds}
        bad = {k: v for k, v in bad.items() if v}
        for control in controls:
            pairs = [(good[control, s]["total"], good[candidate, s]["total"]) for s in seeds if (control, s) in good and (candidate, s) in good]
            row = dict(dataset=name, control=control, pairs=len(pairs), wins=sum(b < a for a, b in pairs), ties=sum(a == b for a, b in pairs),
                       gain_median=None, control_iqr=None, blocked=bad)
            if len(pairs) >= 2:
                q = statistics.quantiles([a for a, _b in pairs], n=4, method="inclusive")
                row.update(gain_median=statistics.median(a - b for a, b in pairs), control_iqr=q[2] - q[0])
            row["passed"] = bool(len(pairs) == len(seeds) and row["wins"] >= 4 and row["gain_median"] > row["control_iqr"] and not bad)
            out.append(row)
    return out


def schedule(datasets, seeds=SEEDS, methods=METHODS):
    """시드와 입력마다 시작 방식을 돌려 가며 순서 효과를 나눈다."""
    return [(name, seed, methods[(i + j + k) % len(methods)]) for i, seed in enumerate(seeds) for j, name in enumerate(datasets) for k in range(len(methods))]


# ------------------------------------------------------------ 한 회차
def run_once(method, source, semester, seed, seconds, workers=8, target=None, stop_after=None):
    """method='restore'면 원본을 복원해 채점만 한다. 이동 배치·저장본 대조는 엔진이 쓰는 읽기 함수로 파일에서 다시 한다."""
    m = programs.load("timetable")
    E = m.backend()
    wall, cpu = time.monotonic(), time.process_time()
    points, trials, seen, state = [], [], {}, dict(op=method)
    clock0 = [None]                                           # 엔진 예산 시작
    solve0, metrics0, place0, hint0, engine0 = m.optimize_policy, m.policy_metrics, m.policy_start_placement, E.timetable_hint, m.policy_engine_main

    def now():
        return round(time.monotonic() - clock0[0], 2)

    def engine_main(*a, **k):
        clock0[0] = time.monotonic()
        return engine0(*a, **k)

    def metrics(*a, **k):
        got = metrics0(*a, **k)
        seen.setdefault("source", got)
        score = int(got["total"])
        if not points or score < points[-1][1]:
            points.append((now(), score))
        return got

    def place(engine, plan, slots, path=None):
        got = place0(engine, plan, slots, path)
        if path:
            seen["place"] = (engine, plan, slots, got)
        return got

    def hint(path, *a, **k):
        got = hint0(path, *a, **k)
        seen["hint"] = (a, k, got[0])
        return got

    def solve(engine, model, x, meta, puzzles, slots, budget, mode, old, stop, initial=None, on_seed=None):
        full = {p["id"] for p in puzzles} == {pid for (pid, s), v in (initial or {}).items() if v and (pid, s) in x}
        seen.update(restorable=full, budget=round(budget, 2), begin=now(), best=None)
        if method == "restore":
            halt = lambda: stop() or "source" in seen
            best, records = solve0(engine, model, x, meta, puzzles, slots, budget, "sum", seed, halt, initial, on_seed)
        else:
            def measured(eng, mod, xx, me, pz, sl, quota, mo, sd, st, ini=None, on=None):
                before, t0, op = seen["best"], time.monotonic(), state["op"]
                got, rows = solve0(eng, mod, xx, me, pz, sl, quota, mo, sd, st, ini, on)
                after = int(got["metrics"]["total"]) if got else None
                if before is None:                             # 첫 풀이의 개선은 원본 점수부터 센다
                    gain, op = max(0, int(seen["source"]["total"]) - after) if after is not None else 0, "start" if method != "web" else "web"
                    seen["best"] = after
                else:
                    gain = max(0, before - after) if after is not None else 0
                    seen["best"] = before - gain
                if method == "repair" and op == "repair":
                    op = "class_repair" if len(mod.Proto().constraints) > seen["constraints"] else "full"
                trials.append(dict(n=len(trials), op=op, seed=int(sd), at=now(), quota=round(quota, 2), secs=round(time.monotonic() - t0, 3), gain=gain, score=seen["best"]))
                return got, rows
            seen["constraints"] = len(model.Proto().constraints)
            best, records = RUN[method](measured, engine, model, x, meta, puzzles, slots, budget, seed, stop, initial, on_seed, lambda op: state.update(op=op))
        seen["end"] = now()
        if best:
            pa = meta["policy_W"]["pa"]
            seen.update(final={k for k, v in best["assignment"].items() if v}, reason=best["end_reason"], total=int(best["metrics"]["total"]),
                        patterns=count_run_patterns(engine, puzzles, slots, best["assignment"], pa),
                        source_patterns=count_run_patterns(engine, puzzles, slots, initial, pa) if initial else None)
        return best, records

    with tempfile.TemporaryDirectory() as tmp, open(os.devnull, "w") as null, redirect_stdout(null), redirect_stderr(null), \
            patch.object(m, "optimize_policy", solve), patch.object(m, "policy_metrics", metrics), patch.object(m, "policy_start_placement", place), \
            patch.object(E, "timetable_hint", hint), patch.object(m, "policy_engine_main", engine_main):
        folder = Path(tmp) / "작업"
        folder.mkdir()
        ctx = worker.Context(folder)
        path = shutil.copyfile(source, folder / "start.manduy")
        if stop_after:                                        # 엔진이 시작한 뒤 stop_after초에 중지 요청
            def halt():
                while clock0[0] is None:
                    time.sleep(0.1)
                time.sleep(stop_after)
                ctx.stop_file.touch()
            threading.Thread(target=halt, daemon=True).start()
        result = timetable_tasks.timetable_solve(ctx, str(path), int(semester), seconds=int(seconds), cores=int(workers), resume=True, mode="sum")
        manifest = json.loads(next((ctx.out / "편성").glob("비교_*/비교실행.json")).read_text(encoding="utf-8"))
        won = manifest["winners"][0]
        engine, plan, slots, placed = seen["place"]
        extra, kw, _hint = seen["hint"]
        same = lambda keys: sorted((lesson[pid], slot) for pid, slot in keys)     # 같은 반·교사·과목의 묶음은 서로 바뀌어 읽혀도 같은 시간표다
        lesson = {p["id"]: json.dumps([p[k] for k in ("grade", "class", "teacher", "subject")], ensure_ascii=False) for p in extra[1]}
        saved = same(k for k, v in hint0(result["timetable"], *extra, **kw)[0].items() if v)
        moves = place0(engine, plan, slots, result["timetable"])
    got, first = won["metrics"], seen["source"]
    trend = [p for p in points if p[1] >= int(got["total"])]
    if not trend or trend[-1][1] > int(got["total"]):
        trend.append((seen["end"], int(got["total"])))
    return dict(
        method=method, seed=seed, seconds=seconds, workers=workers, target=target,
        source_total=int(first["total"]), source_worst=int(first["max_cost"]), source_patterns=seen["source_patterns"], restored=seen["restorable"],
        start_total=trials[0]["score"] if trials else None,
        total=int(got["total"]), balance=int(got["balance"]), raw_total=int(got["raw_total"]), worst=int(got["max_cost"]), run4=int(got["run4"]), day6=int(got["day6"]),
        patterns=seen["patterns"], units=len(plan["units"]), moves_kept=placed is not None and won["candidate"] == "M0" and moves == placed,
        saved_match=saved == same(seen["final"]) and seen["total"] == int(got["total"]), end_reason=seen["reason"],
        hit_sec=first_hit(trend, target), checkpoints={str(s): at(trend, s) for s in (10, 30, 60, 90, 120) if s <= seconds}, trend=trend,
        trials=trials, ops=summarize_trials(trials), students=result["students"],
        load_sec=seen["begin"], budget=seen["budget"], solve_sec=round(seen["end"] - seen["begin"], 2), wall_sec=round(time.monotonic() - wall, 2),
        cpu_sec=round(time.process_time() - cpu, 1), rss_mb=round((resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else 0) / 2**20))


# ------------------------------------------------------------ 순차 실행
def child(method, info, seed, seconds, workers, stop_after=None):
    cmd = [sys.executable, "-B", "-m", "tests.macro_12h.sum_bench", "one", method, info["path"], str(info["semester"]), str(seed), str(seconds), "--workers", str(workers)]
    cmd += ["--target", str(info["target_total"])] if info.get("target_total") else []
    cmd += ["--stop-after", str(stop_after)] if stop_after else []
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=seconds + 180)
    except subprocess.TimeoutExpired:
        return dict(method=method, seed=seed, error="시간 초과")
    if done.returncode:
        return dict(method=method, seed=seed, error=f"종료 코드 {done.returncode}: {(done.stderr.strip().splitlines() or [''])[-1][:200]}")
    return json.loads(done.stdout.strip().splitlines()[-1])


def busy():
    try:
        return bool(json.loads(STATUS.read_text(encoding="utf-8"))["active"])
    except (OSError, ValueError, KeyError):
        return False


def report(out, sources, seconds):
    rows = [json.loads(line) for line in (out / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
    (out / "판정.json").write_text(json.dumps(judge(rows, sources), ensure_ascii=False, indent=1), encoding="utf-8")
    return rows


def bench(datasets, out, seconds, workers, rest):
    out.mkdir(parents=True, exist_ok=True)
    log, sources = out / "runs.jsonl", {}
    for name, info in datasets.items():
        got = child("restore", info, 1, 30, workers)
        if got.get("error") or not got["restored"]:
            raise SystemExit(f"{name}: 원본을 복원하지 못했습니다. {got.get('error', '')}")
        sources[name] = got
    (out / "원본.json").write_text(json.dumps(sources, ensure_ascii=False, indent=1), encoding="utf-8")
    done = {(r["dataset"], r["seed"], r["method"]) for r in map(json.loads, log.read_text(encoding="utf-8").splitlines())} if log.exists() else set()
    for n, (name, seed, method) in enumerate(schedule(datasets), 1):
        if (name, seed, method) in done:
            continue
        waited = 0
        while busy():                                         # 운영 서버에서 계산 중이면 비켜 준다
            time.sleep(15)
            waited += 15
        time.sleep(rest)
        load = os.getloadavg()[0]
        row = dict(child(method, datasets[name], seed, seconds, workers), order=n, dataset=name, waited=waited, rest=rest,
                   load_before=round(load, 2), live_busy_after=busy(), time=datetime.now().isoformat(timespec="seconds"))
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(n, name, seed, method, row.get("error") or (row["total"], row["hit_sec"], problems(row, sources[name])), flush=True)
        report(out, sources, seconds)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    one = sub.add_parser("one")
    one.add_argument("method", choices=(*METHODS, "restore"))
    one.add_argument("source")
    one.add_argument("semester", type=int)
    one.add_argument("seed", type=int)
    one.add_argument("seconds", type=int)
    one.add_argument("--target", type=int)
    one.add_argument("--stop-after", type=float)
    many = sub.add_parser("bench")
    many.add_argument("datasets", type=Path)
    many.add_argument("out", type=Path)
    many.add_argument("--names", nargs="+", default=["W92_LV1", "W92_LV2"])
    many.add_argument("--seconds", type=int, default=120)
    many.add_argument("--rest", type=float, default=5)
    for p in (one, many):
        p.add_argument("--workers", type=int, default=8)
    ns = ap.parse_args()
    if ns.cmd == "one":
        worker.prefer_performance_cores()
        worker.limit_cores(ns.workers)
        print(json.dumps(run_once(ns.method, ns.source, ns.semester, ns.seed, ns.seconds, ns.workers, ns.target, ns.stop_after), ensure_ascii=False))
    else:
        everything = json.loads(ns.datasets.read_text(encoding="utf-8"))
        bench({k: everything[k] for k in ns.names}, ns.out, ns.seconds, ns.workers, ns.rest)
