"""시간표 화면의 [편성 시작]이 띄우는 계산 프로세스. 원본 엔진 대신 판만두 알고리즘으로 계산한다.

원본 화면은 `python 만두_시간표만들기_4.0.py --engine-only ...`를 띄운다. `gui_bridge`가 그 명령을
`python engine_bridge.py --engine-only ...`로 바꾸고, 여기서는 판만두의 시간표 계산(timetable.solve)과 똑같이
1) 원본을 화면 없이 불러와 벌점표 D_clean을 끼우고(mandu.stem.programs)
2) 새 계산이면 빠른 시작(이동 배치 하나로 시작해 남은 시간을 블록 교환·합 수선에 씀),
   이어 계산이면 기존 배치 집중 개선으로(mandu.grapes.timetable.timetable_runs.run_search)
원본 엔진의 main을 부른다. 필수 조건과 검증은 원본 그대로다.
"""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _arg(argv, name):
    if name in argv:
        i = argv.index(name)
        if i + 1 < len(argv):
            return argv[i + 1]
    return None


def _drop(argv, name):
    """값이 있는 인자 하나를 뺀다."""
    if name not in argv:
        return list(argv)
    i = argv.index(name)
    return argv[:i] + argv[i + 2:]


def default_cores():
    return max(1, min(8, (os.cpu_count() or 2) - 1))


def plan(m, table, argv):
    """판만두 timetable.solve와 같은 규칙으로 (인자, focus, quick, 후보 수)를 정한다."""
    from mandu.grapes.timetable import timetable_repair, timetable_runs
    config = m.policy_config(table)
    if _arg(argv, "--budget-seconds"):        # 명령에 시간을 주면 그것이 기준(판만두도 작업의 시간을 쓴다)
        config = dict(config, total_seconds=int(_arg(argv, "--budget-seconds")))
    resume = bool(_arg(argv, "--start-from"))
    given = _arg(argv, "--candidate-count")
    partial = bool(m.read_json_sheet(table, m.PARTIAL_EDIT_SHEET, {}) or {})
    recommend = "--move-recommend" in argv
    smart = config["mode"] in timetable_repair.MODES
    focus = resume and given is None and smart
    quick = not resume and not partial and not recommend and given is None and smart and config["adoption"] == "policy"
    args = list(argv)
    if "--budget-seconds" not in args:
        args += ["--budget-seconds", str(int(config["total_seconds"]))]
    candidates = 1 if quick else timetable_runs.search_count(config, int(given) if given else None, resume)
    if candidates and given is None:
        args += ["--candidate-count", str(int(candidates))]
    if focus or quick:
        args += ["--search-strategy", "staged"]
    return config, args, focus, quick, candidates


def main(argv):
    from mandu.stem import programs, worker
    from mandu.grapes.timetable import timetable_runs

    m = programs.load("timetable")
    if "--engine-only" not in argv or "--check-only" in argv or not _arg(argv, "--table") or not _arg(argv, "--output"):
        sys.argv = ["engine"] + argv          # 입력 점검·도움말 등은 원본 엔진 그대로
        return m.main() or 0
    import openpyxl
    table = openpyxl.load_workbook(_arg(argv, "--table"))
    config, args, focus, quick, candidates = plan(m, table, argv)
    workers = int(_arg(argv, "--workers") or default_cores())
    if "--workers" not in args:
        args += ["--workers", str(workers)]
    worker.limit_cores(workers)
    output = Path(_arg(argv, "--output"))
    stop_file = _arg(argv, "--stop-file")
    print(f"[정보] 계산 방식: 판만두 알고리즘(벌점 D_clean-1){' · 빠른 시작' if quick else ' · 집중 개선' if focus else ''}", flush=True)
    before = {p.name for p in output.glob("비교_*")}      # 이번 실행 전부터 있던 후보 폴더는 건드리지 않는다
    begun = time.monotonic()
    sys.argv = ["engine"] + args
    code = timetable_runs.run_search(m, output, config, workers, candidates, focus=focus or quick, quick=quick)
    left = int(config["total_seconds"] - (time.monotonic() - begun))
    stopped = bool(stop_file and Path(stop_file).exists())
    if quick and code == 3 and left > 0 and not stopped:
        # 빠른 시작이 첫 시간표를 못 찾으면 판만두처럼 남은 시간으로 원래 방식(후보 비교)을 다시 돈다
        for failed in output.glob("비교_*"):
            if failed.name not in before:
                failed.rename(failed.with_name("처음_" + failed.name))
        base = _drop(_drop(_drop(args, "--candidate-count"), "--budget-seconds"), "--search-strategy")
        sys.argv = ["engine"] + base + ["--budget-seconds", str(left)]
        code = timetable_runs.run_search(m, output, dict(config, total_seconds=left), workers, None)
    return code or 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
