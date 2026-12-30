"""시간표 벌점표 D_clean(W-123, 소유자 승인 2026-12-23).

원본(legacy)의 필수 조건과 검증은 그대로 두고, 교사 부담·체육관 동시수업·쏠림 벌점만 이 표로 바꾼다.
교시 기회 균형, 학기 간 교대, 보호 시간 교환, 교과군 대강은 원본의 식을 그대로 더한다.
벌점표와 점수는 작업 프로세스 안에만 둔다(절대 지침 제6조 4항).
"""
from collections import Counter, defaultdict

VERSION = "D_clean-1"
RULES = 2                                       # 점수·4연강 세는 방식의 번호. 바꾸면 올린다(기록이 없는 작업은 1 = 원본 4.0)
# 단계 항목은 '합계'이며 마지막 단계 뒤는 더 늘지 않는다. low는 하루 2·1·0시간인 날마다의 벌점.
RUN4, LUNCH3, RUN3, DAY5 = 3000, 6000, 600, 4500
PE_PERCENT = 10                                 # 체육관 규칙 수업이 절반을 넘는 교사의 일반 3연강 비율
LOW, LOW_LIGHT, LIGHT_HOURS = (10, 400, 2500), (1, 80, 500), 12
FIRST = (0, 0, 0, 500, 1500)
OVER = (20, 80, 300, 800)
DOUBLE = (60, 180, 400, 800, 1400)
SAME = (0, 0, 1, 4, 50)
BAN_RUN4, BAN_DAY6 = 1_000_000, 10_000_000      # 4연강 한 건, 하루 5시간을 넘는 한 시간마다
PEAK, TAILS = 2, ((1000, 2), (3000, 3), (6000, 5))
SHARED, ALL_SHARED = "약한 동시수업", "전체 동시수업"
FIXED_WORK = ("반별 이동수업", "이동수업 전체 교사", "회의")
BANS = ("4연강 금지", "하루 6시간 금지")
GYM = "체육관 겹침 가중"
SHARED_MOST = 20                                # 한 학급의 주당 겹친 시간 상한(변수 범위)


ITEMS = ("4연강", "점심 낀 3연강", "3연강", "하루 5시간 이상", "요일 저시수", "1교시 과다", "4교시 과다", "5교시 과다", "4·5교시 연강", "같은 교시 반복")
LABELS = (*ITEMS, *BANS, GYM, VERSION, "penalty")    # 결과 엑셀에 쓰는 고정 문구. 가명 사본 검사(privacy)가 이 목록만 추가로 허용한다


def tier(steps, n):
    return 0 if n <= 0 else steps[min(n, len(steps)) - 1]


def weights(level):
    """파일에 저장된 항목별 세기(끔·약·보통·강)를 반영한다. 금지 두 항목은 세기와 무관하다."""
    many = lambda key, values: tuple(level(key, v) for v in values)
    return dict(run4=level("t_consec", RUN4), lunch3=level("t_consec", LUNCH3), run3=level("t_consec", RUN3),
                run3_pe=level("t_consec", RUN3 * PE_PERCENT // 100), day5=level("t_day5", DAY5),
                low=many("t_daylow", LOW), low_light=many("t_daylow", LOW_LIGHT), first=many("t_first", FIRST),
                over=many("t_over45", OVER), double=many("t_double45", DOUBLE), same=SAME)


def counts(occupied, days, last, noon, limits):
    """한 교사의 (요일, 교시) 점유 → 건수. noon은 점심 앞 교시."""
    by_day, by_period = Counter(d for d, _p in occupied), Counter(p for _d, p in occupied)
    c = Counter()
    for d in days:
        for s in range(1, last):
            if all((d, s + k) in occupied for k in range(3)):
                c["lunch3" if s <= noon < s + 2 else "run3"] += 1
            c["run4"] += all((d, s + k) in occupied for k in range(4))
        n = by_day[d]
        c["day5"] += n >= 5
        c["day6"] += max(0, n - 5)
        c["double"] += (d, noon) in occupied and (d, noon + 1) in occupied
        for k in range(3):
            c[f"low{k}"] += n == k
    c["over4"], c["over5"] = by_period[noon] - limits[0], by_period[noon + 1] - limits[1]
    return c, [by_period[p] for p in range(1, last + 1)]


def items(w, c, periods, weekly, pe, low=True):
    """교사 한 명의 항목별 벌점(금지 항목 제외)."""
    steps = w["low_light"] if weekly <= LIGHT_HOURS else w["low"]
    low_cost = sum(v * c[f"low{2 - i}"] for i, v in enumerate(steps)) if low and weekly else 0
    values = (w["run4"] * c["run4"], w["lunch3"] * c["lunch3"], w["run3_pe" if pe else "run3"] * c["run3"], w["day5"] * c["day5"], low_cost,
              tier(w["first"], periods[0]), tier(w["over"], c["over4"]), tier(w["over"], c["over5"]), tier(w["double"], c["double"]),
              sum(tier(w["same"], n) for n in periods))
    return dict(zip(ITEMS, values, strict=True))


def fairness(burdens):
    return PEAK * max(burdens, default=0) + sum(k * max(0, b - at) for b in burdens for at, k in TAILS)


class Penalty:
    """한 이동 배치의 모델에 새 목적을 얹고, 배치 결과만으로 같은 점수를 다시 계산한다."""

    def __init__(self, m, E, model, x, meta, puzzles, slots, moving=(), like=None):
        """moving: 결합 모델에서 함께 옮기는 이동수업의 (가상 퍼즐, 교사). like: 교사별 기준값을 물려받을 고정 배치의 벌점."""
        self.model, self.x, self.meta, self.n = model, x, meta, 0
        self.at = {i["slot_id"]: (i["day"], i["period"]) for i in slots}
        self.days, self.last = sorted({d for d, _p in self.at.values()}), max(p for _d, p in self.at.values())
        self.noon = meta["policy_W"]["pa"]
        self.w = weights(E.level_weight)
        self.names = sorted(meta["teacher_original_penalty_vars"])
        self.fixed = {t: set() for t in self.names}
        for (t, s), rows in E.TEACHER_FIXED_DETAILS.items():
            if t in self.fixed and any(r.get("source") in FIXED_WORK for r in rows):
                self.fixed[t].add(self.at[s])
        self.owner = {**{p["id"]: p["teacher"] for p in puzzles}, **dict(moving)}
        mine = defaultdict(list)
        for p in puzzles:
            mine[p["teacher"]].append(p)
        self.cells, possible = defaultdict(list), defaultdict(list)
        for (pid, s), var in x.items():
            t = self.owner.get(pid)
            if t in self.fixed:
                possible[t, s].append(pid)
                if self.at[s] not in self.fixed[t]:
                    self.cells[t, self.at[s]].append(var)
        busy = defaultdict(bool, meta["policy_busy"])
        limit = lambda t, p: m.opportunity_limit(E, t, p, meta["policy_bt"], busy, slots, possible)
        self.limits = {t: (limit(t, self.noon), limit(t, self.noon + 1)) for t in self.names}
        self.weekly = {t: len(self.fixed[t]) + len(mine[t]) for t in self.names}
        rules = [r for r in E.FACILITY_RULES if r.get("avoid")]
        self.pe = {t: 2 * sum(any(E.facility_match_puzzle(r, p) for r in rules) for p in mine[t]) > len(mine[t]) for t in self.names}
        # 이동수업·회의만으로 생긴 몫은 쏠림 계산에서만 뺀다. 합계에는 넣어 이동 후보끼리 비교할 수 있게 한다.
        if like:
            self.limits, self.weekly, self.pe = like.limits, like.weekly, like.pe
        self.base = like.base if like else {t: sum(self.items(t, self.fixed[t], low=False)[1].values()) for t in self.names}
        self.shared_unit = E.PE_SHARED_CLASS_HOUR_PENALTY
        groups = meta["policy_globals"]
        self.shared = [e for k, es in groups.items() if k.endswith(SHARED) for e in es]
        self.kept = {k: es for k, es in groups.items() if not k.endswith(ALL_SHARED)}
        self.credit = meta["policy_credit"]
        self.build()

    def items(self, t, occupied, low=True):
        c, periods = counts(occupied, self.days, self.last, self.noon, self.limits[t])
        return c, items(self.w, c, periods, self.weekly[t], self.pe[t], low)

    # ---- 목적: 벌점은 늘어나는 방향뿐이라 한쪽 방향 조건만 건다. 따라서 모델 값은 실제 점수보다 작을 수 없다.
    def flag(self, make):
        self.n += 1
        b = self.model.NewBoolVar(f"dc_{self.n}")
        self.model.Add(make).OnlyEnforceIf(b.Not())
        return b

    def least(self, expr, k):
        return int(expr >= k) if isinstance(expr, int) else self.flag(expr <= k - 1)

    def most(self, expr, k):
        return int(expr <= k) if isinstance(expr, int) else self.flag(expr >= k + 1)

    def steps(self, table, expr, free=0):
        out, before = 0, 0
        for k, v in enumerate(table, 1):
            if v > before and k + free <= len(self.days):
                out += (v - before) * self.least(expr, k + free)
            before = max(before, v)
        return out

    def window(self, cell, d, start, size):
        vs = [cell(d, start + k) for k in range(size)] if start + size - 1 <= self.last else [0]
        if any(isinstance(v, int) and v == 0 for v in vs):
            return 0
        if all(isinstance(v, int) for v in vs):
            return 1
        return self.flag(sum(vs) <= size - 1)

    def teacher(self, t):
        w, noon = self.w, self.noon
        cell = lambda d, p: 1 if (d, p) in self.fixed[t] else sum(self.cells[t, (d, p)]) if (t, (d, p)) in self.cells else 0
        cost = run4 = day6 = double = 0
        for d in self.days:
            for s in range(1, self.last - 1):
                lunch = s <= noon < s + 2
                cost += w["lunch3" if lunch else "run3_pe" if self.pe[t] else "run3"] * self.window(cell, d, s, 3)
                run4 += self.window(cell, d, s, 4)
            double += self.window(cell, d, noon, 2)
            hours = sum(cell(d, p) for p in range(1, self.last + 1))
            cost += w["day5"] * self.least(hours, 5)
            day6 += sum(self.least(hours, k) for k in range(6, self.last + 1))
            if self.weekly[t]:
                a, b, c = w["low_light"] if self.weekly[t] <= LIGHT_HOURS else w["low"]
                cost += a * self.most(hours, 2) + (b - a) * self.most(hours, 1) + (c - b) * self.most(hours, 0)
        load = [sum(cell(d, p) for d in self.days) for p in range(1, self.last + 1)]
        cost += w["run4"] * run4 + self.steps(w["first"], load[0]) + self.steps(w["double"], double) + sum(self.steps(w["same"], n) for n in load)
        cost += self.steps(w["over"], load[noon - 1], self.limits[t][0]) + self.steps(w["over"], load[noon], self.limits[t][1])
        return cost, run4, day6

    def build(self):
        model, top = self.model, 10 ** 9
        costs, bans = {}, 0
        for t in self.names:
            costs[t], run4, day6 = self.teacher(t)
            bans += BAN_RUN4 * run4 + BAN_DAY6 * day6
        square = 0
        for i, e in enumerate(self.shared):
            k = model.NewIntVar(0, SHARED_MOST, f"dc_shared_{i}")
            model.Add(self.shared_unit * k == e)
            square += sum((2 * j - 1) * self.least(k, j) for j in range(1, SHARED_MOST + 1))
        total = sum(costs.values()) + bans + square + sum(e for es in self.kept.values() for e in es) - sum(self.credit.values())
        peak, tails = model.NewIntVar(0, top, "dc_peak"), 0
        for i, t in enumerate(self.names):
            over = costs[t] - self.base[t]
            model.Add(peak >= over)
            for j, (at, k) in enumerate(TAILS):
                z = model.NewIntVar(0, top, f"dc_tail_{j}_{i}")
                model.Add(z >= over - at)
                tails += k * z
        self.meta.update(policy_cost=costs, policy_total=total, policy_balance=total + PEAK * peak + tails, policy_worst=peak + bans, penalty=self)

    # ---- 채점: 배치와 원본의 공통 항목 값만 읽는다.
    def metrics(self, old, value):
        """원본 지표(old)에서 점수와 건수를 새 표로 바꾼다. 모델의 보조 변수는 믿지 않는다."""
        occupied = {t: set(self.fixed[t]) for t in self.names}
        for (pid, s), var in self.x.items():
            if self.owner.get(pid) in occupied and value(var):
                occupied[self.owner[pid]].add(self.at[s])
        teachers, bans = {}, [0, 0]
        for t in self.names:
            c, parts = self.items(t, occupied[t])
            raw, credit = sum(parts.values()), value(self.credit[t])
            runs = self.runs(occupied[t])
            daily = Counter(d for d, _p in occupied[t])
            teachers[t] = dict(old["teachers"][t], raw=raw, lower=0, credit=credit, cost=raw - credit, categories=parts, max_run=max(runs, default=0),
                               run4=sum(n >= 4 for n in runs), day6=sum(n >= 6 for n in daily.values()))
            bans[0] += BAN_RUN4 * c["run4"]
            bans[1] += BAN_DAY6 * c["day6"]
        shared = [value(e) // self.shared_unit for e in self.shared]
        globals_ = {k: sum(value(e) for e in es) for k, es in self.kept.items()}
        globals_.update(zip(BANS, bans), **{GYM: sum(k * k for k in shared)})
        burdens = [max(0, r["raw"] - self.base[t]) for t, r in teachers.items()]
        costs = sorted((r["cost"] for r in teachers.values()), reverse=True)
        total, worst = sum(costs) + sum(globals_.values()), max(burdens, default=0) + sum(bans)
        got = dict(old, total=total, balance=total + fairness(burdens), max_cost=worst, raw_total=sum(r["raw"] for r in teachers.values()),
                   top_sum=sum(costs[:old["top_k"]]), globals=globals_, teachers=teachers, run4=sum(r["run4"] for r in teachers.values()),
                   day6=sum(r["day6"] for r in teachers.values()), max_run=max((r["max_run"] for r in teachers.values()), default=0))
        for key, name in (("policy_total", "total"), ("policy_balance", "balance"), ("policy_worst", "max_cost")):
            if value(self.meta[key]) < got[name]:
                raise RuntimeError("벌점 독립 대조 실패: 모델 값이 배치에서 다시 계산한 점수보다 작습니다.")
        return got

    def runs(self, occupied):
        """점심에서 끊지 않은 연속 수업 길이(확정 규칙: 4연강은 점심을 끼어도 막는다)."""
        out = []
        for d in self.days:
            n = 0
            for p in range(1, self.last + 2):
                if (d, p) in occupied:
                    n += 1
                elif n:
                    out.append(n)
                    n = 0
        return out


def install(m):
    """불러온 시간표 모듈의 채점만 바꾼다. 원본 파일과 필수 조건은 그대로다."""
    build, measure, write = m.common_policy_model, m.policy_metrics, m.write_policy_candidate

    def common_policy_model(E, puzzles, bc, bt, candidates, slots, busy, cfg):
        model, x, meta = build(E, puzzles, bc, bt, candidates, slots, busy, cfg)
        # 원본 점수는 원본 대조에만 쓴다.
        meta["policy_original"] = {k: meta[k] for k in ("policy_cost", "policy_total", "policy_balance", "policy_worst")}
        Penalty(m, E, model, x, meta, puzzles, slots)
        return model, x, meta

    def policy_metrics(E, meta, solver, puzzles, x, slots):
        old = measure(E, dict(meta, **meta.get("policy_original", {})), solver, puzzles, x, slots)
        return meta["penalty"].metrics(old, lambda e: int(solver.Value(e))) if "penalty" in meta else old

    def write_policy_candidate(E, d, puzzles, x, result, meta, cfg, folder, identity):
        return write(E, d, puzzles, x, result, meta, cfg, folder, dict(identity, penalty=VERSION))

    m.original_policy_model = build
    m.common_policy_model, m.policy_metrics, m.write_policy_candidate = common_policy_model, policy_metrics, write_policy_candidate
