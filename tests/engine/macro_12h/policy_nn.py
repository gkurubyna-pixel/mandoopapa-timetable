"""Pure-Python online contextual neural policy + PBT genome evolution.

Zero external ML dependencies, <0.1ms per decision, zero CPU contention with CP-SAT.
Strictly keeps legacy/ penalty formulas, hard constraints, and verification untouched.
"""
from collections import Counter
import copy
import math
import random

# 12 structured actions = 4 neighborhood operators x 3 (quota_seconds, scale_mode)
OPERATORS = ("random_classes", "conflict_classes", "day_pair", "teacher_cluster")
PROFILES = (
    ("fast", 2.0, 0),   # quick local repair
    ("mid", 4.0, 1),    # balanced depth
    ("deep", 6.5, 2),   # deeper chain swaps (especially for day_pair / teacher_cluster)
)
ACTIONS = [(op_i, prof_i) for op_i in range(len(OPERATORS)) for prof_i in range(len(PROFILES))]
STATE_DIM = 8  # [bias, total_norm, run3_norm, lunch_norm, run4_norm, day6_norm, misses_norm, elapsed_ratio]


def default_genomes():
    """Initial generation-1 population (3 distinct behavioral priors)."""
    return [
        {
            "name": "NN_balanced",
            "lr": 0.06,
            "ucb_c": 0.45,
            "decay": 0.94,
            "stall_limit": 10,
            "full_quota": 12.0,
            "quota_scale": 1.0,
            "op_bias": [0.0, 0.1, 0.2, 0.15],
        },
        {
            "name": "NN_deep_day",
            "lr": 0.08,
            "ucb_c": 0.55,
            "decay": 0.92,
            "stall_limit": 8,
            "full_quota": 15.0,
            "quota_scale": 1.25,
            "op_bias": [-0.05, 0.05, 0.35, 0.25],
        },
        {
            "name": "NN_fast_explore",
            "lr": 0.10,
            "ucb_c": 0.65,
            "decay": 0.90,
            "stall_limit": 14,
            "full_quota": 10.0,
            "quota_scale": 0.85,
            "op_bias": [0.15, 0.2, 0.15, 0.1],
        },
    ]


def mutate_genome(genome, rng, gen_idx, slot_idx):
    """Create a mutated child genome for the next PBT generation."""
    g = copy.deepcopy(genome)
    g["name"] = f"NN_G{gen_idx}_C{slot_idx}"
    g["lr"] = round(min(0.20, max(0.02, g["lr"] * rng.uniform(0.75, 1.30))), 4)
    g["ucb_c"] = round(min(1.00, max(0.15, g["ucb_c"] * rng.uniform(0.75, 1.30))), 4)
    g["decay"] = round(min(0.98, max(0.82, g["decay"] + rng.uniform(-0.03, 0.03))), 4)
    g["stall_limit"] = int(min(18, max(5, g["stall_limit"] + rng.randint(-3, 3))))
    g["full_quota"] = round(min(20.0, max(6.0, g["full_quota"] + rng.uniform(-3.0, 3.0))), 2)
    g["quota_scale"] = round(min(1.60, max(0.65, g["quota_scale"] * rng.uniform(0.82, 1.22))), 3)
    g["op_bias"] = [round(min(0.8, max(-0.5, b + rng.uniform(-0.15, 0.15))), 3) for b in g["op_bias"]]
    return g


def crossover_genomes(g1, g2, rng, gen_idx, slot_idx):
    """Combine two parent genomes and apply mild mutation."""
    child = copy.deepcopy(g1)
    for k in ("lr", "ucb_c", "decay", "stall_limit", "full_quota", "quota_scale"):
        if rng.random() < 0.5:
            child[k] = g2[k]
    child["op_bias"] = [
        round((a + b) / 2.0, 3) for a, b in zip(g1["op_bias"], g2["op_bias"])
    ]
    return mutate_genome(child, rng, gen_idx, slot_idx)


def count_run_patterns(E, puzzles, slots, assignment, lunch_after=4):
    """Count teacher 3-in-a-row, lunch-crossing 3-in-a-row (3-4-5 / 4-5-6), 4-in-a-row, and day>=6."""
    at = {s["slot_id"]: (s["day"], s["period"]) for s in slots}
    occupied = {}
    for (t, s), details in E.TEACHER_FIXED_DETAILS.items():
        if any(d.get("source") in ("반별 이동수업", "이동수업 전체 교사", "회의") for d in details):
            occupied.setdefault(t, set()).add(at[s])
    bypid = {p["id"]: p for p in puzzles}
    for (pid, s), val in assignment.items():
        if val and pid in bypid:
            occupied.setdefault(bypid[pid]["teacher"], set()).add(at[s])

    run3 = 0
    lunch_run3 = 0
    run4 = 0
    day6 = 0
    days = sorted({d for d, _ in at.values()})
    for t, occ in occupied.items():
        for day in days:
            ps = sorted(p for d, p in occ if d == day)
            if len(ps) >= 6:
                day6 += 1
            pset = set(ps)
            # Check raw consecutive runs (ignoring lunch break to detect 3-4-5 / 4-5-6 crossing)
            if {3, 4, 5}.issubset(pset):
                lunch_run3 += 1
            if {4, 5, 6}.issubset(pset):
                lunch_run3 += 1
            # Standard runs (split at lunch_after, matching legacy policy_metrics)
            run = 0
            prev = -2
            for p in ps:
                if p != prev + 1 or prev == lunch_after:
                    if run >= 4:
                        run4 += 1
                    elif run == 3:
                        run3 += 1
                    run = 1
                else:
                    run += 1
                prev = p
            if run >= 4:
                run4 += 1
            elif run == 3:
                run3 += 1
    return {"run3": run3, "lunch_run3": lunch_run3, "run4": run4, "day6": day6}


class ContextualPolicyNN:
    """Lightweight 2-layer contextual neural policy with UCB exploration and online SGD."""

    def __init__(self, genome, seed=101, hidden_dim=10):
        self.genome = genome
        self.rng = random.Random(seed)
        self.n_actions = len(ACTIONS)
        self.hidden_dim = hidden_dim
        self.lr = float(genome.get("lr", 0.06))
        self.ucb_c = float(genome.get("ucb_c", 0.45))
        self.decay = float(genome.get("decay", 0.94))
        self.op_bias = list(genome.get("op_bias", [0.0, 0.0, 0.0, 0.0]))

        # Xavier-like small initialization
        s1 = 0.25 / math.sqrt(STATE_DIM)
        self.W1 = [[self.rng.uniform(-s1, s1) for _ in range(STATE_DIM)] for _ in range(hidden_dim)]
        s2 = 0.25 / math.sqrt(hidden_dim)
        self.W2 = [[self.rng.uniform(-s2, s2) for _ in range(hidden_dim)] for _ in range(self.n_actions)]
        self.b2 = [self.op_bias[op_i] for op_i, _ in ACTIONS]

        self.counts = [0.0] * self.n_actions
        self.last_used = [-999] * self.n_actions
        self.total_steps = 0

    def _forward(self, state):
        h = []
        for row in self.W1:
            z = sum(w * x for w, x in zip(row, state))
            h.append(math.tanh(z))
        q = []
        for a in range(self.n_actions):
            val = self.b2[a] + sum(w * hv for w, hv in zip(self.W2[a], h))
            q.append(val)
        return h, q

    def select(self, state, step_idx):
        # Ensure every operator is sampled early or when stale
        for a in range(self.n_actions):
            if self.counts[a] < 0.5:
                return a
        _, q = self._forward(state)
        total_n = max(1.0, sum(self.counts))
        best_a = 0
        best_score = -1e18
        for a in range(self.n_actions):
            bonus = self.ucb_c * math.sqrt(math.log1p(total_n) / max(0.25, self.counts[a]))
            if step_idx - self.last_used[a] >= 24:
                bonus += 0.25
            sc = q[a] + bonus + self.rng.uniform(0.0, 1e-4)
            if sc > best_score:
                best_score = sc
                best_a = a
        return best_a

    def update(self, state, action, reward, step_idx):
        self.total_steps += 1
        for a in range(self.n_actions):
            self.counts[a] *= self.decay
        self.counts[action] += 1.0
        self.last_used[action] = step_idx

        h, q = self._forward(state)
        err = max(-2.0, min(2.0, reward - q[action]))
        # Backprop through action head + hidden layer (L2 weight decay 1e-3 for stability)
        w2_a = self.W2[action]
        self.b2[action] += self.lr * err
        dh = [0.0] * self.hidden_dim
        for j in range(self.hidden_dim):
            dh[j] = err * w2_a[j] * (1.0 - h[j] * h[j])
            w2_a[j] = w2_a[j] * 0.999 + self.lr * err * h[j]
        for j in range(self.hidden_dim):
            dj = dh[j]
            row = self.W1[j]
            for i in range(STATE_DIM):
                row[i] = row[i] * 0.999 + self.lr * dj * state[i]

    def export_weights(self):
        return {
            "genome": self.genome,
            "b2": [round(x, 4) for x in self.b2],
            "counts": [round(x, 3) for x in self.counts],
            "total_steps": self.total_steps,
        }


def make_state(total, start_total, patterns, misses, elapsed, budget):
    return [
        1.0,
        min(2.0, total / max(1.0, float(start_total))),
        min(2.0, patterns["run3"] / 40.0),
        min(2.0, patterns["lunch_run3"] / 20.0),
        min(2.0, patterns["run4"] / 10.0),
        min(2.0, patterns["day6"] / 10.0),
        min(2.0, misses / 12.0),
        min(1.0, elapsed / max(1.0, float(budget))),
    ]


def build_neighborhood(op_idx, scale_mode, best, puzzles, slots, classes, pool, index, rng):
    """Build fixed-assignment pin list for one of 4 neighborhood operators."""
    from mandu.grapes.timetable import timetable_repair as repair

    costs = best["metrics"]["teachers"]
    active = [key for key, v in best["assignment"].items() if v]
    teacher = {p["id"]: p["teacher"] for p in puzzles}
    day = {s["slot_id"]: s["day"] for s in slots}

    # Class count scales with profile (fast=2..3, mid=4..5, deep=6..8)
    count_table = ((2, 3), (4, 5), (6, 8))[scale_mode]
    n_cls = min(len(pool), count_table[index % len(count_table)])

    if op_idx == 0:  # random_classes (anchored on high-cost teacher)
        ranked = sorted(puzzles, key=lambda p: costs.get(p["teacher"], {}).get("cost", 0), reverse=True)
        anchor = classes[rng.choice(ranked[:max(2, len(ranked) // 5)])["id"]]
        chosen = {anchor, *rng.sample([c for c in pool if c != anchor], max(0, n_cls - 1))}
        return [(p, s) for p, s in active if classes[p] not in chosen]

    if op_idx == 1:  # conflict_classes (1-hop shared-teacher classes)
        ranked = sorted(puzzles, key=lambda p: costs.get(p["teacher"], {}).get("cost", 0), reverse=True)
        anchor = classes[rng.choice(ranked[:max(2, len(ranked) // 5)])["id"]]
        targets = {s for p, s in active if classes[p] == anchor}
        shared = {teacher[p] for p, s in active if classes[p] == anchor}
        weights = Counter(
            classes[p]
            for p, s in active
            if teacher[p] in shared and s in targets and classes[p] != anchor
        )
        others = [c for c in pool if c != anchor]
        rng.shuffle(others)
        others.sort(key=lambda c: weights[c], reverse=True)
        chosen = {anchor, *others[:max(0, n_cls - 1)]}
        return [(p, s) for p, s in active if classes[p] not in chosen]

    top = sorted(set(teacher.values()), key=lambda t: (-costs.get(t, {}).get("cost", 0), str(t)))
    if op_idx == 2:  # day_pair (2 days across all classes, great for 3-in-a-row & lunch-run3)
        days = list(dict.fromkeys(day.values()))
        load = Counter()
        target = rng.choice(top[:max(3, min(8, len(top)))])
        load.update(day[s] for p, s in active if teacher[p] == target)
        a = max(days, key=lambda d: load[d])
        b = rng.choice([d for d in days if d != a])
        return [(p, s) for p, s in active if day[s] not in (a, b)]

    # op_idx == 3: teacher_cluster (2..4 high-burden teachers + their same-day class slots)
    k_t = min(len(top), 2 + scale_mode)
    focus = rng.sample(top[:max(k_t, min(10, len(top)))], k_t)
    related = {(classes[p], day[s]) for p, s in active if teacher[p] in focus}
    return [(p, s) for p, s in active if (classes[p], day[s]) not in related]
