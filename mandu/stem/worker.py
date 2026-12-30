"""계산 프로세스. `python -m mandu.stem.worker 작업폴더` — mandu.stem.jobs가 실행한다.

작업폴더/작업.json을 읽어 계산하고 작업폴더/결과.json을 남긴다. 진행률은 원본 시간표 엔진과 같은
'[진행률] 퍼센트|단계|' 형식으로 화면에 쓴다.
"""
from .device import prefer_performance_cores
import json
import os
import sys
import threading
import time
import traceback
from pathlib import Path

from . import disk

ORPHAN_GRACE = 90      # 서버가 사라진 뒤 마무리 저장을 기다리는 시간(초)


class Context:
    def __init__(self, folder):
        self.out = folder / "결과"
        self.out.mkdir(exist_ok=True)
        self.stop_file = folder / "중지요청"
        self.stop = threading.Event()
        self._callbacks = []

    def progress(self, percent, stage):
        print(f"[진행률] {float(percent):.1f}|{str(stage).replace('|', '/')}|", flush=True)

    def on_stop(self, callback):
        self._callbacks.append(callback)

    def watch(self):
        """중지 요청이 오면 계산에 알린다."""
        while not self.stop.is_set() and not self.stop_file.exists():
            self.stop.wait(0.2)
        self.stop.set()
        while True:             # 다음 계산 단계가 취소 표시를 지우는 원본이 있어 끝날 때까지 되풀이한다
            for callback in list(self._callbacks):
                callback()
            time.sleep(0.5)

    def watch_parent(self):
        """서버가 끝나면 표준 입력이 닫힌다 → 멈추고, 그래도 남으면 스스로 끝낸다."""
        sys.stdin.read()
        try:
            self.stop_file.touch()
        except OSError:
            pass
        self.stop.set()
        time.sleep(ORPHAN_GRACE)
        os._exit(4)


def limit_cores(cores):
    """원본에 '8개 사용'으로 고정된 곳까지 포함해, 이 프로세스의 모든 OR-Tools 계산을 cores개로 제한한다."""
    from ortools.sat.python import cp_model

    def wrap(original):
        def solve(self, *args, **kwargs):
            p = self.parameters
            for name in ("num_workers", "num_search_workers"):
                value = getattr(p, name)
                if value > cores:
                    setattr(p, name, cores)
            if not p.num_workers and not p.num_search_workers:      # 0 = 모든 코어
                p.num_workers = cores
            return original(self, *args, **kwargs)
        return solve

    for name in ("solve", "Solve"):
        setattr(cp_model.CpSolver, name, wrap(getattr(cp_model.CpSolver, name)))


def main(folder):
    folder = Path(folder).resolve()
    order = json.loads((folder / "작업.json").read_text(encoding="utf-8"))
    ctx = Context(folder)
    prefer_performance_cores()
    # Windows에서는 stdin 대기 중 NumPy DLL 초기화가 멈출 수 있어 먼저 로드한다.
    limit_cores(int(order["cores"]))
    threading.Thread(target=ctx.watch_parent, daemon=True).start()
    threading.Thread(target=ctx.watch, daemon=True).start()
    from .tasks import CheckCounts, find
    work = find(order["task"])
    import inspect
    args = dict(order["args"])
    if "cores" in inspect.signature(work).parameters and "cores" not in args:
        args["cores"] = int(order["cores"])     # 작업에 정한 코어 수를 계산 함수(시간표 엔진 등)까지 전한다(W-012 P2-1)
    try:
        answer = {"ok": True, "value": work(ctx, **args)}
    except CheckCounts as exc:
        # 확인 전에는 결과 파일이 없다. 사용자에게 과목별 집계만 돌려준다.
        answer = {"ok": True, "value": {"small_courses": exc.rows}}
    except ValueError as exc:            # 원본 프로그램도 입력 문제를 ValueError로 알린다
        answer = {"ok": False, "kind": "input", "error": str(exc), "trace": traceback.format_exc()}
    except Exception as exc:
        answer = {"ok": False, "kind": "program", "error": f"{type(exc).__name__}: {exc}", "trace": traceback.format_exc()}
    if not answer["ok"]:                # 겸임·강사 이름은 작업 기록에도 남기지 않는다(T-024)
        from .redact import hide_staff
        answer.update(error=hide_staff(answer["error"]), trace=hide_staff(answer["trace"]))
    answer["stopped"] = ctx.stop.is_set() or ctx.stop_file.exists()        # 0.2초마다 보는 watch보다 계산이 먼저 끝날 수 있다(W-198)
    temp = folder / "결과.tmp"
    temp.write_text(json.dumps(answer, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    disk.swap(temp, folder / "결과.json")
    return 0 if answer["ok"] else 1


if __name__ == "__main__":
    code = main(sys.argv[1])
    sys.stdout.flush()
    os._exit(code)                      # 표준 입력을 읽는 스레드가 남아 있어도 바로 끝낸다
