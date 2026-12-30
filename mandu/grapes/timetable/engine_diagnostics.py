"""편성 엔진의 기록을 사용자에게 공개할 수 있는 까닭으로 바꾼다."""
import json
import os
import sys
from contextlib import contextmanager, redirect_stderr, redirect_stdout

from mandu.stem import redact
from mandu.stem.tasks import TaskError

LOG_LIMIT = 256 * 1024

# 엔진의 고정된 문구만 인식한다. 학생·교사·파일 이름이 섞일 수 있는 원문은 전달하지 않는다.
REASONS = {
    "이동 차수의 교사·잠금·가능 시간": "이동 차수의 교사·잠금·가능 시간을 확인하세요.",
    "이동 차수에 가능한 시간이 없습니다": "이동 차수에 가능한 시간이 없습니다.",
    "일반수업을 놓을 자리가 없습니다": "학년별 교시·고정·교사 금지 조건에서 일반수업을 놓을 자리가 없습니다.",
    "선택과목 수업표 검증": "선택과목 수업표 검증에 걸렸습니다.",
    "후보 시험 중 교사·수강 분반·시수가 변경되었습니다": "후보를 시험하는 동안 수업 구성이 바뀌었습니다.",
    "이동 후보 미발견": "이동수업 배치 후보를 찾지 못했습니다.",
    "전체 완성 해 미발견": "완성된 일반수업 배치 후보를 찾지 못했습니다.",
    "FileNotFoundError": "엔진에 필요한 파일을 찾지 못했습니다.",
    "PermissionError": "엔진이 편성 파일을 읽거나 쓸 권한이 없습니다.",
    "MemoryError": "엔진이 편성에 필요한 메모리를 확보하지 못했습니다.",
    "BadZipFile": "엔진이 엑셀 파일을 열지 못했습니다.",
    "[입력오류]": "엔진의 입력 사전 점검에 걸렸습니다.",
    "[실행오류]": "엔진 실행 중 예외가 발생했습니다.",
}
FAILURES = {
    2: ("입력 오류", "입력을 점검한 뒤 다시 편성하세요."),
    3: ("시간 초과", "제한 시간 안에 완성 시간표를 찾지 못했습니다. 편성이 불가능하다는 판정은 아닙니다."),
}


class _Output:
    def __init__(self, stream, diagnostics):
        self.stream = stream
        self.diagnostics = diagnostics

    def write(self, text):
        self.diagnostics.record(text)
        return self.stream.write(text)

    def __getattr__(self, name):
        return getattr(self.stream, name)


class Diagnostics:
    def __init__(self, folder, job_folder):
        self.folder = folder
        self.job_folder = job_folder
        self.reasons = set()
        self.input_detail = ""

    def record(self, text):
        self.reasons.update(reason for reason in REASONS if reason in text)

    def record_input(self, text):
        self.record(str(text))
        clean = " ".join(redact.workspace_error(text).split())[:240]
        if clean:
            self.input_detail = clean

    @contextmanager
    def capture(self):
        with redirect_stdout(_Output(sys.stdout, self)), redirect_stderr(_Output(sys.stderr, self)):
            yield

    @staticmethod
    def _read(path, root, tail=False):
        try:
            if root.resolve() in path.resolve().parents and not path.is_symlink() and path.is_file():
                with path.open("rb") as source:
                    if tail:
                        source.seek(0, os.SEEK_END)
                        size = source.tell()
                        source.seek(max(0, size - LOG_LIMIT))
                    return source.read(LOG_LIMIT).decode("utf-8-sig", errors="replace")
        except (OSError, RuntimeError):
            pass
        return ""

    def _records(self, name, root):
        try:
            data = json.loads(self._read(name, root))
        except (ValueError, RecursionError):
            return {}
        return data if isinstance(data, dict) else {}

    def error(self, code, stopped):
        if stopped:
            kind, message = "중지", "첫 시간표를 저장하기 전에 계산을 중지했습니다."
        else:
            kind, message = FAILURES.get(code, ("엔진 오류", f"시간표 엔진이 오류로 끝났습니다(코드 {code})."))
        reason = self._reason()
        return TaskError(f"[{kind}] {message} — 엔진 까닭: {reason}")

    def _reason(self):
        for root in (self.folder, self.job_folder):
            for name in ("오류.txt", "진행.log"):
                self.record(self._read(root / name, root, tail=True))
        statuses = set()
        recorded_error = False
        for file in sorted(self.folder.glob("비교_*/비교실행.json")):
            manifest = self._records(file, self.folder)
            error = manifest.get("error")
            if isinstance(error, str) and error:
                recorded_error = True
                self.record(error)
            for key in ("attempts", "movement"):
                rows = manifest.get(key)
                if isinstance(rows, list):
                    statuses.update(row["status"] for row in rows if isinstance(row, dict)
                                    and row.get("status") in ("INFEASIBLE", "UNKNOWN"))
        if self._records(self.folder / "편성실패_상세.json", self.folder).get("status") == "INFEASIBLE":
            statuses.add("INFEASIBLE")
        for marker, reason in REASONS.items():
            if marker in self.reasons:
                if marker == "[입력오류]" and self.input_detail:
                    return self.input_detail
                return reason
        if self.input_detail:
            return self.input_detail
        if recorded_error:
            return "후보 비교 중 엔진 예외가 기록되었습니다."
        if "INFEASIBLE" in statuses:
            return "후보 중 필수 조건을 만족할 수 없는 배치가 있었습니다."
        if "UNKNOWN" in statuses:
            return "후보 시험에서 완성 여부를 판정하지 못했습니다."
        progress = self._records(self.job_folder / "편성진행.json", self.job_folder)
        trial = progress.get("trial")
        if type(trial) is int and 0 < trial <= 10000:
            return f"후보 시험 {trial}회까지 진행했습니다. 구체적인 실패 까닭은 기록되지 않았습니다."
        return "공개할 수 있는 상세 기록이 없습니다."
