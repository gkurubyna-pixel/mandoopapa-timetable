"""W-102 벌점 실험 도구. 자료는 모두 가상이며 엔진 없이 작은 모델로 시험한다."""
import json
import random
import tempfile
import unittest
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from ortools.sat.python import cp_model as cp

from tests.engine.macro_12h import penalty_lab as L

DAYS = [1, 2, 3, 4, 5]


def one(*cells, limits=(2, 2)):
    return L.count({(1, p) for p in cells}, DAYS, 7, 4, limits)


class Count(unittest.TestCase):
    def pick(self, c, *names):
        return tuple(c[n] for n in names)

    def test_runs(self):
        names = ("run3", "lunch3", "run4", "run4am")
        self.assertEqual(self.pick(one(1, 2, 3), *names), (1, 0, 0, 0))
        self.assertEqual(self.pick(one(5, 6, 7), *names), (1, 0, 0, 0))
        self.assertEqual(self.pick(one(3, 4, 5), *names), (0, 1, 0, 0))
        self.assertEqual(self.pick(one(4, 5, 6), *names), (0, 1, 0, 0))
        self.assertEqual(self.pick(one(1, 2, 3, 4), *names), (2, 0, 1, 1))
        self.assertEqual(self.pick(one(2, 3, 4, 5), *names), (1, 1, 1, 0))
        self.assertEqual(self.pick(one(1, 2, 4, 5, 7), *names), (0, 0, 0, 0))

    def test_days_and_periods(self):
        c = one(1, 2, 3, 5, 6, 7)
        self.assertEqual(self.pick(c, "day5", "day6", "d0", "d45", "p1"), (1, 1, 4, 0, 1))
        same = L.count({(d, 4) for d in DAYS}, DAYS, 7)
        self.assertEqual(self.pick(same, "over4", "over5", "same", "d1"), (3, 0, 1, 5))
        self.assertEqual(L.count(set(), DAYS, 7)["d0"], 0)                            # 수업이 없는 교사는 저시수로 세지 않는다

    def test_tier(self):
        self.assertEqual([L.tier([20, 80, 800], n) for n in (-1, 0, 1, 3, 9)], [0, 0, 20, 800, 800])
        self.assertEqual(L.tier([], 3), 0)

    def test_owner_rules_outweigh_everything(self):
        """금지 항목 하나는 나머지 벌점을 다 합친 것보다 무겁다."""
        w, gym = L.OWNER, dict(shared=[3] * 24, all=20, cover=50)
        bad = L.count({(d, p) for d in DAYS for p in (1, 2, 3, 5)} , DAYS, 7)
        cost = L.teacher_cost(bad, w, 20, False)
        worst = L.total_score(dict(w, block4=0, block6=0), [bad] * 10, [cost] * 10, [0] * 10, gym, None)
        self.assertLess(worst, w["block4"])


class Model(unittest.TestCase):
    """배치를 고정하고 목적을 최소화한 값이 독립 재계산과 같아야 한다."""
    def lab(self, rng):
        lab, model = L.Lab.__new__(L.Lab), cp.CpModel()
        lab.model, lab.days, lab.last, lab.pa = model, DAYS, 7, 4
        lab.names, lab.fixed, lab.x, lab.cells = ["T0", "T1", "T2"], defaultdict(set), {}, {}
        lab.at = {(d - 1) * 7 + p: (d, p) for d in DAYS for p in range(1, 8)}
        slot = {v: k for k, v in lab.at.items()}
        want, lab.owner, lab.pids = {}, {}, defaultdict(list)
        for i, t in enumerate(lab.names):
            lab.cells[t] = defaultdict(list)
            cells = rng.sample(sorted(slot), (10, 18, 6)[i])
            lab.fixed[t] = set(cells[:(3, 5, 6)[i]])                                   # T2는 고정 일정만 있다
            for n, at in enumerate(cells[len(lab.fixed[t]):]):
                pid = f"{t}-{n}"
                lab.owner[pid] = t
                lab.pids[t].append(pid)
                for c in sorted(set(slot) - lab.fixed[t]):
                    lab.x[pid, slot[c]] = v = model.NewBoolVar("")
                    lab.cells[t][c].append(v)
                    model.Add(v == int(c == at))
                want[pid, slot[at]] = 1
        lab.weekly = {t: len(lab.fixed[t]) + len(lab.pids[t]) for t in lab.names}
        lab.pe, lab.limits = {"T0": True, "T1": False, "T2": False}, {"T0": (2, 2), "T1": (2, 3), "T2": (2, 2)}
        lab.E = SimpleNamespace(PE_SHARED_CLASS_HOUR_PENALTY=30, PE_ALL_SHARED_CLASS_PENALTY=10000)
        lab.gym = dict(shared=[rng.randrange(4) for _ in range(3)], all=rng.randrange(3), cover=rng.randrange(5))
        const = lambda v: model.NewIntVar(v, v, "")
        lab.shared, lab.all, lab.cover = [const(30 * k) for k in lab.gym["shared"]], [const(10000 * lab.gym["all"])], [const(5 * lab.gym["cover"])]
        lab.engine = dict(sum=rng.randrange(1000), balance=rng.randrange(1000))
        lab.meta = dict(policy_total=const(lab.engine["sum"]), policy_balance=const(lab.engine["balance"]))
        return lab, want

    def test_model_matches_recalculation(self):
        rng = random.Random(3)
        tables = [*L.NAMED.values(), *(dict(L.OFF, **v) for v in L.SINGLE.values()), dict(L.OWNER, caps={"lunch3": [0, 777], "d0+d1": [1, 55], "all": [0, 9]}),
                  *(L.jitter(rng)[0] for _ in range(12))]
        for n, w in enumerate(tables * 2):
            lab, want = self.lab(rng)
            lab.model.Minimize(lab.objective(w))
            sv = cp.CpSolver()
            sv.parameters.num_search_workers = 1
            self.assertEqual(sv.Solve(lab.model), cp.OPTIMAL)
            teachers = lab.read(want)[1]
            self.assertEqual(round(sv.ObjectiveValue()), lab.score(w, teachers, lab.gym, lab.engine)[0], (n, w))


class Plan(unittest.TestCase):
    def test_order_and_keys(self):
        jobs = L.plan(["a", "b"], randoms=20)
        keys = [j[0] for j in jobs]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual([k.split("/")[0] for k in dict.fromkeys(k.split("/")[0] for k in keys)], ["floor", "named", "cap", "random"])
        self.assertEqual(jobs, L.plan(["a", "b"], randoms=20))                       # 다시 시작해도 같은 실험이다
        for *_a, w, _s, _p, _seed, extra in jobs:
            if extra:
                self.assertEqual((w["block4"], w["block6"]), (L.OWNER["block4"], L.OWNER["block6"]))

    def test_resume_and_failure_are_logged(self):
        """실패한 회차도 기록하고, 다시 시작하면 끝난 실험은 건너뛴다."""
        made = []

        class Fake:
            returncode = 1

            def __init__(self, cmd, **_k):
                made.append(cmd)

            def communicate(self):
                return "", "가상 오류"
        with tempfile.TemporaryDirectory() as tmp, patch.object(L.subprocess, "Popen", Fake), patch.object(L, "busy", lambda: False), patch.object(L.time, "sleep"), patch("builtins.print"):
            for total in (10, 10):                                                     # 단일 항목 10종
                L.bench({"a": dict(path="x", semester=1)}, Path(tmp), datetime.now() + timedelta(hours=9), 2, 1, "floor/")
                rows = [json.loads(line) for line in (Path(tmp) / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
                self.assertEqual((len(rows), len(made)), (total, total))
            self.assertTrue(all("가상 오류" in r["error"] for r in rows))


if __name__ == "__main__":
    unittest.main()
