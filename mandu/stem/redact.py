"""브라우저로 나가는 자료에서 벌점표·세부 점수 구조를 뺀다(T-009, 절대 지침 제6조 4항).

- 계산 결과 값은 작업마다 허용한 항목만 보낸다(RESULT_FIELDS). 새 항목은 여기 넣기 전까지 나가지 않는다.
- 시간표 결과 엑셀을 내려받을 때는 벌점·목적함수·탐색 설정 시트를 뺀 사본을 준다. 연간 시간표 안의 결과 엑셀도 같다.
  원본(전체) 파일은 서버 자료 폴더에 그대로 남는다.
- 진행률 줄의 점수(best_text)는 jobs가 읽을 때 버리고, 계산 로그는 API로 내보내지 않는다.
"""
from . import contracts
import base64
import io
import json
import re
from pathlib import Path

RESULT_FIELDS = contracts.RESULT_FIELDS

PENALTY_SHEETS = ("로그", "교사패널티분석", "목적함수분석", "탐색단계", "선택형실행정보", "선택형편성설정", "편성후보정보", "교시_균형기준")
KEEP_HIDDEN = ("연간이동구조", "블록타임설정", "과목연결")     # 결과를 다시 읽는 데 필요한 숨김 JSON 시트만 남긴다
BLOB = 3000
VIEW_MARK = "조회·배포용"
VIEW_NOTE = ("조회·배포용 사본입니다. 벌점·점수 분석 시트를 뺐습니다. 이 파일로 재편성하지 마세요. "
             "재편성은 서버(이 컴퓨터) 자료 폴더의 원본으로 합니다. 분석 점수가 0으로 보이면 '제공하지 않음'이라는 뜻입니다.")


def strip_reasons(book):
    """내려받는 사본에서 뺄 시트: 벌점·점수 시트, '~' 시트, 알 수 없는 숨김 시트, 긴 압축 문자열이 든 시트(W-014 ②)."""
    out = []
    for ws in book.worksheets:
        if ws.title in PENALTY_SHEETS or ws.title.startswith("~"):
            out.append(ws.title)
        elif ws.sheet_state != "visible" and ws.title not in KEEP_HIDDEN:
            out.append(ws.title)
        elif ws.sheet_state == "visible" and any(isinstance(v, str) and len(v) > BLOB for r in ws.iter_rows(values_only=True) for v in r):
            out.append(ws.title)
    return out


# 시간표 학생 점검의 문제 종류(원본 4.0의 낱말). 이 밖의 종류는 '기타'로 센다
ISSUE_KINDS = {"학생 식별", "선택 중복", "본반 누락", "알 수 없는 수업", "담당 교사", "교사 시간표", "고정반 연결", "분반 연결", "허용 반",
               "선택 불일치", "차수 회차", "이동수업 시각", "분반 누락", "과목·교실", "본반 시간 충돌", "교실 누락", "분반 배정 누락",
               "선택과목 누락", "선택 학점", "교사별 담당 시수", "수업 시수", "시간 중복", "수업시간 초과"}


def _safe_issue(text):
    """반편성 점검 문구에서 학생 정보를 뺀다. 예전 결과의 "('오류', {학생…}, '문구')" 꼴도 '오류 · 문구'로 바꾼다(W-033 ①)."""
    import ast
    if not isinstance(text, str):
        return "문제 1건(내용 생략)"
    head, sep, rest = text.partition(": ")
    body = rest if sep else text
    if body.startswith("("):
        try:
            item = ast.literal_eval(body)
        except (ValueError, SyntaxError):
            item = None
        if isinstance(item, tuple) and len(item) == 3 and all(isinstance(x, str) for x in (item[0], item[2])):
            return f"{head}: {item[0]} · {item[2]}" if sep else f"{item[0]} · {item[2]}"
        return f"{head}: 문제 1건(내용 생략)" if sep else "문제 1건(내용 생략)"
    if "{" in body or "'sid'" in body or "'name'" in body:
        return f"{head}: 문제 1건(내용 생략)" if sep else "문제 1건(내용 생략)"
    return text


def heavy_counts(value):
    """4연강·하루 6교시 이상·점심 낀 3연강 건수만 정수로 내보낸다. 예전 결과에는 없다."""
    raw = value.get("heavy")
    return {k: raw[k] for k in ("run4", "day6", "lunch3") if type(raw.get(k)) is int and raw[k] >= 0} if isinstance(raw, dict) else {}


def check_count(task, value):
    """끝난 작업에서 사람이 확인할 항목 수(목록에서 접힌 상태로도 '확인 필요'를 보이려고, W-037 ③). 학생 정보는 없다."""
    if not isinstance(value, dict):
        return 0
    size = lambda key: len(value.get(key) or []) if isinstance(value.get(key), list) else 0
    if size("small_courses"):
        return size("small_courses")
    fn = contracts.CHECK.get(task)
    return fn(task, value, size) if fn else 0


def result_value(task, value):
    allowed = RESULT_FIELDS.get(task)
    if allowed is None or not isinstance(value, dict):
        return None                     # 허용 목록에 없는 작업의 결과는 보내지 않는다
    if task in contracts.COUNTS and value.get("small_courses"):
        return {"small_courses": value["small_courses"]}
    value = dict(value)
    if task in contracts.CLEAN:
        contracts.CLEAN[task](task, value)
    return {k: v for k, v in value.items() if k in allowed}


def strip_book(content):
    """시간표 결과 엑셀의 조회·배포용 사본: 벌점·점수·알 수 없는 시트를 지우고 맨 앞에 '조회·배포용' 안내 시트를 넣는다."""
    import openpyxl
    book = openpyxl.load_workbook(io.BytesIO(content))
    try:
        for name in strip_reasons(book):
            del book[name]
        note = book.create_sheet(VIEW_MARK, 0)
        note.append(["구분", VIEW_MARK])
        note.append(["안내", VIEW_NOTE])
        book.active = 0
        buffer = io.BytesIO()
        book.save(buffer)
        return buffer.getvalue()
    finally:
        book.close()


def download_copy(path, folder):
    """내려받을 파일. 벌점 시트가 든 시간표 결과(.xlsx)·연간 작업 파일은 지운 사본을 folder에 만들어 그 경로를, 아니면 원래 경로를."""
    path = Path(path)
    if path.suffix.lower() == ".xlsx" and _is_timetable(path.read_bytes()):
        target = Path(folder) / f"{path.stem}_{VIEW_MARK}{path.suffix}"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(strip_book(path.read_bytes()))
        return target
    if path.suffix.lower() in contracts.ANNUAL:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not any(t.get("result_bytes") for t in data.get("terms", {}).values()):
            return path
        for term in data.get("terms", {}).values():
            term.pop("comparison_runs", None)
            if term.get("result_bytes"):
                term["result_bytes"] = base64.b85encode(strip_book(base64.b85decode(term["result_bytes"]))).decode()
                term["metrics"] = {}                  # 분석값을 '0'으로 오해하지 않게 비운다(미제공)
        data["download_copy"] = {"purpose": VIEW_MARK, "note": VIEW_NOTE, "analysis": "제공하지 않음"}
        target = Path(folder) / f"{path.stem}_{VIEW_MARK}{path.suffix}"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return target
    return path


def _is_timetable(content):
    import openpyxl
    try:
        book = openpyxl.load_workbook(io.BytesIO(content), read_only=True)
    except Exception:
        return False
    try:
        return bool({"교사시간표", "반시간표", "전체 교사"} & set(book.sheetnames)) or bool(set(PENALTY_SHEETS) & set(book.sheetnames))
    finally:
        book.close()


def is_view_copy(annual):
    """조회·배포용 사본인가(재편성에 쓰면 안 된다)."""
    return isinstance(annual, dict) and isinstance(annual.get("download_copy"), dict)


# 경로의 시작(줄 처음·공백·따옴표·괄호 뒤의 드라이브 문자나 '/' '\\' '~')부터 그 줄의 마지막 경로 구분자까지. 폴더 이름에 공백이 있어도 지운다(W-016 ④)
PATH = re.compile(r"(?:(?<=^)|(?<=[\s\"'(\[=:]))(?:[A-Za-z]:[\\/]|\\\\|/|~[\\/])[^\n\"'<>|]*[\\/]", re.M)
HOME = str(Path.home())


# 이름에 따옴표나 줄바꿈이 있을 수 있어 이름 모양으로는 끝을 알 수 없다. 원본 오류 문구 바로 앞까지만 지운다.
# 모르는 문구이면 그 줄에서 넉넉히 지운다(이름을 남기는 것보다 원인이 줄어드는 편이 낫다). 그 줄에 끝이 없으면 이름 안의 줄바꿈으로 보고 다음 줄까지 찾는다
STAFF = re.compile(r"(겸임·강사(?: \d+행)?) '(?:.*?'(?=: (?:이름을 입력|겸임 또는 강사를|학기는 1 또는|담당 '|담당 시수는|같은 학기 동일)|의 학기를 확인)|[^\n]*'(?=:|의 )|.*?'(?=:|의 ))", re.S)


def hide_staff(text):
    """원본의 겸임·강사 입력 오류에는 이름이 붙는다. 오류와 작업 기록에는 몇 번째 줄인지만 남긴다(T-024)."""
    return STAFF.sub(r"\1", str(text))


def error_text(job):
    """브라우저로 보낼 오류: 입력 오류 문구는 경로를 파일 이름으로 줄이고 길이를 제한한다. 프로그램 오류·엔진 출력은 보내지 않는다."""
    if not job.error:
        return None
    if job.error_kind not in ("input", "cancel"):
        return f"계산 중 프로그램 오류가 났습니다. 자세한 기록은 이 컴퓨터의 작업 폴더({job.id})에 있습니다."
    text = hide_staff(job.error).replace(HOME, "")
    text = PATH.sub("", text)
    return text[:400]


def workspace_error(exc):
    """작업공간의 입력 오류만 경로와 길이를 정리해 표시한다."""
    if isinstance(exc, ValueError):
        return PATH.sub("", hide_staff(exc).replace(HOME, ""))[:400]
    if isinstance(exc, OSError):
        return "파일을 읽거나 쓰지 못했습니다. 저장 공간과 폴더 권한을 확인하세요."
    return "파일 형식과 입력 내용을 확인하세요."
