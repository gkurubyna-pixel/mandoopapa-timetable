"""만두파파 시간표 명령줄 도구. `python -m mandoopapa 명령 ...`

명령
  doctor         설치 상태와 엔진 무결성을 한 번에 점검한다
  check-engine   엔진 파일이 공식 배포판과 같은지 본다
  demo           가상 학교로 정원시수 → 반편성 → 시간표 → 검증까지 끝까지 돌린다
  solve          .manduy 파일의 한 학기 시간표를 만든다
  verify         결과(.manduy)를 엔진과 따로 짠 검증기로 다시 센다
  report         문제 신고용 진단 보고서를 만든다(학생·교사 이름은 넣지 않는다)
  gui            원본 데스크톱 화면을 띄운다(PySide6 필요)
"""
import argparse
import importlib.metadata as md
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

from . import AUTHOR, __version__, integrity, runner

ROOT = runner.ROOT
GUI = {
    "sisu": "legacy/정원시수계산기_1.4.py",
    "placement": "legacy/만두_반편성_이동수업_5.0.py",
    "timetable": "legacy/만두_시간표만들기_4.0.py",
}
PACKAGES = ("ortools", "openpyxl", "pandas", "numpy", "msoffcrypto-tool", "cryptography", "protobuf", "PySide6")


def _print_engine_notice():
    text = integrity.notice()
    if text:
        print(text, flush=True)


def cmd_doctor(args):
    print(f"만두파파 시간표 {__version__} · 제작 {AUTHOR}")
    print(f"파이썬 {platform.python_version()} ({sys.executable})")
    print(f"운영체제 {platform.system()} {platform.release()} · {platform.machine()} · 코어 {os.cpu_count()}")
    bad = 0
    if not (3, 12) <= sys.version_info[:2] <= (3, 14):
        print("  [문제] 파이썬 3.12~3.14가 필요합니다(권장 3.12). 3.11 이하는 numpy, 3.15 이상은 계산 엔진(OR-Tools)이 지원하지 않습니다.")
        bad += 1
    for name in PACKAGES:
        optional = name == "PySide6"
        try:
            print(f"  {name:18} {md.version(name)}")
        except md.PackageNotFoundError:
            print(f"  {name:18} 없음" + (" (화면을 쓸 때만 필요)" if optional else "  ← 설치 필요"))
            if optional:
                print("  [주의] 화면(gui)을 쓰려면 PySide6가 필요합니다.")
            else:
                bad += 1
            continue
        if optional:
            try:
                __import__(name)
            except Exception as exc:
                print(f"  [문제] {name}가 설치되어 있지만 불러오지 못합니다: {exc}")
                bad += 1
    result = integrity.check()
    if result["official"]:
        print(f"엔진: 공식 배포판과 같음 ({result['engine']})")
    else:
        print(integrity.notice(result))
        if result["error"] or result["missing"]:        # 엔진 파일이 없으면 돌지 않는다(고친 것은 알리기만)
            print("  [문제] 엔진 파일이 빠졌거나 목록을 읽지 못했습니다. 배포판을 다시 내려받아 푸세요.")
            bad += 1
    work = runner.default_workdir()
    try:
        work.mkdir(parents=True, exist_ok=True)
        probe = work / ".쓰기확인"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        print(f"작업 폴더: {work}")
    except OSError as exc:
        print(f"  [문제] 작업 폴더에 쓸 수 없습니다: {work} ({exc})")
        bad += 1
    print("점검 결과: " + ("이상 없음" if not bad else f"문제 {bad}개"))
    return 0 if not bad else 1


def cmd_check_engine(args):
    result = integrity.check()
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    elif result["official"]:
        print(f"공식 배포판과 같습니다. ({result['engine']}, 파일 {len(integrity.load_manifest()['files'])}개)")
    else:
        print(integrity.notice(result))
    return 0 if result["official"] else 1


def _step(task, args, cores=1, workdir=None):
    print(f"\n=== {task} ===", flush=True)
    answer = runner.run_task(task, args, cores=cores, workdir=workdir)
    if not answer.get("ok"):
        print(f"[실패] {task}: {answer.get('error')}\n  작업 폴더: {answer['folder']}", flush=True)
        raise SystemExit(1)
    return answer["value"], answer["folder"]


def cmd_demo(args):
    from .examples import School
    _print_engine_notice()
    base = (Path(args.workdir) if args.workdir else runner.default_workdir() / "가상학교").resolve()
    base.mkdir(parents=True, exist_ok=True)
    school = School(base, ["화학", "물리학", "생명과학", "지구과학"], pick=2, classes=4)
    plan, _ = _step("sisu.import", {"curriculum": str(school.curriculum()), "settings": school.settings,
                                    "staff": school.staff}, workdir=base)
    files, _ = _step("placement.import", {"students": str(school.students(grade=2)),
                                          "settings": school.placement(grade=2)}, workdir=base)
    files, _ = _step("placement.solve", {"placements": files["files"], "seconds": 5, "seed": 1}, workdir=base)
    moves, _ = _step("placement.export", {"placements": files["files"]}, workdir=base)
    work, _ = _step("timetable.new", {"sisu": plan["file"]}, workdir=base)
    work, _ = _step("timetable.import_moves", {"manduy": work["file"], "moveplan": moves["moveplan"],
                                               "links_file": moves["links"], "hours": 4}, workdir=base)
    work, _ = _step("timetable.assign", {"manduy": work["file"], "semester": 1, "seed": 1}, workdir=base)
    got, _ = _step("timetable.solve", {"manduy": work["file"], "semester": 1, "seconds": args.seconds,
                                       "mode": "balance"}, cores=args.cores, workdir=base)
    final = got.get("file") or work["file"]
    print(f"\n시간표 파일: {final}")
    return _verify(final)


def cmd_solve(args):
    _print_engine_notice()
    src = Path(args.manduy).resolve()
    if not src.is_file():
        print(f"파일이 없습니다: {src}")
        return 2
    workdir = Path(args.workdir).resolve() if args.workdir else None
    got, folder = _step("timetable.solve", {"manduy": str(src), "semester": args.semester, "seconds": args.seconds,
                                            "mode": args.mode, "legacy_mode": args.mode if args.mode != "compare" else None},
                        cores=args.cores, workdir=workdir)
    final = got.get("file")
    print(f"\n작업 폴더: {folder}")
    if not final:
        print("결과 파일이 없습니다. 실행기록.txt를 보세요.")
        return 1
    print(f"시간표 파일: {final}")
    return _verify(final)


def _verify(path):
    proc = subprocess.run([sys.executable, "-B", "-m", "mandoopapa.verify", str(path)], cwd=str(ROOT))
    return proc.returncode


def cmd_verify(args):
    return _verify(Path(args.manduy).resolve())


def _hide_paths(line):
    home = str(Path.home())
    if home and home != "~":
        line = line.replace(home, "~")
    return re.sub(r"(?:[A-Za-z]:\\Users\\|/Users/|/home/)[^\\/\s\"']+", "~", line)


def cmd_report(args):
    """신고용 보고서. 이름이 들어갈 수 있는 실행기록은 진행률 줄만 넣는다."""
    lines = [f"# 만두파파 시간표 진단 보고서", "", f"- 판: {__version__}",
             f"- 파이썬: {platform.python_version()}", f"- 운영체제: {platform.system()} {platform.release()} {platform.machine()}",
             f"- 코어: {os.cpu_count()}"]
    for name in PACKAGES:
        try:
            lines.append(f"- {name}: {md.version(name)}")
        except md.PackageNotFoundError:
            lines.append(f"- {name}: 없음")
    result = integrity.check()
    lines.append(f"- 엔진: {'공식 배포판' if result['official'] else '수정판'} {result['engine']}")
    for key in ("changed", "missing", "added"):
        if result[key]:
            lines.append(f"  - {key}: {', '.join(result[key])}")
    work = runner.default_workdir()
    logs = sorted(work.glob("**/실행기록.txt"), key=lambda p: p.stat().st_mtime) if work.is_dir() else []
    if logs:
        last = logs[-1]
        lines += ["", "## 마지막 작업"]
        try:
            answer = json.loads((last.parent / "결과.json").read_text(encoding="utf-8"))
            lines.append(f"- 성공: {answer.get('ok')} · 종류: {answer.get('kind', '')}")
        except (OSError, ValueError):
            lines.append("- 결과.json 없음")
        kept = []
        for l in last.read_text(encoding="utf-8", errors="replace").splitlines():
            if l.startswith("  File "):
                m = re.match(r'  File "(.+?)", line (\d+)(.*)', l)
                kept.append(f'  File "{Path(m.group(1)).name}", line {m.group(2)}{m.group(3)}' if m else "  File (경로 생략)")
            elif l.startswith(("#", "[진행률]", "Traceback")):
                kept.append(_hide_paths(l))
            elif re.match(r"^\w*(Error|Exception)\b", l):      # 오류 메시지에는 이름이 들어갈 수 있어 종류만 남긴다
                kept.append(l.split(":", 1)[0] + ": (내용 생략)")
        lines += ["", "```"] + kept[-40:] + ["```"]
    lines += ["", "학생·교사 이름과 학교 자료는 넣지 않았습니다. 필요하면 가상 자료로 다시 재현해 붙여 주세요."]
    text = "\n".join(lines) + "\n"
    out = Path(args.out).resolve() if args.out else work / "진단보고서.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    print(f"저장: {out}")
    return 0


def cmd_gui(args):
    try:
        import PySide6  # noqa: F401
    except ImportError:
        print(f"화면을 띄우려면 PySide6가 필요합니다.\n  {sys.executable} -m pip install -r requirements-gui.txt\n  또는 scripts/install 을 다시 실행하세요.")
        return 2
    _print_engine_notice()
    if args.program == "timetable":         # 계산 단추가 판만두 알고리즘을 타도록 연결해서 띄운다
        return subprocess.call([sys.executable, "-B", str(ROOT / "mandoopapa" / "gui_bridge.py")], cwd=str(ROOT))
    return subprocess.call([sys.executable, str(ROOT / GUI[args.program])], cwd=str(ROOT))


def build_parser():
    p = argparse.ArgumentParser(prog="python -m mandoopapa", description="만두파파 시간표 — 정원시수·반편성·시간표")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="설치 상태 점검").set_defaults(func=cmd_doctor)
    s = sub.add_parser("check-engine", help="엔진 무결성 확인")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_check_engine)
    s = sub.add_parser("demo", help="가상 학교로 끝까지 돌리기")
    s.add_argument("--seconds", type=int, default=60, help="시간표 계산 시간(초)")
    s.add_argument("--cores", type=int, default=runner.default_cores())
    s.add_argument("--workdir")
    s.set_defaults(func=cmd_demo)
    s = sub.add_parser("solve", help="시간표 만들기")
    s.add_argument("manduy")
    s.add_argument("--semester", type=int, choices=(1, 2), default=1)
    s.add_argument("--seconds", type=int, default=1800)
    s.add_argument("--cores", type=int, default=runner.default_cores())
    s.add_argument("--mode", default="balance")
    s.add_argument("--workdir")
    s.set_defaults(func=cmd_solve)
    s = sub.add_parser("verify", help="결과 독립 검증")
    s.add_argument("manduy")
    s.set_defaults(func=cmd_verify)
    s = sub.add_parser("report", help="진단 보고서")
    s.add_argument("--out")
    s.set_defaults(func=cmd_report)
    s = sub.add_parser("gui", help="원본 화면 띄우기")
    s.add_argument("program", choices=sorted(GUI))
    s.set_defaults(func=cmd_gui)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)
