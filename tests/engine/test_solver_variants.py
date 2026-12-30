import random
import unittest

from .solver_variants import Selector, neighborhood


class Variants(unittest.TestCase):
    def test_exploration_and_discount(self):
        selector = Selector()
        seen = []
        for i in range(100):
            k = selector.pick(i)
            seen.append(k)
            selector.update(k, i, 5000 if k == 3 else 0, 1)
        self.assertEqual(seen[:4], [0,1,2,3])
        self.assertEqual(sum(selector.used.values()), 100)
        self.assertGreater(selector.used[3], selector.used[0])
        self.assertLess(sum(selector.mass.values()), 10)
        self.assertTrue(all(i >= 83 for i in selector.last.values()))

    def test_pins_only_active_and_day_pair(self):
        classes = {p:p//5 for p in range(50)}
        puzzles = [dict(id=p,teacher=p%7) for p in classes]
        slots = [dict(slot_id=d, day=d) for d in range(5)]
        best = dict(metrics=dict(teachers={t:dict(cost=t) for t in range(7)}),
                    assignment={(p,d):int(p%5 == d) for p in classes for d in range(5)})
        for k in range(4):
            pins = neighborhood(k,best,puzzles,slots,classes,list(range(10)),0,random.Random(1))
            self.assertTrue(all(best['assignment'][key] for key in pins))
            if k < 2:
                self.assertEqual(len(pins), 40)
            if k == 2:
                self.assertEqual(len(pins), 30)
                self.assertEqual(len({d for p,d in pins}), 3)
