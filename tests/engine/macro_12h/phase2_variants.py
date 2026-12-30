"""W-095 Phase 2 high-efficiency variants derived from Phase 1 (38 runs, 2,933 trials).

Key Phase 1 findings encoded here:
- `full` (10-15s all-class open) spent 2,899s for only 622 pts (0.21 pts/s) -> eliminated.
- `day_pair` had 38.4% success rate (highest by far) -> promoted & enhanced with `lunch_day_pair`.
- `random_classes` had 206.2 pts/s -> used for rapid early descent.
- `teacher_cluster` had only 9.3 pts/s -> replaced by `lunch_day_pair` in v2.
"""
import argparse
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
import json
import math
import os
from pathlib import Path
import random
try:
    import resource                      # Windows에는 없다(메모리 기록만 빠진다)
except ImportError:
    resource = None
import shutil
import tempfile
from time import monotonic as clock, process_time
from unittest.mock import patch

from ortools.sat.python import cp_model

from mandu.stem import programs, tasks

from mandu.grapes.timetable import tasks as timetable_tasks
from mandu.stem.worker import Context
from .policy_nn import (
    ACTIONS,
    PROFILES,
    ContextualPolicyNN,
    build_neighborhood,
    count_run_patterns,
    make_state,
)

CHECKPOINT_SECS = (30, 60, 120, 180, 300, 600)
V2_OPERATORS = ("random_classes", "conflict_classes", "day_pair", "lunch_day_pair")

# Phase 1 winning genome (NN_deep_day)
NN_DEEP_DAY = {
    "name": "NN_deep_day",
    "lr": 0.08,
    "ucb_c": 0.55,
    "decay": 0.92,
    "stall_limit": 8,
    "full_quota": 8.0,
    "quota_scale": 1.25,
    "op_bias": [-0.05, 0.05, 0.35, 0.25],
}

NN_V2_GENOME = {
    "name": "NN_v2_LunchDay",
    "lr": 0.08,
    "ucb_c": 0.50,
    "decay": 0.93,
    "stall_limit": 999,  # No full-class open
    "full_quota": 8.0,
    "quota_scale": 1.15,
    "op_bias": [0.10, 0.05, 0.35, 0.35],
}


def build_lunch_day_pair(E, best, puzzles, slots, rng, lunch_after=4):
    """Target a teacher with 3-in-a-row or lunch-crossing (3-4-5 / 4-5-6) runs;
    open their worst offending day paired with their lightest day across all classes."""
    at = {s["slot_id"]: (s["day"], s["period"]) for s in slots}
    days = list(dict.fromkeys(s["day"] for s in slots))
    active = [k for k, v in best["assignment"].items() if v]
    bypid = {p["id"]: p for p in puzzles}
    costs = best["metrics"]["teachers"]

    occupied = {}
    for (t, s), details in E.TEACHER_FIXED_DETAILS.items():
        if any(d.get("source") in ("반별 이동수업", "이동수업 전체 교사", "회의") for d in details):
            occupied.setdefault(t, set()).add(at[s])
    for pid, s in active:
        if pid in bypid:
            occupied.setdefault(bypid[pid]["teacher"], set()).add(at[s])

    # Score each (teacher, day) by severe/lunch/3-in-a-row burden
    candidates = []
    for t, occ in occupied.items():
        day_loads = {d: sorted(p for d2, p in occ if d2 == d) for d in days}
        for d, ps in day_loads.items():
            pset = set(ps)
            bad = 0
            if {3, 4, 5}.issubset(pset):
                bad += 4
            if {4, 5, 6}.issubset(pset):
                bad += 4
            if len(ps) >= 5:
                bad += 2
            # standard 3+ run
            run = 0
            prev = -2
            for p in ps:
                if p != prev + 1 or prev == lunch_after:
                    if run >= 3:
                        bad += 3
                    run = 1
                else:
                    run += 1
                prev = p
            if run >= 3:
                bad += 3
            if bad > 0:
                lightest = min(
                    [d2 for d2 in days if d2 != d],
                    key=lambda d2: (len(day_loads[d2]), rng.random()),
                )
                candidates.append((bad, costs.get(t, {}).get("cost", 0), d, lightest))

    if candidates:
        candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
        _, _, a, b = rng.choice(candidates[:min(8, len(candidates))])
    else:
        # Fallback to high-cost teacher's heaviest + lightest day
        top = sorted(occupied.keys(), key=lambda t: -costs.get(t, {}).get("cost", 0))
        t = rng.choice(top[:max(3, min(8, len(top)))])
        day_loads = {d: sum(1 for d2, _ in occupied[t] if d2 == d) for d in days}
        a = max(days, key=lambda d: day_loads[d])
        b = min([d for d in days if d != a], key=lambda d: (day_loads[d], rng.random()))

    day_of = {s["slot_id"]: s["day"] for s in slots}
    return [(p, s) for p, s in active if day_of[s] not in (a, b)]


def _time_to_target(points, target):
    if target is None:
        return None
    for t, sc in points:
        if sc <= target:
            return round(t, 2)
    return None


def combine_restarts(r1, r2, half, seconds):
    """두 실행 중 나은 쪽을 채택하되 비용은 둘 다 센다(W-101 보정. W-095 기록의 op_stats는 채택한 쪽만 담고 있다)."""
    pair = (r1, r2)
    adopted = min((0, 1), key=lambda i: (pair[i]["run4"] + pair[i]["day6"], pair[i]["total"], i))
    ttt = r1["ttt_sec"]
    if ttt is None and r2["ttt_sec"] is not None:
        ttt = round(half + r2["ttt_sec"], 2)
    cost = Counter()
    for r in pair:
        cost.update(r["op_stats"])
    out = dict(pair[adopted])
    out.update(
        variant="E5_Restart_5m2", seconds=seconds, ttt_sec=ttt, hit_target=bool(r1["hit_target"] or r2["hit_target"]),
        elapsed_sec=round(r1["elapsed_sec"] + r2["elapsed_sec"], 2), cpu_sec=round(r1["cpu_sec"] + r2["cpu_sec"], 2),
        restart_totals=[r1["total"], r2["total"]], adopted_restart=adopted + 1,
        op_stats_adopted=dict(pair[adopted]["op_stats"]), op_stats={k: round(v, 2) if isinstance(v, float) else v for k, v in cost.items()},
        restarts=[{k: r[k] for k in ("seed", "seconds", "start_total", "total", "run4", "day6", "ttt_sec", "elapsed_sec", "op_stats")} | {"restart": i}
                  for i, r in enumerate(pair, 1)])
    return out


def run_phase2_once(variant, source, semester, seed, seconds, workers=8,
                    target_score=None, trials_log=None):
    """Run one isolated Phase 2 high-efficiency trial in mode='sum'."""
    if variant == "E5_Restart_5m2":
        half = max(10, seconds // 2)
        r1 = run_phase2_once("E4_NN_v2_LunchDay", source, semester, seed, half,
                             workers, target_score, trials_log)
        r2 = run_phase2_once("E4_NN_v2_LunchDay", source, semester, seed + 503, seconds - half,
                             workers, target_score, trials_log)
        return combine_restarts(r1, r2, half, seconds)

    start_wall = clock()
    cpu_start = process_time()
    m = programs.load("timetable")
    points = []
    clean_first_time = None
    op_stats = Counter()
    start_patterns = {}
    final_patterns = {}
    orig_opt_policy = m.optimize_policy

    def wrapped_opt_policy(engine, model, x, meta, puzzles, slots, budget, mode, old_seed,
                           stop, initial=None, on_seed=None):
        nonlocal clean_first_time, start_patterns, final_patterns
        classes = {p["id"]: (p["grade"], p["class"]) for p in puzzles}
        pool = sorted(set(classes.values()))
        args = (x, meta, puzzles, slots)
        rng = random.Random(seed)
        begin = clock()
        lunch_after = meta["policy_W"]["pa"]

        best, records = orig_opt_policy(engine, model, *args, 3.0, mode, seed, stop, initial, on_seed)
        if not best:
            left = max(1.0, budget - (clock() - begin))
            return orig_opt_policy(engine, model, *args, left, mode, seed, stop, initial, on_seed)

        cur_score = int(best["metrics"]["total"])
        start_total = cur_score
        points.append((0.0, cur_score))
        cur_pat = count_run_patterns(engine, puzzles, slots, best["assignment"], lunch_after)
        start_patterns = dict(cur_pat)
        if cur_pat["run4"] == 0 and cur_pat["day6"] == 0:
            clean_first_time = 0.0

        policy = None
        genome = None
        if variant == "E1_NN_no_full":
            genome = NN_DEEP_DAY
            policy = ContextualPolicyNN(genome, seed=seed)
        elif variant == "E4_NN_v2_LunchDay":
            genome = NN_V2_GENOME
            policy = ContextualPolicyNN(genome, seed=seed)

        misses = 0
        index = 0
        step = 0
        recent_gains = []
        trial_rows = []

        while best["status"] != cp_model.OPTIMAL and not stop():
            now = clock()
            elapsed = now - begin
            if elapsed >= budget - 0.6:
                break

            state = None
            action = None
            op_name = "random_classes"
            scale_mode = 1

            if variant == "E1_NN_no_full":
                if misses >= genome["stall_limit"]:
                    # Replace wasteful full-class open with deep 8s day_pair!
                    op_name = "day_pair_deep"
                    pins = build_neighborhood(2, 2, best, puzzles, slots, classes, pool, index, rng)
                    quota = min(8.0, budget - elapsed)
                    misses = 0
                else:
                    state = make_state(cur_score, start_total, cur_pat, misses, elapsed, budget)
                    action = policy.select(state, step)
                    op_idx, prof_idx = ACTIONS[action]
                    _, base_q, scale_mode = PROFILES[prof_idx]
                    op_name = ("random_classes", "conflict_classes", "day_pair", "teacher_cluster")[op_idx]
                    pins = build_neighborhood(op_idx, scale_mode, best, puzzles, slots, classes, pool, index, rng)
                    quota = min(max(1.5, base_q * genome["quota_scale"]), budget - elapsed)

            elif variant == "E2_FastDay_Hybrid":
                # Phase A (fast drop): random/conflict when recent gain rate > 12 pts/s;
                # Phase B (precision endgame): day_pair + lunch_day_pair
                recent_rate = sum(recent_gains[-6:]) / max(1.0, len(recent_gains[-6:]) * 3.0)
                if step < 12 or recent_rate > 12.0:
                    if step % 3 == 2:
                        op_name = "conflict_classes"
                        pins = build_neighborhood(1, 1, best, puzzles, slots, classes, pool, index, rng)
                        quota = min(3.0, budget - elapsed)
                    else:
                        op_name = "random_classes"
                        pins = build_neighborhood(0, step % 3, best, puzzles, slots, classes, pool, index, rng)
                        quota = min(2.2, budget - elapsed)
                else:
                    pick = step % 5
                    if pick in (0, 2):
                        op_name = "lunch_day_pair"
                        pins = build_lunch_day_pair(engine, best, puzzles, slots, rng, lunch_after)
                        quota = min(5.5, budget - elapsed)
                    elif pick in (1, 3):
                        op_name = "day_pair"
                        pins = build_neighborhood(2, 2, best, puzzles, slots, classes, pool, index, rng)
                        quota = min(5.0, budget - elapsed)
                    else:
                        op_name = "random_classes"
                        pins = build_neighborhood(0, 2, best, puzzles, slots, classes, pool, index, rng)
                        quota = min(3.0, budget - elapsed)

            elif variant == "E3_DayPair_Focus":
                # Minimalist 2-operator engine: random_classes + day_pair only (no full!)
                if step % 3 == 0:
                    op_name = "random_classes"
                    pins = build_neighborhood(0, (step // 3) % 3, best, puzzles, slots, classes, pool, index, rng)
                    quota = min(2.5, budget - elapsed)
                else:
                    op_name = "day_pair"
                    pins = build_neighborhood(2, 2, best, puzzles, slots, classes, pool, index, rng)
                    quota = min(4.5 if misses < 6 else 7.0, budget - elapsed)

            else:  # E4_NN_v2_LunchDay
                state = make_state(cur_score, start_total, cur_pat, misses, elapsed, budget)
                action = policy.select(state, step)
                op_idx, prof_idx = ACTIONS[action]
                _, base_q, scale_mode = PROFILES[prof_idx]
                op_name = V2_OPERATORS[op_idx]
                if op_idx == 3:
                    pins = build_lunch_day_pair(engine, best, puzzles, slots, rng, lunch_after)
                else:
                    pins = build_neighborhood(op_idx, scale_mode, best, puzzles, slots, classes, pool, index, rng)
                quota = min(max(1.5, base_q * genome["quota_scale"]), budget - elapsed)

            if quota < 0.2 or stop():
                break

            t0 = clock()
            sub = model.Clone()
            for key in pins:
                sub.Add(x[key] == 1)
            result, rows = orig_opt_policy(engine, sub, *args, quota, mode, seed + 17 * index + 5,
                                           stop, best["assignment"])
            dt = max(0.05, clock() - t0)
            records.extend(rows)
            index += 1

            new_score = int(result["metrics"]["total"]) if result else cur_score
            gain = max(0, cur_score - new_score)
            improved = bool(result and result["key"] < best["key"])
            recent_gains.append(gain)

            op_stats[f"calls_{op_name}"] += 1
            op_stats[f"secs_{op_name}"] += dt
            if improved:
                op_stats[f"wins_{op_name}"] += 1
                op_stats[f"gain_{op_name}"] += gain

            if improved:
                result["status"] = cp_model.FEASIBLE
                result["solver"].bound = None
                result["last_improvement"] += clock() - begin
                best = result
                new_pat = count_run_patterns(engine, puzzles, slots, best["assignment"], lunch_after)
                run3_drop = max(0, cur_pat["run3"] - new_pat["run3"])
                lunch_drop = max(0, cur_pat["lunch_run3"] - new_pat["lunch_run3"])
                severe_drop = max(0, (cur_pat["run4"] + cur_pat["day6"]) - (new_pat["run4"] + new_pat["day6"]))
                cur_pat = new_pat
                cur_score = new_score
                misses = 0
                t_now = clock() - begin
                points.append((round(t_now, 2), cur_score))
                if clean_first_time is None and cur_pat["run4"] == 0 and cur_pat["day6"] == 0:
                    clean_first_time = round(t_now, 2)
            else:
                run3_drop = lunch_drop = severe_drop = 0
                misses += 1

            if policy is not None and state is not None and action is not None:
                reward = (
                    math.log1p(gain / max(0.5, dt)) / math.log1p(500.0)
                    + 0.15 * run3_drop
                    + 0.40 * lunch_drop
                    + 0.80 * severe_drop
                )
                policy.update(state, action, reward, step)
            if trials_log:
                trial_rows.append({
                    "variant": variant,
                    "seed": seed,
                    "step": step,
                    "elapsed": round(clock() - begin, 2),
                    "op": op_name,
                    "quota": round(quota, 2),
                    "dt": round(dt, 2),
                    "gain": gain,
                    "score": cur_score,
                    "run3": cur_pat["run3"],
                    "lunch_run3": cur_pat["lunch_run3"],
                    "run4": cur_pat["run4"],
                    "day6": cur_pat["day6"],
                })
            step += 1

        final_patterns = dict(cur_pat)
        if trials_log and trial_rows:
            with open(trials_log, "a", encoding="utf-8") as fh:
                for row in trial_rows:
                    fh.write(json.dumps(row, ensure_ascii=False) + "\n")

        best["seconds"] = clock() - begin
        best["stages"] = records
        if best["status"] != cp_model.OPTIMAL:
            best["end_reason"] = "사용자 중단" if stop() else "제한시간 종료"
        return best, records

    with tempfile.TemporaryDirectory() as tmp, open(os.devnull, "w") as null, \
            redirect_stdout(null), redirect_stderr(null), \
            patch.object(m, "optimize_policy", wrapped_opt_policy):
        root = Path(tmp)
        work = root / "work"
        work.mkdir()
        ctx = Context(work)
        path = shutil.copyfile(source, root / "start.manduy")
        timetable_tasks.timetable_solve(ctx, str(path), int(semester), seconds=int(seconds),
                              cores=int(workers), resume=True, mode="sum")
        mf = next((ctx.out / "편성").glob("비교_*/비교실행.json"))
        w = json.loads(mf.read_text(encoding="utf-8"))["winners"][0]
        met = w["metrics"]
        final_total = int(met["total"])
        if not points or final_total < points[-1][1]:
            points.append((round(clock() - start_wall, 2), final_total))

        checkpoints = {
            str(lim): min((sc for t, sc in points if t <= lim), default=None)
            for lim in CHECKPOINT_SECS
            if lim <= seconds + 5
        }
        return {
            "variant": variant,
            "seed": seed,
            "seconds": seconds,
            "workers": workers,
            "start_total": points[0][1] if points else None,
            "total": final_total,
            "raw_total": int(met.get("raw_total", 0)),
            "balance": int(met["balance"]),
            "worst": int(met["max_cost"]),
            "run4": int(met["run4"]),
            "day6": int(met["day6"]),
            "start_patterns": start_patterns,
            "final_patterns": final_patterns,
            "clean_first_sec": clean_first_time,
            "target_score": target_score,
            "ttt_sec": _time_to_target(points, target_score),
            "hit_target": bool(target_score is not None and final_total <= target_score),
            "checkpoints": checkpoints,
            "op_stats": {k: round(v, 2) if isinstance(v, float) else v for k, v in op_stats.items()},
            "cpu_sec": round(process_time() - cpu_start, 2),
            "elapsed_sec": round(clock() - start_wall, 2),
            "rss_mb": round((resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else 0) / (1024 * 1024), 1),
        }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("variant", choices=[
        "E1_NN_no_full", "E2_FastDay_Hybrid", "E3_DayPair_Focus",
        "E4_NN_v2_LunchDay", "E5_Restart_5m2",
    ])
    ap.add_argument("source", type=Path)
    ap.add_argument("semester", type=int)
    ap.add_argument("seed", type=int)
    ap.add_argument("seconds", type=int)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--target", type=int, default=None)
    ap.add_argument("--trials-log", type=str, default=None)
    ns = ap.parse_args()
    out = run_phase2_once(ns.variant, ns.source, ns.semester, ns.seed, ns.seconds,
                          ns.workers, ns.target, ns.trials_log)
    print(json.dumps(out, ensure_ascii=False))
