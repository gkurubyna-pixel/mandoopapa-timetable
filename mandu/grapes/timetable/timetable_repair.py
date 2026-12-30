"""이어 계산에서 고벌점 교사가 수업하는 반을 중심으로 일반수업을 재배치한다."""
import random
import time

MODES = ("balance", "sum")      # 개인 최대(worst)는 두 단계 탐색이라 원본을 그대로 쓴다
CLASS_COUNTS = (2, 3, 5, 8)
TRIAL_SECONDS = 2.0


def choose_classes(puzzles, classes, pool, costs, index, rng):
    # 교사별 수업 묶음 수에 비례해 선택한다. 나머지 반은 학년과 무관하게 섞는다.
    ranked = sorted(puzzles, key=lambda p: costs.get(p["teacher"], {}).get("cost", 0), reverse=True)
    anchor = classes[rng.choice(ranked[:max(2, len(ranked) // 5)])["id"]]
    count = min(len(pool), CLASS_COUNTS[index % len(CLASS_COUNTS)])
    return {anchor, *rng.sample([c for c in pool if c != anchor], count - 1)}


def optimize(original, engine, model, x, meta, puzzles, slots, seconds, mode, seed, stop,
             initial=None, on_seed=None):
    """원본 검증을 통과한 해만 다음 탐색의 기준으로 사용한다."""
    args = (x, meta, puzzles, slots)
    if not initial or seconds < 6 or mode not in MODES:
        return original(engine, model, *args, seconds, mode, seed, stop, initial, on_seed)
    classes = {p["id"]: (p["grade"], p["class"]) for p in puzzles}
    pool = sorted(set(classes.values()))
    if len(pool) < 3:
        return original(engine, model, *args, seconds, mode, seed, stop, initial, on_seed)

    from ortools.sat.python import cp_model

    rng = random.Random(seed)
    started = time.monotonic()
    best, records = original(engine, model, *args, TRIAL_SECONDS, mode, seed, stop, initial, on_seed)
    if not best:
        # 편성 조건이 바뀌어 출발본을 복원하지 못하면 남은 시간은 전체 탐색에 사용한다.
        left = seconds - (time.monotonic() - started)
        if stop() or left <= 0:
            return best, records
        result, steps = original(engine, model, *args, left, mode, seed, stop, initial, on_seed)
        if result:
            result["stages"] = records + steps
            result["last_improvement"] += seconds - left
        return result, records + steps

    index = misses = 0
    while best["status"] != cp_model.OPTIMAL and not stop():
        if time.monotonic() - started >= seconds - 0.5:
            break
        # 정체 시에는 학급 경계를 모두 열어 여러 반에 걸친 교환 기회를 준다.
        if misses >= 12:
            free = set(pool)
            misses = 0
        else:
            free = choose_classes(puzzles, classes, pool, best["metrics"]["teachers"], index, rng)
        limited = len(free) < len(pool)
        trial = model.Clone()
        if limited:
            for key, value in best["assignment"].items():
                if value and classes.get(key[0]) not in free:
                    trial.Add(x[key] == 1)
        elapsed = time.monotonic() - started
        quota = min(TRIAL_SECONDS if limited else 10.0, seconds - elapsed)
        if quota < 0.1 or stop():
            break
        result, steps = original(engine, trial, *args, quota, mode, seed + 7 * index,
                                 stop, best["assignment"])
        index += 1
        for row in steps:
            row["stage"] = f'{len(free)}개 반 개선 {index} · {row["stage"]}'
        records.extend(steps)
        if result and result["key"] < best["key"]:
            if limited:
                # 부분 문제의 최적성·하한을 전체 시간표의 증명으로 표시하지 않는다.
                result["status"] = cp_model.FEASIBLE
                result["solver"].bound = None
            result["last_improvement"] += elapsed
            result["completed_stage"] = steps[-1]["stage"]
            best = result
            misses = 0
        elif not limited and result and result["status"] == cp_model.OPTIMAL and result["key"] == best["key"]:
            result["last_improvement"] = best["last_improvement"]
            best = result
        else:
            misses += 1

    best["seconds"] = time.monotonic() - started
    best["stages"] = records
    if best["status"] != cp_model.OPTIMAL:
        best["end_reason"] = "사용자 중단" if stop() and time.monotonic() - started < seconds else "제한시간 종료"
    return best, records
