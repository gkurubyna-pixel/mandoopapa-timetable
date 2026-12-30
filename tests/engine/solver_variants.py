"""Experimental alternatives for the isolated benchmark only."""
from collections import Counter
from math import log1p, sqrt
import random
from time import monotonic


class Selector:
    def __init__(self):
        self.used = Counter()
        self.mass = Counter()
        self.reward = Counter()
        self.last = {}

    def pick(self, i):
        for k in range(4):
            if not self.used[k] or i-self.last[k] >= 16:
                return k
        total = sum(self.mass.values())
        return max(range(4), key=lambda k: self.reward[k]/self.mass[k] +
                   .6*sqrt(log1p(total)/self.mass[k]))

    def update(self, k, i, delta, elapsed):
        self.used[k] += 1
        self.last[k] = i
        for j in range(4):
            self.mass[j] *= .9
            self.reward[j] *= .9
        self.mass[k] += 1
        self.reward[k] += log1p(max(0, delta)/max(.5, elapsed))/log1p(500)


def neighborhood(k, best, puzzles, slots, classes, pool, index, rng):
    from mandu.grapes.timetable import timetable_repair as repair
    costs = best['metrics']['teachers']
    if k == 0:
        chosen = repair.choose_classes(puzzles, classes, pool, costs, index, rng)
    active = [key for key, v in best['assignment'].items() if v]
    teacher = {p['id']: p['teacher'] for p in puzzles}
    day = {s['slot_id']: s['day'] for s in slots}
    if k == 1:
        # Exchange targets are occupied periods in the anchor class.
        ranked = sorted(puzzles, key=lambda p: costs[p['teacher']]['cost'], reverse=True)
        anchor = classes[rng.choice(ranked[:max(2, len(ranked)//5)])['id']]
        targets = {s for p,s in active if classes[p] == anchor}
        shared = {teacher[p] for p,s in active if classes[p] == anchor}
        weights = Counter(classes[p] for p,s in active
                          if teacher[p] in shared and s in targets and classes[p] != anchor)
        others = [c for c in pool if c != anchor]
        rng.shuffle(others)
        others.sort(key=lambda c: weights[c], reverse=True)
        chosen = {anchor, *others[:repair.CLASS_COUNTS[index % 4]-1]}
    if k < 2:
        return [(p,s) for p,s in active if classes[p] not in chosen]
    top = sorted(set(teacher.values()), key=lambda t: (-costs[t]['cost'], str(t)))
    if k == 2:
        days = list(dict.fromkeys(day.values()))
        load = Counter()
        target = rng.choice(top[:5])
        load.update(day[s] for p,s in active if teacher[p] == target)
        a = max(days, key=lambda d: load[d])
        b = rng.choice([d for d in days if d != a])
        return [(p,s) for p,s in active if day[s] not in (a,b)]
    focus = rng.sample(top[:8], min(3,len(top)))
    related = {(classes[p],day[s]) for p,s in active if teacher[p] in focus}
    return [(p,s) for p,s in active if (classes[p],day[s]) not in related]


def search(variant, calls, trial, engine, model, x, meta, puzzles, slots,
           seconds, mode, seed, stop, initial, on_seed):
    from ortools.sat.python import cp_model
    from mandu.grapes.timetable import timetable_repair as repair
    rng = random.Random(seed)
    selector = Selector()
    classes = {p['id']: (p['grade'], p['class']) for p in puzzles}
    pool = sorted(set(classes.values()))
    args = x, meta, puzzles, slots
    start = monotonic()
    best, records = trial(engine, model, *args, repair.TRIAL_SECONDS, mode, seed,
                          stop, initial, on_seed)
    if best is None:
        raise RuntimeError('Starting assignment unavailable')
    misses = index = turn = 0
    while best['status'] != cp_model.OPTIMAL and not stop():
        t = monotonic()
        if t-start >= seconds-.5:
            break
        if misses >= 12:
            k = None
            pins = []
            misses = 0
        else:
            k = 1 if variant == 'B' else turn % 4 if variant == 'M1' else selector.pick(turn)
            pins = neighborhood(k, best, puzzles, slots, classes, pool, index, rng)
        sub = model.Clone()
        for key in pins:
            sub.Add(x[key] == 1)
        elapsed = monotonic()-start
        quota = min(repair.TRIAL_SECONDS if pins else 10., seconds-elapsed)
        if quota < .1 or stop():
            break
        result, rows = trial(engine, sub, *args, quota, mode, seed+7*index,
                             stop, best['assignment'])
        records.extend(rows)
        index += 1
        gain = best['key'][0]-result['key'][0] if result else 0
        if k is not None:
            calls[f'op{k}'] += 1
            calls[f'delta{k}'] += max(0,gain)
            if variant == 'M2':
                selector.update(k, turn, gain, monotonic()-t)
            turn += 1
        if gain > 0:
            if pins:
                result['status'] = cp_model.FEASIBLE
                result['solver'].bound = None
            result['last_improvement'] += elapsed
            best = result
            misses = 0
        elif not pins and result and result['status'] == cp_model.OPTIMAL and not gain:
            result['last_improvement'] = best['last_improvement']
            best = result
        else:
            misses += 1
    best.update(seconds=monotonic()-start, stages=records)
    if best['status'] != cp_model.OPTIMAL:
        best['end_reason'] = '사용자 중단' if stop() else '제한시간 종료'
    return best, records
