"""판만두와 같은 방식으로 계산 작업 하나를 별도 프로세스에서 돌린다.

작업 폴더에 `작업.json`을 쓰고 `python -m mandu.stem.worker 폴더`를 띄운다(판만두 서버가 하는 일과 같다).
- 출력은 그대로 화면에 보이고 `실행기록.txt`에 남는다.
- Ctrl+C 한 번: 중지 요청(찾아 둔 시간표는 저장하고 끝남). 두 번: 강제 종료.
- 결과는 작업 폴더의 `결과.json`과 `결과/` 폴더에 있다.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def default_workdir():
    return Path(os.environ.get("MANDOOPAPA_WORK") or (ROOT / "작업")).resolve()


def default_cores():
    """화면용으로 하나 남기고 최대 8개(판만두 자동 코어와 같은 상한)."""
    return max(1, min(8, (os.cpu_count() or 2) - 1))


def _new_folder(workdir, task):
    workdir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    for n in range(1000):
        folder = workdir / f"{stamp}_{task.replace('.', '_')}" if n == 0 else workdir / f"{stamp}_{task.replace('.', '_')}_{n}"
        try:
            folder.mkdir()
            return folder
        except FileExistsError:
            continue
    raise RuntimeError("작업 폴더를 만들 수 없습니다.")


def run_task(task, args, cores=1, workdir=None, echo=True):
    """작업 하나를 끝까지 돌린다. 반환: 결과.json 내용 + folder, returncode."""
    folder = _new_folder((Path(workdir).resolve() if workdir else default_workdir()), task)
    order = {"task": task, "cores": int(cores), "owner": "cli", "created": time.time(), "args": args}
    (folder / "작업.json").write_text(json.dumps(order, ensure_ascii=False, indent=1), encoding="utf-8")
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1")
    env["PYTHONPATH"] = str(ROOT) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    extra = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    proc = subprocess.Popen([sys.executable, "-B", "-m", "mandu.stem.worker", str(folder)], cwd=str(ROOT), env=env,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **extra)
    stops = 0
    with open(folder / "실행기록.txt", "w", encoding="utf-8") as log:
        log.write(f"# 작업 {task} · 코어 {cores} · 시작 {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        while True:
            try:
                raw = proc.stdout.readline()
                if not raw:
                    break
                line = raw.decode("utf-8", errors="replace").rstrip("\r\n")
                log.write(line + "\n")
                log.flush()
                if echo:
                    print(line, flush=True)
            except KeyboardInterrupt:
                stops += 1
                if stops == 1:
                    (folder / "중지요청").touch()
                    print("\n[중지] 중지 요청을 보냈습니다. 찾아 둔 결과를 저장하고 끝납니다. 바로 끝내려면 Ctrl+C를 한 번 더 누르세요.", flush=True)
                else:
                    proc.kill()
                    print("\n[중지] 강제로 끝냈습니다. 이번 작업의 결과는 없을 수 있습니다.", flush=True)
                    break
        stops_wait = 0
        while True:
            try:
                code = proc.wait()
                break
            except KeyboardInterrupt:
                stops_wait += 1
                if stops_wait == 1:
                    (folder / "중지요청").touch()
                    print("\n[중지] 중지 요청을 보냈습니다. 찾아 둔 결과를 저장하고 끝납니다. 바로 끝내려면 Ctrl+C를 한 번 더 누르세요.", flush=True)
                else:
                    proc.kill()
                    print("\n[중지] 강제로 끝냈습니다. 이번 작업의 결과는 없을 수 있습니다.", flush=True)
                    try:
                        code = proc.wait()
                    except KeyboardInterrupt:
                        code = proc.returncode
                    break
        try:
            proc.stdin.close()
        except OSError:
            pass
        log.write(f"# 끝 {time.strftime('%Y-%m-%d %H:%M:%S')} · 종료 코드 {code}\n")
    try:
        answer = json.loads((folder / "결과.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        answer = {"ok": False, "kind": "program", "error": "계산 프로세스가 결과를 남기지 않고 끝났습니다. 실행기록.txt를 보세요."}
    answer.update(folder=str(folder), returncode=code)
    return answer
