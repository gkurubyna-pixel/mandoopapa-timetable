"""W-102: 벌점 체계 실험. 운영 코드와 벌점은 바꾸지 않는다.

엔진이 만든 모델(필수 조건)을 그대로 쓰고, 목적만 실험용 벌점표로 바꿔 같은 탐색법으로 푼다.
벌점표마다 점수 단위가 다르므로 비교는 점수가 아니라 실제 건수(4연강, 하루 6시간, 점심 3연강 등)로 한다.
기록에는 이름·과목·학번을 넣지 않는다. 교사는 번호로만 적는다.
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
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter, defaultdict
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from mandu.stem import programs, tasks, worker

from mandu.grapes.timetable import tasks as timetable_tasks

from .sum_bench import busy

FIELDS = ("run4", "run4am", "lunch3", "run3", "day5", "day6", "d0", "d1", "d2", "p1", "over4", "over5", "d45", "same")
# 실험용 벌점표. 단계 항목은 '합계'이며 마지막 단계 뒤는 더 늘지 않는다.
OFF = dict(w4=0, lunch3=0, w3=0, pe=100, day5=0, low_n=[0, 0, 0], low_l=[0, 0, 0], first=[0, 0, 0, 0], over=[0], d45=[0], multi=[0], same=[0, 0, 0, 0],
           block4=0, block6=0, shared=0, k2=0, all=0, cover=0, fair_max=0, tiers=[], engine=None, caps={})
# 소유자 4.2판 벌점표의 기본값. 양보 교사·순위 과목·육아시간·학년 교차 완화는 옮기지 않았다.
OWNER = dict(OFF, w4=3000, lunch3=2500, w3=600, pe=10, day5=4500, low_n=[10, 800, 5000], low_l=[1, 80, 500], first=[0, 0, 0, 1500], over=[20, 80, 800],
             d45=[60, 180, 1000], multi=[50, 150, 300, 500], same=[0, 0, 1, 4, 50], block4=1000000, block6=10000000, shared=30, k2=1, cover=5,
             fair_max=2, tiers=[[1000, 2], [3000, 3], [6000, 5]])
CLEAN = dict(OWNER, lunch3=6000, multi=[0], over=[20, 80, 300, 800], d45=[60, 180, 400, 800, 1400], low_n=[10, 400, 2500], first=[0, 0, 0, 500, 1500])
NAMED = {
    "A_sum": dict(OFF, engine="sum"), "A_balance": dict(OFF, engine="balance"),
    "B_block": dict(OFF, engine="balance", block4=1000000, block6=10000000),
    "O_owner": OWNER, "D_clean": CLEAN, "D_nomax": dict(CLEAN, fair_max=0),
    "O_multi0": dict(OWNER, multi=[0]), "O_fair0": dict(OWNER, fair_max=0, tiers=[]), "O_lunch0": dict(OWNER, lunch3=0), "O_lunch10k": dict(OWNER, lunch3=10000),
    "O_day1200": dict(OWNER, day5=1200), "O_run80": dict(OWNER, w3=80), "O_lowlight": dict(OWNER, low_n=[1, 80, 500]), "O_gymall": dict(OWNER, all=10000),
}


# ------------------------------------------------------------ 순수 계산
def tier(steps, n):
    return 0 if n <= 0 or not steps else steps[min(n, len(steps)) - 1]


def count(occ, days, last, pa=4, limits=(2, 2)):
    """한 교사의 (요일, 교시) 점유 → 실제 건수. pa는 점심 앞 교시."""
    by = Counter(d for d, _p in occ)
    ps = Counter(p for _d, p in occ)
    c = dict.fromkeys(FIELDS, 0)
    for d in days:
        for s in range(1, last):
            if all((d, s + k) in occ for k in range(3)):
                c["lunch3" if s <= pa < s + 2 else "run3"] += 1
            if all((d, s + k) in occ for k in range(4)):
                c["run4"] += 1
                c["run4am"] += not s <= pa < s + 3
        n = by[d]
        c["day5"] += n >= 5
        c["day6"] += max(0, n - 5)
        for k in range(3):
            c[f"d{k}"] += n == k and bool(occ)
        c["d45"] += (d, pa) in occ and (d, pa + 1) in occ
    c["p1"], c["over4"], c["over5"] = ps[1], max(0, ps[pa] - limits[0]), max(0, ps[pa + 1] - limits[1])
    c["same"] = sum(n >= 3 for n in ps.values())
    c["periods"] = [ps[p] for p in range(1, last + 1)]
    return c


def teacher_cost(c, w, weekly, pe, low=True):
    cost = w["w4"] * c["run4"] + w["lunch3"] * c["lunch3"] + (w["w3"] * w["pe"] // 100 if pe else w["w3"]) * c["run3"] + w["day5"] * c["day5"]
    if low:
        steps = w["low_l"] if weekly <= 12 else w["low_n"]
        cost += steps[0] * c["d2"] + steps[1] * c["d1"] + steps[2] * c["d0"]
    cost += tier(w["first"], c["p1"]) + tier(w["over"], c["over4"]) + tier(w["over"], c["over5"]) + tier(w["d45"], c["d45"])
    cost += sum(tier(w["same"], n) for n in c["periods"])
    return cost + tier(w["multi"], (c["over4"] > 0) + (c["over5"] > 0) + (c["run3"] + c["run4"] > 0) + (c["d45"] > 0))


def total_score(w, teachers, costs, fixed, gym, engine):
    """teachers: 교사별 건수, fixed: 고정 일정만으로 생긴 몫(공정성에서 뺀다), gym: 동시수업·대강 건수, engine: 현행 점수."""
    fair = [max(0, a - b) for a, b in zip(costs, fixed)]
    score = sum(costs) + w["block4"] * sum(c["run4"] for c in teachers) + w["block6"] * sum(c["day6"] for c in teachers)
    score += w["fair_max"] * max(fair, default=0) + sum(k * max(0, f - th) for th, k in w["tiers"] for f in fair)
    score += w["shared"] * sum(gym["shared"]) + w["k2"] * sum(k * k for k in gym["shared"]) + w["all"] * gym["all"] + w["cover"] * gym["cover"]
    for name, (limit, weight) in w["caps"].items():
        score += weight * max(0, measure(name, teachers, gym) - limit)
    return score + (engine[w["engine"]] if w["engine"] else 0)


def measure(name, teachers, gym):
    return gym["all"] if name == "all" else sum(gym["shared"]) if name == "shared" else sum(sum(c[k] for k in name.split("+")) for c in teachers)


# ------------------------------------------------------------ 엔진 모델에 실험용 목적 얹기
class Lab:
    def __init__(self, got):
        self.__dict__.update(got)
        E, meta = self.E, self.meta
        self.at = {i["slot_id"]: (i["day"], i["period"]) for i in self.slots}
        self.days, self.last = sorted({d for d, _p in self.at.values()}), max(p for _d, p in self.at.values())
        self.pa = meta["policy_W"]["pa"]
        self.names = sorted(meta["teacher_original_penalty_vars"])
        self.fixed = defaultdict(set)
        for (t, s), details in E.TEACHER_FIXED_DETAILS.items():
            if any(d.get("source") in ("반별 이동수업", "이동수업 전체 교사", "회의") for d in details):
                self.fixed[t].add(self.at[s])
        self.owner = {p["id"]: p["teacher"] for p in self.puzzles}
        self.classes = {p["id"]: (p["grade"], p["class"]) for p in self.puzzles}
        self.pids = defaultdict(list)
        for p in self.puzzles:
            self.pids[p["teacher"]].append(p["id"])
        self.cells = {t: defaultdict(list) for t in self.names}
        possible = defaultdict(list)
        for (pid, s), var in self.x.items():
            if pid in self.owner:
                possible[self.owner[pid], s].append(pid)
                if self.owner[pid] in self.cells and self.at[s] not in self.fixed[self.owner[pid]]:
                    self.cells[self.owner[pid]][self.at[s]].append(var)
        occupied = defaultdict(bool, meta["policy_busy"])
        limit = lambda t, p: self.m.opportunity_limit(E, t, p, meta["policy_bt"], occupied, self.slots, possible)
        self.limits = {t: (limit(t, self.pa), limit(t, self.pa + 1)) for t in self.names}
        self.weekly = {t: len(self.fixed[t]) + len(self.pids[t]) for t in self.names}
        rules = [r for r in E.FACILITY_RULES if r.get("avoid")]
        hit = Counter(p["teacher"] for p in self.puzzles if any(E.facility_match_puzzle(r, p) for r in rules))
        self.pe = {t: hit[t] * 2 > len(self.pids[t]) for t in self.names}
        terms = lambda end: [e for k, vs in meta["policy_globals"].items() if k.endswith(end) for e in vs]
        self.shared, self.all, self.cover = terms("약한 동시수업"), terms("전체 동시수업"), terms("교과군 대강")

    def read(self, assignment, value=None):
        occ = {t: set(self.fixed[t]) for t in self.names}
        for (pid, s), on in assignment.items():
            if on and self.owner.get(pid) in occ:
                occ[self.owner[pid]].add(self.at[s])
        teachers = [count(occ[t], self.days, self.last, self.pa, self.limits[t]) for t in self.names]
        gym = engine = None
        if value:
            gym = dict(shared=[value(e) // self.E.PE_SHARED_CLASS_HOUR_PENALTY for e in self.shared],
                       all=sum(value(e) for e in self.all) // self.E.PE_ALL_SHARED_CLASS_PENALTY, cover=sum(value(e) for e in self.cover) // 5)
            engine = dict(sum=value(self.meta["policy_total"]), balance=value(self.meta["policy_balance"]), worst=value(self.meta["policy_worst"]),
                          costs=[value(self.meta["policy_cost"][t]) for t in self.names])
        return occ, teachers, gym, engine

    def score(self, w, teachers, gym, engine):
        costs = [teacher_cost(c, w, self.weekly[t], self.pe[t]) for t, c in zip(self.names, teachers)]
        return total_score(w, teachers, costs, self.base(w), gym, engine), costs

    def base(self, w):
        return [teacher_cost(count(self.fixed[t], self.days, self.last, self.pa, self.limits[t]), w, self.weekly[t], self.pe[t], low=False) for t in self.names]

    def objective(self, w):
        """벌점은 모두 늘어나는 방향이라 한쪽 방향 조건만 건다. 채점은 배치에서 따로 다시 한다."""
        model, n = self.model, [0]

        def name(kind):
            n[0] += 1
            return f"lab_{kind}_{n[0]}"

        def least(expr, k):                                   # expr가 k 이상이면 1
            if isinstance(expr, int):
                return int(expr >= k)
            b = model.NewBoolVar(name("ge"))
            model.Add(expr <= k - 1).OnlyEnforceIf(b.Not())
            return b

        def below(expr, k):                                   # expr가 k 이하면 1
            if isinstance(expr, int):
                return int(expr <= k)
            b = model.NewBoolVar(name("le"))
            model.Add(expr >= k + 1).OnlyEnforceIf(b.Not())
            return b

        def steps(table, expr, most, free=0):
            out, before = 0, 0
            for k, v in enumerate(table, 1):
                if v > before and k + free <= most:
                    out += (v - before) * least(expr, k + free)
                before = max(before, v)
            return out

        costs, sums = [], defaultdict(int)
        for i, t in enumerate(self.names):
            cell = lambda d, p, t=t: 1 if (d, p) in self.fixed[t] else sum(self.cells[t][d, p]) if self.cells[t].get((d, p)) else 0
            cost, consec = 0, []

            def window(d, s, size):
                vs = [cell(d, s + k) for k in range(size)] if s + size - 1 <= self.last else [0]
                if any(isinstance(v, int) and v == 0 for v in vs):
                    return 0
                if all(isinstance(v, int) for v in vs):
                    return 1
                b = model.NewBoolVar(name("win"))
                model.Add(sum(vs) <= size - 1).OnlyEnforceIf(b.Not())
                return b
            double = 0
            for d in self.days:
                for s in range(1, self.last - 1):
                    b = window(d, s, 3)
                    lunch = s <= self.pa < s + 2
                    sums["lunch3" if lunch else "run3"] += b
                    cost += (w["lunch3"] if lunch else w["w3"] * w["pe"] // 100 if self.pe[t] else w["w3"]) * b
                    if not lunch:
                        consec.append(b)
                    b = window(d, s, 4)
                    sums["run4"] += b
                    cost += w["w4"] * b
                    consec.append(b)
                double += window(d, self.pa, 2)
                hours = sum(cell(d, p) for p in range(1, self.last + 1))
                ge5 = least(hours, 5)
                sums["day5"] += ge5
                cost += w["day5"] * ge5
                sums["day6"] += sum(least(hours, k) for k in range(6, self.last + 1))
                if self.weekly[t]:
                    table = w["low_l"] if self.weekly[t] <= 12 else w["low_n"]
                    b1, b0 = below(hours, 1), below(hours, 0)
                    sums["d0+d1"] += b1
                    if table[0]:
                        cost += table[0] * below(hours, 2)
                    cost += (table[1] - table[0]) * b1 + (table[2] - table[1]) * b0
            sums["d45"] += double
            load = {p: sum(cell(d, p) for d in self.days) for p in range(1, self.last + 1)}
            most = len(self.days)
            cost += steps(w["first"], load[1], most) + steps(w["over"], load[self.pa], most, self.limits[t][0]) + steps(w["over"], load[self.pa + 1], most, self.limits[t][1])
            cost += steps(w["d45"], double, most) + sum(steps(w["same"], load[p], most) for p in load)
            if any(w["multi"]):
                flags = [least(load[self.pa], self.limits[t][0] + 1), least(load[self.pa + 1], self.limits[t][1] + 1), least(sum(consec), 1), least(double, 1)]
                cost += steps(w["multi"], sum(flags), 4)
            costs.append(cost)
        extra = self.meta["policy_total"] if w["engine"] == "sum" else self.meta["policy_balance"] if w["engine"] == "balance" else 0
        out = extra + sum(costs) + w["block4"] * sums["run4"] + w["block6"] * sums["day6"]
        if w["cover"]:
            out += (w["cover"] // 5) * sum(self.cover)
        unit = self.E.PE_SHARED_CLASS_HOUR_PENALTY
        for e in self.shared:
            if w["shared"] or w["k2"]:
                k = model.NewIntVar(0, 20, name("share"))
                model.Add(unit * k == e)
                out += w["shared"] * k + (w["k2"] * sum((2 * j - 1) * least(k, j) for j in range(1, 6)) if w["k2"] else 0)
        sums["all"] = model.NewIntVar(0, 1000, name("all"))
        model.Add(self.E.PE_ALL_SHARED_CLASS_PENALTY * sums["all"] == sum(self.all))
        out += w["all"] * sums["all"]
        if w["fair_max"] or w["tiers"]:
            peak = model.NewIntVar(0, 10 ** 8, name("peak"))
            for cost, base in zip(costs, self.base(w)):
                if isinstance(cost, int):
                    continue
                model.Add(peak >= cost - base)
                for th, k in w["tiers"]:
                    z = model.NewIntVar(0, 10 ** 8, name("tail"))
                    model.Add(z >= cost - base - th)
                    out += k * z
            # 편성으로 바꿀 수 없는 교사는 상수다
            fixed = [c - b for c, b in zip(costs, self.base(w)) if isinstance(c, int)]
            out += w["fair_max"] * peak + sum(k * max(0, f - th) for f in fixed for th, k in w["tiers"])
            if fixed:
                model.Add(peak >= max(0, *fixed))
        for key, (limit, weight) in w["caps"].items():
            z = model.NewIntVar(0, 10000, name("cap"))
            model.Add(z >= sums[key] - limit)
            out += weight * z
        return out


# ------------------------------------------------------------ 탐색
def search(lab, w, seconds, seed, workers, prove=0):
    from ortools.sat.python import cp_model as cp
    goal, rng = lab.objective(w), random.Random(seed)
    lab.model.Minimize(goal)
    begin = time.monotonic()

    def solve(model, quota, start, fix=False, threads=workers):
        model.ClearHints()
        for key, var in lab.x.items():
            model.AddHint(var, int(bool(start.get(key))))
        sv = cp.CpSolver()
        p = sv.parameters
        p.max_time_in_seconds, p.num_search_workers, p.random_seed, p.linearization_level = quota, threads, rng.randrange(2 ** 30), 0
        p.fix_variables_to_their_hinted_value = fix
        status = sv.Solve(model)
        if status not in (cp.OPTIMAL, cp.FEASIBLE):
            return None
        got = {key for key, var in lab.x.items() if sv.Value(var)}
        occ, teachers, gym, engine = lab.read(dict.fromkeys(got, 1), lambda e: int(sv.Value(e)))
        score, costs = lab.score(w, teachers, gym, engine)
        return dict(keys=got, occ=occ, teachers=teachers, gym=gym, engine=engine, score=score, costs=engine["costs"] if w["engine"] else costs,
                    model_score=round(sv.ObjectiveValue()), optimal=status == cp.OPTIMAL, bound=sv.BestObjectiveBound())
    start, moved = {k for k, v in lab.initial.items() if v}, 0
    best = first = solve(lab.model.Clone(), 30, dict.fromkeys(start, 1), fix=True)
    if not best:                                              # 필수 조건에 어긋나는 출발본은 가장 적게 옮겨 맞춘다
        repair, sv = lab.model.Clone(), cp.CpSolver()
        repair.Minimize(sum(1 - lab.x[k] for k in start))
        sv.parameters.max_time_in_seconds, sv.parameters.num_search_workers = 90, workers
        if sv.Solve(repair) not in (cp.OPTIMAL, cp.FEASIBLE):
            raise RuntimeError("출발 시간표를 복원하지 못했습니다.")
        near = {k for k, var in lab.x.items() if sv.Value(var)}
        moved = len(start - near)
        best = first = solve(lab.model.Clone(), 30, dict.fromkeys(near, 1), fix=True)
    begin = time.monotonic()
    trend, step, wins = [(0.0, best["score"])], 0, Counter()
    pool = sorted(set(lab.classes.values()))
    while time.monotonic() - begin < seconds:
        kind = "day" if step % 4 == 3 else "class"
        if kind == "class":                                   # 부담 큰 교사가 가르치는 반 하나 + 무작위 반
            order = sorted(range(len(lab.names)), key=lambda i: -best["costs"][i])
            mine = [lab.pids[lab.names[i]] for i in order[:max(3, len(order) // 4)] if lab.pids[lab.names[i]]]
            anchor = lab.classes[rng.choice(rng.choice(mine))]
            free = {anchor, *rng.sample([c for c in pool if c != anchor], (2, 3, 5, 8)[step % 4 if step % 4 < 3 else 3] - 1)}
            pins = [k for k in best["keys"] if lab.classes.get(k[0]) not in free]
        else:
            days = set(rng.sample(lab.days, 2))
            pins = [k for k in best["keys"] if lab.at[k[1]][0] not in days]
        trial = lab.model.Clone()
        for k in pins:
            trial.Add(lab.x[k] == 1)
        got = solve(trial, min(2.0 if kind == "class" else 4.0, max(0.5, seconds - (time.monotonic() - begin))), dict.fromkeys(best["keys"], 1))
        step += 1
        if got and got["score"] < best["score"]:
            best = got
            wins[kind] += 1
            trend.append((round(time.monotonic() - begin, 1), best["score"]))
    bound = None
    if prove:
        got = solve(lab.model.Clone(), prove, dict.fromkeys(best["keys"], 1))
        if got:
            bound = dict(score=got["score"], bound=got["bound"], optimal=got["optimal"])
            best = got if got["score"] < best["score"] else best
    return first, best, dict(trend=trend, moved=moved, steps=step, wins=dict(wins), bound=bound, sec=round(time.monotonic() - begin, 1))


class _Captured(BaseException):
    pass


def run_once(source, semester, w, seconds, seed, workers, prove=0):
    m = programs.load("timetable")
    out, wall = {}, time.monotonic()

    def grab(engine, model, x, meta, puzzles, slots, budget, mode, old, stop, initial=None, on_seed=None):
        lab = Lab(dict(m=m, E=engine, model=model, x=x, meta=meta, puzzles=puzzles, slots=slots, initial=initial or {}))
        out["load"] = round(time.monotonic() - wall, 1)
        first, best, info = search(lab, w, seconds, seed, workers, prove)
        check = lambda r: dict(score=r["score"], model_score=r["model_score"], sum={k: sum(c[k] for c in r["teachers"]) for k in FIELDS},
                               run3_pe=sum(c["run3"] for t, c in zip(lab.names, r["teachers"]) if lab.pe[t]), gym=dict(shared=sum(r["gym"]["shared"]), all=r["gym"]["all"], cover=r["gym"]["cover"]),
                               engine={k: r["engine"][k] for k in ("sum", "balance", "worst")},
                               under={n: lab.score(NAMED[n], r["teachers"], r["gym"], r["engine"])[0] for n in ("O_owner", "D_clean")})
        out.update(info, start=check(first), end=check(best), weekly=[lab.weekly[t] for t in lab.names], pe=[int(lab.pe[t]) for t in lab.names],
                   free=[len(lab.pids[t]) for t in lab.names], teachers=[[c[k] for k in FIELDS] for c in best["teachers"]], costs=best["costs"],
                   source={k: sum(c[k] for c in lab.read(lab.initial)[1]) for k in FIELDS},
                   occ=["".join("1" if (d, p) in best["occ"][t] else "0" for d in lab.days for p in range(1, lab.last + 1)) for t in lab.names],
                   keys=sorted([list(k) for k in best["keys"]], key=str))
        raise _Captured
    with tempfile.TemporaryDirectory() as tmp, open(os.devnull, "w") as null, redirect_stdout(null), redirect_stderr(null), patch.object(m, "optimize_policy", grab), \
            patch.object(m, "common_policy_model", m.original_policy_model):    # W-123 뒤에도 비교 기준은 원본 4.0 점수다
        folder = Path(tmp) / "작업"
        folder.mkdir()
        path = shutil.copyfile(source, folder / "start.manduy")
        try:
            timetable_tasks.timetable_solve(worker.Context(folder), str(path), int(semester), seconds=30, cores=workers, resume=True, mode="sum")
        except _Captured:
            pass
    if "end" not in out:
        raise RuntimeError("엔진 모델을 받지 못했습니다.")
    return dict(out, rss_mb=round((resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else 0) / 2 ** 20), wall=round(time.monotonic() - wall, 1))


# ------------------------------------------------------------ 실험 목록
SINGLE = {"run4": dict(w4=1), "lunch3": dict(lunch3=1), "run3": dict(w3=1), "day5": dict(day5=1), "low": dict(low_n=[0, 1, 3], low_l=[0, 1, 3]),
          "first": dict(first=[0, 0, 1, 2, 3]), "over": dict(over=[1, 2, 3]), "d45": dict(d45=[1, 2, 3, 4, 5]), "all": dict(all=1), "shared": dict(shared=1)}
CAPS = {"lunch3": (0, 2, 5, 10, 20), "run3": (0, 3, 6, 12), "day5": (0, 2, 5, 10), "d0+d1": (3, 8, 15), "d45": (10, 20, 30, 45), "all": (0, 3, 6, 10)}


def jitter(rng):
    """소유자 기준 둘레의 벌점표를 뽑는다. 4연강·하루 6시간 금지는 늘 유지한다."""
    f = lambda span=2.5: 2 ** rng.uniform(-span, span)
    scale = {k: round(f(), 3) for k in ("lunch3", "w3", "day5", "low", "first", "over", "d45", "multi", "same", "shared", "fair")}
    w = dict(OWNER)
    for k in ("lunch3", "w3", "day5", "shared"):
        w[k] = max(1, round(OWNER[k] * scale[k]))
    for k, src in (("low_n", "low"), ("low_l", "low"), ("first", "first"), ("over", "over"), ("d45", "d45"), ("multi", "multi"), ("same", "same")):
        w[k] = [round(v * scale[src]) for v in OWNER[k]]
    if rng.random() < 0.3:
        w["multi"], scale["multi"] = [0], 0
    w["all"] = scale["all"] = 0 if rng.random() < 0.6 else round(10 ** rng.uniform(2, 4))
    w["fair_max"], w["tiers"] = round(2 * scale["fair"]), [[th, max(1, round(k * scale["fair"]))] for th, k in OWNER["tiers"]]
    return w, scale


def plan(bases, seeds=(11, 22, 33), randoms=3000):
    """(키, 입력, 벌점표, 초, 증명 초, 시드, 덧붙임). 앞에서부터 돌리므로 중간에 끝나도 앞 단계는 완결된다."""
    out = []
    for n in SINGLE:
        out += [(f"floor/{n}/{b}", b, dict(OFF, **SINGLE[n], block4=1000, block6=1000), 60, 120, 1, {}) for b in bases]
    for seed in seeds:
        out += [(f"named/{n}/{b}/{seed}", b, w, 150, 0, seed, {}) for n, w in NAMED.items() for b in bases]
    for n, limits in CAPS.items():
        out += [(f"cap/{n}/{k}/{b}", b, dict(OWNER, caps={n: [k, 100000]}), 100, 0, 1, {}) for k in limits for b in bases]
    rng = random.Random(2027)
    for i in range(randoms):
        w, scale = jitter(rng)
        out.append((f"random/{i}", bases[i % len(bases)], w, 90, 0, i, dict(scale=scale)))
    return out


def bench(bases, out, until, lanes, workers, only=None):
    out.mkdir(parents=True, exist_ok=True)
    log, lock = out / "runs.jsonl", threading.Lock()
    done = {json.loads(line)["key"] for line in log.read_text(encoding="utf-8").splitlines()} if log.exists() else set()
    jobs = [j for j in plan(list(bases)) if j[0] not in done and (not only or j[0].startswith(only))]
    print("남은 실험", len(jobs), "마감", until, flush=True)
    left = lambda: (until - datetime.now()).total_seconds()

    def lane():
        while True:
            with lock:
                if not jobs or left() < jobs[0][3] + jobs[0][4] + 60:
                    return
                job = jobs.pop(0)
            key, base, w, seconds, prove, seed, extra = job
            while True:
                while busy():                                 # 운영 서버에서 계산 중이면 기다린다
                    time.sleep(10)
                cmd = [sys.executable, "-B", "-m", "tests.macro_12h.penalty_lab", "one", bases[base]["path"], str(bases[base]["semester"]), json.dumps(w),
                       "--seconds", str(seconds), "--prove", str(prove), "--seed", str(seed), "--workers", str(workers)]
                proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                box = {}
                reader = threading.Thread(target=lambda p=proc, b=box: b.update(zip(("out", "err"), p.communicate())))
                reader.start()
                begin, gave = time.monotonic(), False
                while reader.is_alive():
                    reader.join(3)
                    if busy() or time.monotonic() - begin > seconds + prove + 240:
                        gave = busy()
                        proc.kill()
                        reader.join()
                        break
                if not gave:
                    break
            try:
                row = json.loads(box["out"].strip().splitlines()[-1])
            except (IndexError, ValueError):
                row = dict(error=f"종료 코드 {proc.returncode}: {((box.get('err') or '').strip().splitlines() or [''])[-1][:200]}")
            row = dict(key=key, base=base, seed=seed, seconds=seconds, w=w, **extra, time=datetime.now().isoformat(timespec="seconds"), **row)
            with lock:
                with log.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(row, ensure_ascii=False) + "\n")
                print(row["time"][11:], key, row.get("error") or (row["end"]["score"], row["end"]["sum"], row["end"]["gym"]), flush=True)
    threads = [threading.Thread(target=lane) for _ in range(lanes)]
    for t in threads:
        t.start()
        time.sleep(2)
    for t in threads:
        t.join()
    print("끝", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    one = sub.add_parser("one")
    one.add_argument("source")
    one.add_argument("semester", type=int)
    one.add_argument("weights", help="벌점표 이름 또는 JSON")
    one.add_argument("--seconds", type=float, default=60)
    one.add_argument("--prove", type=float, default=0)
    one.add_argument("--seed", type=int, default=1)
    many = sub.add_parser("bench")
    many.add_argument("bases", type=Path)
    many.add_argument("out", type=Path)
    many.add_argument("until", type=datetime.fromisoformat)
    many.add_argument("--lanes", type=int, default=3)
    many.add_argument("--only")
    for p in (one, many):
        p.add_argument("--workers", type=int, default=3)
    ns = ap.parse_args()
    if ns.cmd == "one":
        worker.prefer_performance_cores()
        worker.limit_cores(ns.workers)
        table = NAMED[ns.weights] if ns.weights in NAMED else dict(OFF, **json.loads(ns.weights))
        print(json.dumps(run_once(ns.source, ns.semester, table, ns.seconds, ns.seed, ns.workers, ns.prove), ensure_ascii=False))
    else:
        bench(json.loads(ns.bases.read_text(encoding="utf-8")), ns.out, ns.until, ns.lanes, ns.workers, ns.only)
