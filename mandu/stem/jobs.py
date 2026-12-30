"""작업 대기열. 계산마다 프로세스를 따로 띄워 한 건의 취소·오류가 다른 계산에 번지지 않게 한다."""
from . import contracts
import json
import os
from mandu.stem import device
import subprocess
import sys
import threading
import time
import uuid
from pathlib import Path

from . import disk

ROOT = Path(__file__).resolve().parents[2]
WAITING, RUNNING, DONE, FAILED, CANCELLED = "대기", "계산 중", "완료", "실패", "취소"
INTERRUPTED = "중단"        # 서버가 꺼질 때 끝나지 않은 작업(다시 켠 뒤 보임). 결과는 없다


def _read_answer(path):
    """결과.json을 읽는다. 없거나 깨졌으면 None(계산이 끝났는데 '계산 중'으로 남지 않게 한다)."""
    try:
        answer = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(answer, dict) or "ok" not in answer:
        return None
    return None if answer["ok"] and "value" not in answer else answer


def _write_json(path, data):
    disk.write_json(path, data, indent=1, default=str)


class Job:
    def __init__(self, folder, task, cores, owner):
        self.id = folder.name
        self.folder, self.task, self.cores, self.owner = folder, task, cores, owner
        self.auto_cores = False
        self.state, self.percent, self.stage = WAITING, 0.0, ""
        self.value = self.error = self.error_kind = None
        self.stopped = False
        self._stop_requested = False
        self.created, self.started, self.ended = time.time(), None, None
        self.log = []
        self.process = None
        self.finished = threading.Event()

    def wait(self, timeout=None):
        if not self.finished.wait(timeout):
            raise TimeoutError(f"{self.task} 작업이 아직 끝나지 않았습니다.")
        return self


class JobManager:
    """cores개 코어 안에서 여러 작업을 차례로 돌린다. 먼저 넣은 작업부터 시작한다."""

    def __init__(self, folder, cores=None):
        self.folder = Path(folder).resolve()
        self.folder.mkdir(parents=True, exist_ok=True)
        self.cores = cores or max(1, (device.cpu_count() or 2) - 1)      # 화면용으로 하나 남긴다
        self.jobs = {}
        self._queue = []
        self._lock = threading.RLock()
        self._restore()

    def _restore(self):
        """작업 폴더에 남은 지난 작업을 목록에 다시 올린다(T-006: 서버를 다시 켜도 작업 목록 유지).

        결과.json이 있으면 그 결과로, 없으면 '중단'으로 둔다. 다시 계산하지 않는다.
        """
        for folder in sorted(self.folder.iterdir()):
            self.load(folder)

    def load(self, folder):
        """작업 폴더 하나를 목록에 올린다. 작업 폴더가 아니거나 읽을 수 없으면 None."""
        order_file = folder / "작업.json"
        if not folder.is_dir() or not order_file.exists():
            return None
        try:
            order = json.loads(order_file.read_text(encoding="utf-8"))
        except ValueError:
            return None
        job = Job(folder, order.get("task", ""), int(order.get("cores", 1)), order.get("owner", ""))
        job.created = order.get("created", order_file.stat().st_mtime)
        if not self._load_answer(job):
            job.state, job.ended = INTERRUPTED, None
            job.finished.set()
        self.jobs[job.id] = job
        return job

    def refresh(self, job):
        """'중단'으로 올린 작업이 지난 서버의 계산 프로세스가 늦게 남긴 결과를 갖게 되었으면 반영한다."""
        with self._lock:
            if job.state == INTERRUPTED:
                self._load_answer(job)
        return job

    @staticmethod
    def _load_answer(job):
        path = job.folder / "결과.json"
        answer = _read_answer(path)
        if answer is None:
            return False
        job.stopped = answer.get("stopped", False)
        if answer.get("ok"):
            job.state, job.value, job.percent = DONE, answer["value"], 100.0
        else:
            job.state = CANCELLED if job.stopped else FAILED
            job.error, job.error_kind = answer.get("error"), answer.get("kind")
        job.ended = path.stat().st_mtime
        job.finished.set()
        return True

    def submit(self, task, cores=1, owner="", **args):
        folder = self.folder / f"{time.strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
        folder.mkdir()
        job = Job(folder, task, max(1, min(int(cores), self.cores)), owner)
        job.auto_cores = task in contracts.AUTO and cores == 0
        if job.auto_cores:
            # 8워커까지는 기다린다. 작은 서버에서는 서버 상한을 따른다.
            job.cores = min(8, self.cores)
        order = {"task": task, "cores": job.cores, "owner": owner, "created": job.created, "args": args}
        _write_json(folder / "작업.json", order)
        with self._lock:
            self.jobs[job.id] = job
            self._queue.append(job)
            self._start_waiting()
        return job

    def cancel(self, job_id, force_after=60):
        """멈춘다. 계산은 그때까지 찾은 최선 결과를 저장하고 끝나며, force_after초 안에 끝나지 않으면 강제로 끝낸다."""
        with self._lock:
            job = self.jobs[job_id]
            if job.state == WAITING:
                self._queue.remove(job)
                job.state, job.ended, job.stopped = CANCELLED, time.time(), True
                job.error = "시작 전에 취소했습니다."
                answer = {"ok": False, "kind": "cancel", "error": job.error, "stopped": True}
                try:
                    _write_json(job.folder / "결과.json", answer)  # 다시 켜도 '취소'(W-009 ⑥)
                except OSError:
                    job.error += " 결과.json을 저장하지 못했습니다."
                job.finished.set()
                return
            if job.state != RUNNING:
                return
            job._stop_requested = True
            try:
                (job.folder / "중지요청").touch()
            except OSError:
                job.error = "중지요청 파일을 만들지 못했습니다."

        def force():
            if not job.finished.wait(force_after):
                job.process.kill()
        threading.Thread(target=force, daemon=True).start()

    def close(self):
        """서버를 끝낼 때: 남은 작업을 모두 멈춘다."""
        with self._lock:
            active = [j for j in self.jobs.values() if not j.finished.is_set()]
            for job in active:
                try:
                    self.cancel(job.id, force_after=20)
                except Exception:
                    job.error = f"{job.error or ''} 종료 중 작업을 취소하지 못했습니다.".strip()
        for job in active:
            job.finished.wait(30)

    def _start_waiting(self):
        used = sum(j.cores for j in self.jobs.values() if j.state == RUNNING)
        while self._queue and used + self._queue[0].cores <= self.cores:
            job = self._queue.pop(0)
            if job.auto_cores:
                # 대기열 잠금 안에서 실제 시작 시점의 잔여량을 배정한다.
                job.cores = min(10, self.cores - used)
                path = job.folder / "작업.json"
                try:
                    order = json.loads(path.read_text(encoding="utf-8"))
                    order["cores"] = job.cores
                    _write_json(path, order)
                except (OSError, ValueError, TypeError):
                    job.state, job.ended = FAILED, time.time()
                    job.error, job.error_kind = "작업.json을 갱신하지 못했습니다.", "program"
                    job.finished.set()
                    continue
            job.state, job.started = RUNNING, time.time()
            environment = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1")
            flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            try:
                job.process = subprocess.Popen([sys.executable, "-m", "mandu.stem.worker", str(job.folder)], cwd=ROOT, env=environment,
                                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                               text=True, encoding="utf-8", errors="replace", creationflags=flags)
            except OSError:
                # 시작하지 못한 작업이 '계산 중'으로 남아 뒤의 대기까지 막지 않게 한다.
                job.state, job.ended = FAILED, time.time()
                job.error, job.error_kind = "계산 프로세스를 시작하지 못했습니다. 다시 실행하세요.", "program"
                job.finished.set()
                continue
            used += job.cores
            threading.Thread(target=self._follow, args=(job,), daemon=True).start()

    def _follow(self, job):
        for line in job.process.stdout:
            line = line.rstrip()
            if line.startswith("[진행률]"):
                try:
                    percent, stage, _rest = line.split("]", 1)[1].strip().split("|")
                    job.percent, job.stage = float(percent), stage
                except ValueError:
                    pass
            job.log.append(line)
            del job.log[:-500]
        job.process.wait()
        job.process.stdin.close()
        job.process.stdout.close()
        answer = _read_answer(job.folder / "결과.json")
        with self._lock:
            if answer is None or (not answer["ok"] and not isinstance(answer.get("error"), str)):
                stopped = job._stop_requested
                error = "계산 프로세스가 결과를 남기지 못하고 끝났습니다."
                try:
                    stopped = stopped or (job.folder / "중지요청").exists()
                except OSError:
                    error += " 중지요청 파일을 확인하지 못했습니다."
                answer = {"ok": False, "kind": "program", "error": error, "stopped": stopped}
            job.stopped = answer.get("stopped", False)
            if answer["ok"]:
                job.state, job.value, job.percent = DONE, answer["value"], 100.0
            else:
                job.state = CANCELLED if job.stopped else FAILED
                error = answer["error"]
                trace = answer.get("trace")
                if trace:
                    try:
                        (job.folder / "오류.txt").write_text(trace, encoding="utf-8")
                    except (OSError, TypeError, UnicodeError):
                        error += " 오류.txt를 저장하지 못했습니다."
                job.error = f"{error} {job.error}".strip() if job.error else error
                job.error_kind = answer.get("kind")
            job.ended = time.time()
            job.finished.set()
            self._start_waiting()
