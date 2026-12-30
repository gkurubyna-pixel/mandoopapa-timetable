"""W-123 D_clean 벌점. 밤샘 실험 도구(penalty_lab)를 독립 채점기로 쓴다. 자료는 모두 가상이다."""
import json
import random
import unittest
from types import SimpleNamespace

from ortools.sat.python import cp_model as cp

try:                                     # 공개판에는 웹 화면의 개인정보 규칙이 없다
    from mandu.grapes.privacy import privacy
except ImportError:
    privacy = None

from mandu.stem import programs, redact, timetable_penalty as P
from tests.engine.macro_12h import penalty_lab as L

DAYS = [1, 2, 3, 4, 5]
SLOTS = [dict(slot_id=(d - 1) * 7 + p, day=d, period=p) for d in DAYS for p in range(1, 8)]
SAME = lambda _key, v: v


def school(rng, level=SAME, pin=True):
    """교사 셋의 작은 모델. pin이면 배치를 고정한다."""
    model, x, want, details, puzzles = cp.CpModel(), {}, {}, {}, []
    for i, t in enumerate(("T0", "T1", "T2")):
        cells = rng.sample([s["slot_id"] for s in SLOTS], (12, 20, 6)[i])
        fixed = cells[:(3, 5, 6)[i]]
        details.update({(t, s): [dict(source="회의")] for s in fixed})
        for n, at in enumerate(cells[len(fixed):]):
            pid = f"{t}-{n}"
            puzzles.append(dict(id=pid, teacher=t, pe=t == "T0"))
            for s in SLOTS:
                if s["slot_id"] not in fixed:
                    x[pid, s["slot_id"]] = v = model.NewBoolVar("")
                    if pin:
                        model.Add(v == int(s["slot_id"] == at))
            want[pid, at] = 1
    const = lambda v: model.NewIntVar(v, v, "")
    gym = dict(shared=[rng.randrange(4) for _ in range(3)], all=2, cover=rng.randrange(5))
    limits = {"T0": 2, "T1": 3, "T2": 2}
    m = SimpleNamespace(opportunity_limit=lambda E, t, p, *a: limits[t] if p == 5 else 2)
    E = SimpleNamespace(TEACHER_FIXED_DETAILS=details, FACILITY_RULES=[dict(avoid=True)], facility_match_puzzle=lambda r, p: p["pe"],
                        PE_SHARED_CLASS_HOUR_PENALTY=30, level_weight=level)
    names = ("T0", "T1", "T2")
    meta = dict(policy_W=dict(pa=4), teacher_original_penalty_vars=dict.fromkeys(names), policy_busy={}, policy_bt={}, policy_credit={t: const(7) for t in names},
                policy_globals={"체육관 약한 동시수업": [const(30 * k) for k in gym["shared"]], "체육관 전체 동시수업": [const(20000)],
                                "교과군 대강": [const(5 * gym["cover"])], "학기간 교시 경험 교대": [const(-11)]})
    pen = P.Penalty(m, E, model, x, meta, puzzles, SLOTS)
    return SimpleNamespace(model=model, x=x, want=want, meta=meta, pen=pen, gym=gym, limits=limits, details=details, names=names,
                           old=dict(top_k=1, teachers={t: dict(protected=0) for t in names}))


def oracle(s, chosen):
    """실험 도구의 계산만으로 구한 D_clean 점수."""
    at, weekly, costs, base, rows = {i["slot_id"]: (i["day"], i["period"]) for i in SLOTS}, {}, [], [], []
    for t in s.names:
        fixed = {at[c] for n, c in s.details if n == t}
        occ = fixed | {at[c] for pid, c in chosen if pid.startswith(t)}
        lim = (2, s.limits[t])
        n = len(fixed) + sum(pid.startswith(t) for pid, _c in chosen)
        rows.append(L.count(occ, DAYS, 7, 4, lim))
        costs.append(L.teacher_cost(rows[-1], L.CLEAN, n, t == "T0"))
        base.append(L.teacher_cost(L.count(fixed, DAYS, 7, 4, lim), L.CLEAN, n, t == "T0", low=False))
    return L.total_score(L.CLEAN, rows, costs, base, s.gym, None) - 11 - 21, rows


class Score(unittest.TestCase):
    def test_table_is_the_approved_one(self):
        w = L.NAMED["D_clean"]
        self.assertEqual((P.RUN4, P.LUNCH3, P.RUN3, P.PE_PERCENT, P.DAY5, P.BAN_RUN4, P.BAN_DAY6, P.PEAK),
                         tuple(w[k] for k in ("w4", "lunch3", "w3", "pe", "day5", "block4", "block6", "fair_max")))
        for mine, key in ((P.LOW, "low_n"), (P.LOW_LIGHT, "low_l"), (P.FIRST, "first"), (P.OVER, "over"), (P.DOUBLE, "d45"), (P.SAME, "same")):
            self.assertEqual(list(mine), w[key])
        self.assertEqual([list(x) for x in P.TAILS], w["tiers"])
        self.assertEqual((w["multi"], w["all"], w["shared"], w["k2"], w["cover"]), ([0], 0, 30, 1, 5))

    def test_model_metrics_and_experiment_agree(self):
        rng = random.Random(5)
        for n in range(40):
            s = school(rng)
            for key, name in (("policy_balance", "balance"), ("policy_total", "total"), ("policy_worst", "max_cost")):
                model = s.model.Clone()
                model.Minimize(s.meta[key])
                sv = cp.CpSolver()
                sv.parameters.num_search_workers = 1
                self.assertEqual(sv.Solve(model), cp.OPTIMAL)
                got = s.pen.metrics(s.old, lambda e: int(sv.Value(e))) if key == "policy_balance" else self.loose(s, sv, key)
                self.assertEqual(int(sv.Value(s.meta[key])), got[name], (n, key))
                if key == "policy_balance":
                    want, rows = oracle(s, s.want)
                    self.assertEqual(got["balance"], want)
                    self.assertEqual(got["total"], got["raw_total"] - sum(r["credit"] for r in got["teachers"].values()) + sum(got["globals"].values()))
                    self.assertEqual(got["run4"] > 0, sum(c["run4"] for c in rows) > 0)
                    self.assertNotIn("체육관 전체 동시수업", got["globals"])

    def loose(self, s, sv, key):
        """최소화하지 않은 목적은 실제보다 클 수만 있으므로 대조가 막지 않아야 한다."""
        return s.pen.metrics(s.old, lambda e: int(sv.Value(e)))

    def test_feasible_solution_without_objective_is_scored_from_the_layout(self):
        s = school(random.Random(8))
        sv = cp.CpSolver()
        sv.Solve(s.model)
        self.assertEqual(s.pen.metrics(s.old, lambda e: int(sv.Value(e)))["balance"], oracle(s, s.want)[0])

    def test_understated_model_value_is_rejected(self):
        s = school(random.Random(8))
        sv = cp.CpSolver()
        sv.Solve(s.model)
        bad = lambda e: 0 if e is s.meta["policy_total"] else int(sv.Value(e))
        with self.assertRaisesRegex(RuntimeError, "독립 대조 실패"):
            s.pen.metrics(s.old, bad)

    def test_lunch_does_not_break_four_in_a_row(self):
        s = school(random.Random(1))
        self.assertEqual(s.pen.runs({(1, p) for p in (3, 4, 5, 6)} | {(2, 1), (2, 2), (2, 7)}), [4, 2, 1])

    def test_bans_ignore_level_but_other_items_follow_it(self):
        s = school(random.Random(3), level=lambda key, v: 0 if key == "t_consec" else v)
        occ = {(1, p) for p in range(2, 8)}
        parts = s.pen.items("T1", occ)[1]
        self.assertEqual((parts["4연강"], parts["점심 낀 3연강"], parts["3연강"]), (0, 0, 0))
        self.assertGreater(parts["하루 5시간 이상"], 0)
        self.assertTrue(P.BAN_DAY6 > P.BAN_RUN4 > 0)


class Installed(unittest.TestCase):
    def test_hooks(self):
        m = programs.load("timetable")
        self.assertIsNot(m.common_policy_model, m.original_policy_model)
        self.assertEqual({m.common_policy_model.__module__, m.policy_metrics.__module__}, {"mandu.stem.timetable_penalty"})

    @unittest.skipIf(privacy is None, "공개판에는 웹 화면 개인정보 규칙이 없다")
    def test_result_labels_pass_the_privacy_check_but_names_do_not(self):
        rule = privacy.CellRule(["화학"], ["교사1"])
        self.assertEqual([x for x in P.LABELS if not rule.ok(x)], [])
        for bad in ("홍길동 연강", "점심 낀 홍길동", "D_clean-홍길동", "체육관 홍길동 가중"):
            self.assertFalse(rule.ok(bad), bad)

    def test_new_details_never_reach_the_browser(self):
        value = dict(file="job:a:b", students=0, student_issues=[], student_issue_kinds={}, penalty="D_clean-1",
                     heavy=dict(run4=1, day6=0, lunch3=2, balance=1145442, globals={"4연강 금지": 1000000}))
        text = json.dumps(redact.result_value("timetable.solve", value), ensure_ascii=False)
        for secret in ("1145442", "1000000", "금지"):
            self.assertNotIn(secret, text)


if __name__ == "__main__":
    unittest.main()
