"""이어 계산의 블록 교환(W-124). 소유자 시간표 4.2의 탐색 순서를 4.0 엔진 위에서 따른다.

[블록 교환: 이동수업과 일반수업을 함께 옮김] → [이동수업 고정 다듬기]를 반복한다.
교환 모델은 원본의 '이동수업+일반수업' 결합 모델이라 필수 조건이 그대로 들어 있다. 교환 결과는 새 이동 배치로
원본의 고정 배치 경로를 다시 거쳐 검증·채점하고, 실제 점수가 좋아질 때만 받아들인다. 벌점은 timetable_penalty를 쓴다.
"""
import itertools
import random
import time
from collections import Counter, defaultdict

from mandu.stem import timetable_penalty
from . import timetable_repair

ROUND_SECONDS, RANDOM_CELLS, DEFER = 20, 6, 8       # 4.2: 한 라운드 20초, 무작위 라운드는 학년마다 6칸, 같은 시도는 8번까지 미룸
ACROSS = ("pair", "focus", "random")
STALL, GAIN = 3, 0.003                              # 4.2: 3회차 연속 개선 0.3% 미만이면 요일 사이 교환 위주로 흔든다
MIN_SECONDS = 40
OPEN_SECONDS, CHECK_SECONDS = 6, 2                   # 출발본 확인, 채택한 교환의 실제 점수 확인


def plan_seconds(total):
    """전체 시간 → (긴 교환, 짧은 교환, 다듬기) 초. 4.2의 빠름·기본·길게 설정을 따르고 짧은 실행은 비례해 줄인다."""
    if total >= 1000:
        return 120, 30, 120
    if total >= 480:
        return 120, 30, 90
    if total >= 240:
        return 60, 30, 60
    return max(15, total // 4), max(10, total // 8), max(8, total // 8)


class Deck:
    """같은 묶음을 다시 고르지 않는 조합 순회(4.2 V42Traversal)."""

    def __init__(self, rng):
        self.rng, self.decks = rng, {}

    def choose(self, tag, values, count):
        pool = tuple(sorted(set(values)))
        count = min(count, len(pool))
        if not count:
            return []
        key = (tag, pool, count)
        for _ in range(2):
            if key not in self.decks:
                self.decks[key] = itertools.combinations(self.rng.sample(pool, len(pool)), count)
            found = next(self.decks[key], None)
            if found is not None:
                return list(found)
            del self.decks[key]
        return []


class Joint:
    """이동수업과 일반수업을 함께 옮기는 모델 하나. 라운드마다 복사해 고른 칸만 푼다."""

    def __init__(self, m, E, source, state, mode):
        self.m, self.E, self.source, self.state = m, E, source, state
        d, plan, args = source["d"], source["plan"], source["args"]
        E.load_inputs(d["wb"], args.t2, E)          # 고정 일정을 이동수업을 빼기 전 입력으로 되돌린다
        self.puzzles, by_class, by_teacher, _c = E.build_input_puzzles(d)
        self.info = {i["slot_id"]: i for i in d["slots"]}
        self.units = {u["id"]: u for u in plan["units"]}
        bounds = m.read_json_sheet(d["wb"], "연간이동구조", {}).get("grade_periods", {})
        inside = lambda p, s: not bounds or self.info[s]["period"] <= bounds[str(p["grade"])][self.info[s]["day"]]
        open_ = defaultdict(list, {p["id"]: [s for s in plan["candidates"][p["id"]] if inside(p, s) and not E.childcare_blocked(p["teacher"], s)
                                             and not plan["busy"][p["teacher"], s]] for p in self.puzzles})
        # 출발 배치가 이미 어긴 '같은 차수 하루 1번'은 지금 횟수를 넘지 않게만 한다(4.2 차수 상한).
        place, rules, capped = state["placement"], [], []
        for members in plan["day_rules"]:
            (capped if max(self.by_day(place, members).values(), default=0) > 1 else rules).append(members)
        used = dict(plan, keep=False, day_rules=rules)
        E.TEACHER_FIXED_DETAILS, E.FACILITY_FIXED = plan["details"], plan["facility_fixed"]
        build = E.build_and_solve_model
        E.build_and_solve_model = lambda *a: build(*a, move_plan=used)
        try:
            self.model, self.x, self.meta = m.original_policy_model(E, self.puzzles, by_class, by_teacher, open_, d["slots"], plan["busy"], state["meta"]["policy_config"])
        finally:
            E.build_and_solve_model = build
        # 이동수업 교사의 수업은 결합 모델에서 '가상 퍼즐'로 들어온다.
        self.lead = {uid: pid for pid, uid, _t in reversed(plan["pseudo"])}
        timetable_penalty.Penalty(m, E, self.model, self.x, self.meta, self.puzzles, d["slots"],
                                  moving=[(pid, t) for pid, _u, t in plan["pseudo"]], like=state["meta"]["penalty"])
        self.fixed_state = {k: getattr(E, k) for k in ("TEACHER_FIXED_DETAILS", "FACILITY_FIXED")}
        self.objective = self.meta["policy_balance" if mode == "balance" else "policy_total"]
        for members in capped:
            now = self.by_day(place, members)
            for day in {i["day"] for i in d["slots"]}:
                self.model.Add(sum(self.at(u, s) for u in members for s in self.units[u]["allowed"] if self.info[s]["day"] == day) <= max(1, now[day]))
        self.slots = defaultdict(list)
        for p in self.puzzles:
            self.slots[p["id"]] = open_[p["id"]]

    def restore(self):
        """새 배치를 확인하면서 바뀐 엔진의 고정 일정을 결합 모델의 것으로 되돌린다."""
        for k, v in self.fixed_state.items():
            setattr(self.E, k, v)

    def by_day(self, place, members):
        return Counter(self.info[place[u]]["day"] for u in members)

    def at(self, uid, s):
        return self.x[self.lead[uid], s]

    def solve(self, place, lessons, free, seconds, seed, stop):
        """free[학년]의 칸에 있는 수업만 그 칸들 안에서 움직인다. (점수, 이동 배치, 수업 위치, 상태)"""
        from ortools.sat.python import cp_model

        trial = self.model.Clone()
        rows = [(u["grade"], place[k], [(s, self.at(k, s)) for s in u["allowed"]]) for k, u in self.units.items()]
        rows += [(p["grade"], lessons[p["id"]], [(s, self.x[p["id"], s]) for s in self.slots[p["id"]]]) for p in self.puzzles]
        for grade, here, cells in rows:
            region = free.get(grade, ())
            for s, var in cells:
                trial.AddHint(var, int(s == here))
                if here not in region:
                    trial.Add(var == int(s == here))
                elif s not in region:
                    trial.Add(var == 0)
        trial.Minimize(self.objective)
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds, sv.parameters.num_search_workers = max(0.1, seconds), max(1, int(self.E.SEARCH_WORKERS))
        sv.parameters.random_seed, sv.parameters.linearization_level = seed, 0
        status = self.m.policy_solve_with_stop(sv, trial, stop)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None, None, None, sv.StatusName(status)
        new = {k: next(s for s in u["allowed"] if sv.Value(self.at(k, s))) for k, u in self.units.items()}
        moved = {p["id"]: next(s for s in self.slots[p["id"]] if sv.Value(self.x[p["id"], s])) for p in self.puzzles}
        return int(sv.Value(self.objective)), new, moved, sv.StatusName(status)


def lessons_of(assignment):
    return {pid: s for (pid, s), v in assignment.items() if v}


def focus_days(state, info, pick):
    """가장 무거운 위반(하루 6시간 → 4연강 → 점심 3연강)이 있는 교사의 그날과 가장 한가한 날."""
    penalty, found = state["meta"]["penalty"], []
    lessons = lessons_of(state["result"]["assignment"])
    for t in penalty.names:
        cells = set(penalty.fixed[t]) | {(info[s]["day"], info[s]["period"]) for pid, s in lessons.items() if penalty.owner.get(pid) == t}
        load = Counter({d: 0 for d in penalty.days})
        load.update(d for d, _p in cells)
        for d in penalty.days:
            c, _periods = timetable_penalty.counts({cell for cell in cells if cell[0] == d}, [d], penalty.last, penalty.noon, (9, 9))
            cost = timetable_penalty.BAN_DAY6 * c["day6"] + timetable_penalty.BAN_RUN4 * c["run4"] + timetable_penalty.LUNCH3 * c["lunch3"]
            if cost:
                found.append((cost, t, d, min((x for x in penalty.days if x != d), key=lambda x: load[x])))
    found.sort(reverse=True)
    return found[pick % len(found)][2:] if found else None


def optimize(original, m, E, source, model, x, meta, puzzles, slots, seconds, mode, seed, stop, initial, on_seed, look):
    """(결과, 기록, 결과가 쓰는 입력). look(meta, puzzles, x, slots)은 진행 표본이 보는 모델을 바꾼다."""
    started = time.monotonic()
    left = lambda: seconds - (time.monotonic() - started)
    long_, short, fix = plan_seconds(seconds)
    value_key = {"balance": "balance", "sum": "total"}[mode]
    records = []

    def polish(state, quota, hint):
        look(state["meta"], state["puzzles"], state["x"], state["slots"])
        best, steps = timetable_repair.optimize(original, E, state["model"], state["x"], state["meta"], state["puzzles"], state["slots"],
                                                max(0.1, quota), mode, seed + len(records), stop, hint, on_seed)
        records.extend(steps)
        return dict(state, result=best) if best else None

    def placed(place, lessons):
        """새 이동 배치를 원본의 고정 배치 경로로 다시 만든다. 필수 조건과 점수는 여기서 확정한다."""
        active, pp, cc, tt, open_ = m.policy_active_input(E, source["d"], source["plan"], place, source["args"])
        if m.normal_capacity_issues(active, pp, open_) or any(lessons.get(p["id"]) not in open_[p["id"]] for p in pp):
            return None
        model, x, meta = m.common_policy_model(E, pp, cc, tt, open_, active["slots"], active["busy"], state["meta"]["policy_config"])
        new = dict(placement=place, d=active, puzzles=pp, model=model, x=x, meta=meta, slots=active["slots"])
        look(meta, pp, x, active["slots"])
        try:
            best, steps = original(E, model, x, meta, pp, active["slots"], CHECK_SECONDS, mode, seed + len(records), stop,
                                   {key: int(lessons[key[0]] == key[1]) for key in x})
        except RuntimeError:
            return None                         # 원본의 독립 대조를 통과하지 못한 배치는 버리고 지금 결과를 지킨다
        records.extend(steps)
        return dict(new, result=best) if best else None

    state = dict(placement=source["placement"], d=source["active"], puzzles=puzzles, model=model, x=x, meta=meta, slots=slots)
    first = polish(state, min(OPEN_SECONDS, seconds * 0.15), initial)      # 확인만 하고 곧바로 이동수업 탐색을 시작한다
    if not first:
        return None, records, None
    state = first
    rng = random.Random(seed)
    deck, tried, deferred, rounds, cycle, stall, picks = Deck(rng), set(), 0, 0, 0, 0, 0
    while left() > 8 and not stop():
        cycle += 1
        shake, before = stall >= STALL, state["result"]["metrics"][value_key]
        joint = Joint(m, E, source, state, mode)
        place, lessons = dict(state["placement"]), lessons_of(state["result"]["assignment"])
        end = time.monotonic() + min((long_ * 3 // 2 if shake else long_ if cycle % 2 else short), max(3, left() - 5))
        score, _p, _l, status = joint.solve(place, lessons, {}, 10, seed, stop)
        if score is None:
            records.append(dict(stage=f"블록 교환 {cycle} · 출발 배치 확인", status=status, seconds=0, seed=seed, workers=0, bound=None, objective=None))
            # 결합 모델로 되살리지 못하는 출발본이면 이동수업은 그대로 두고 남은 시간을 일반수업에 쓴다.
            m.policy_active_input(E, source["d"], source["plan"], state["placement"], source["args"])
            new = polish(state, left() - 1, state["result"]["assignment"])
            state = new if new and new["result"]["key"] < state["result"]["key"] else state
            break
        grades = sorted({u["grade"] for u in joint.units.values()})
        while end - time.monotonic() > 1 and not stop():
            rounds += 1
            kind = ACROSS[rounds % 3] if shake else "day" if rounds % 4 else ACROSS[(rounds // 4 - 1) % 3]
            days = None
            if kind == "focus":
                days, picks = focus_days(state, joint.info, picks), picks + 1
                kind = "focus" if days else "pair"
            free = {}
            for g in grades:
                here = {place[k] for k, u in joint.units.items() if u["grade"] == g and len(u["allowed"]) > 1}
                here |= {lessons[p["id"]] for p in joint.puzzles if p["grade"] == g and len(joint.slots[p["id"]]) > 1}
                on = sorted({joint.info[s]["day"] for s in here})
                if kind == "random":
                    free[g] = set(deck.choose(("random", g), here, RANDOM_CELLS))
                else:
                    chosen = days or deck.choose((kind, g), on, 1 if kind == "day" else 2)
                    free[g] = {s for s in here if joint.info[s]["day"] in chosen}
            key = hash((tuple(sorted(place.items())), tuple(sorted(lessons.items())), tuple((g, tuple(sorted(v))) for g, v in sorted(free.items()))))
            if key in tried and deferred < DEFER:
                deferred += 1
                continue
            deferred = 0
            tried.add(key)
            tick = time.monotonic()
            value, new, moved, status = joint.solve(place, lessons, free, min(ROUND_SECONDS, end - tick), seed + rounds, stop)
            took = value is not None and value < score
            records.append(dict(stage=f"블록 교환 {cycle}-{rounds} {kind}{' 채택' if took else ''}", status=status, seconds=time.monotonic() - tick,
                                seed=seed + rounds, workers=int(E.SEARCH_WORKERS), bound=None, objective=value))
            if took:
                score, place, lessons = value, new, moved
                # 채택할 때마다 실제 점수를 확인해 바로 화면에 올리고, 중지해도 남게 한다.
                sure = placed(place, lessons)
                if sure and sure["result"]["key"] < state["result"]["key"]:
                    state = sure
                    now = lessons_of(state["result"]["assignment"])
                    if now != lessons:              # 확인하는 동안 일반수업이 더 좋아졌으면 그 배치에서 이어 간다
                        lessons, score = now, None
                joint.restore()
                if score is None:
                    score = joint.solve(place, lessons, {}, 10, seed, stop)[0]
                    if score is None:
                        break
        if left() > 8 and not stop():
            # 이동수업을 고정하고 일반수업만 다듬는다. 결과가 나빠지는 일은 없다(출발 배치가 힌트).
            m.policy_active_input(E, source["d"], source["plan"], state["placement"], source["args"])
            new = polish(state, min(fix, left() - 1), state["result"]["assignment"])
            if new and new["result"]["key"] < state["result"]["key"]:
                state = new
        after = state["result"]["metrics"][value_key]
        stall = 0 if shake or before - after >= GAIN * max(1, abs(before)) else stall + 1
    return finish(state, records, started, seconds, stop)


def finish(state, records, started, seconds, stop):
    from ortools.sat.python import cp_model

    best = state["result"]
    best["status"], best["solver"].bound = cp_model.FEASIBLE, None      # 배치 하나의 최적성은 전체의 증명이 아니다
    best.update(stages=records, seconds=time.monotonic() - started, end_reason="사용자 중단" if stop() and time.monotonic() - started < seconds - 1 else "제한시간 종료")
    return best, records, state
