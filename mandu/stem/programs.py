"""legacy/의 원본 세 프로그램을 고치지 않고 불러온다."""
import ast
import base64
import importlib.util
import re
import sys
import zlib
from pathlib import Path

from . import headless, timetable_penalty

LEGACY = Path(__file__).resolve().parents[2] / "legacy"
FILES = {
    "sisu": "정원시수계산기_1.4.py",
    "placement": "만두_반편성_이동수업_5.0.py",
    "timetable": "만두_시간표만들기_4.0.py",
}
_loaded = {}


def _embedded_engine(source):
    """시간표 파일 안에 압축돼 있는 엔진 소스(QtWidgets 이름을 찾는 데만 쓴다)."""
    for line in source.splitlines():
        if line.startswith("LEGACY_SOURCE = "):
            return zlib.decompress(base64.b85decode(ast.literal_eval(line.split("=", 1)[1].strip()))).decode("utf-8")
    raise RuntimeError("시간표 원본에서 내장 엔진을 찾지 못했습니다.")


def load(name):
    """'sisu' · 'placement' · 'timetable' 원본 모듈."""
    if name in _loaded:
        return _loaded[name]
    path = LEGACY / FILES[name]
    headless.install()
    if name == "timetable":
        headless.allow_star_import(_embedded_engine(path.read_text(encoding="utf-8-sig")))
    module_name = "mandu_legacy_" + name
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    ADJUST.get(name, lambda m: None)(module)
    _loaded[name] = module
    return module


def _placement(module):
    """반편성: 머리글에 '이름·성명·학생명'이 있는 명단에서만 '학생12'·'김민수2'처럼 한글 뒤에 숫자가 붙은 이름을 받는다.

    원본은 한글 2~5자·영문만 이름으로 보아, 가명(학생1…)이나 동명이인 번호가 붙은 명단에서 자료 시작 행을
    머리글로 잘못 잡고 '과목 열이 없다'며 거부했다(W-009 ①). 머리글이 없을 때는 원본 규칙 그대로 이름 열을 찾는다:
    넓힌 규칙을 거기에도 쓰면 '출석번호1' 같은 코드 열을 이름 열로 고를 수 있다(W-012 P1-2).
    원본 파일은 고치지 않고 불러온 모듈의 auto_detect만 감싼다.
    """
    original_detect, original_re = module.auto_detect, module.NAME_RE
    wide = re.compile(original_re.pattern + r"|^[가-힣]{2,6}[0-9]{1,4}$")
    headers = ("이름", "성명", "학생명")

    def auto_detect(grid, merged, mode="students"):
        named = any(module.clean_header(v).replace(" ", "") in headers for row in grid[:15] for v in row)
        module.NAME_RE = wide if named else original_re
        try:
            return original_detect(grid, merged, mode)
        finally:
            module.NAME_RE = original_re

    module.auto_detect = auto_detect


def _sisu(module):
    """정원·시수: 선택군 묶음의 부분 기입 학점 셀 합계를 자동 확정하고, 전 행 기입 시에만 모호 판정한다(A안, W-078).

    원본(legacy/) 1.4.2의 ambiguous_curriculum_groups()는 학점이 적힌 행이 2칸 이상이면 무조건 '미확인'으로
    삭제해 2과목 이상 선택군(예: 8과목 중 3칸에 3·3·3 = 3선택 9학점)까지 전부 빠뜨렸다.
    소유자 확정(2026-12-21, A안)에 따라 원본 파일(legacy/)은 수정하지 않고,
    후보 과목 수보다 학점 셀 수가 적으면(0 < 기입 행 수 < 후보 과목 수) 묶음 내 학점 합을 학생 1인 이수학점으로 확정하며,
    모든 후보 과목 행마다 빠짐없이 학점이 적힌 경우(기입 행 수 == 후보 과목 수, 2과목 이상)에만 '미확인'으로 안내한다.
    """
    from collections import defaultdict

    def ambiguous_curriculum_groups(wb, sheet, layout=None):
        ws = wb[sheet]
        anchor = module._merged_lookup(ws)
        lay = dict(layout) if layout else module._find_layout(ws, anchor)
        blockcol = lay.get("block")
        if not blockcol:
            return set()
        namecol = lay["name"]
        total_rows = defaultdict(set)
        filled_rows = defaultdict(set)
        block_label = {}
        previous = ""
        for row in range(int(lay.get("start") or lay["header"] + 2), ws.max_row + 1):
            bkey = anchor.get((row, blockcol), (row, blockcol))
            braw = ws.cell(*bkey).value
            block = module._norm_block(braw, previous)
            if not module.text(braw) and block.startswith("선택군") and (row, blockcol) in anchor and bkey[0] == row:
                block = f"선택군({row}행~)"
            if block == "__합계__":
                previous = ""
                continue
            previous = block
            if not block.startswith("선택군"):
                continue
            name_cell = (row, namecol)
            name_anchor = anchor.get(name_cell, name_cell)
            name = ws.cell(*name_anchor).value
            if not str(name or "").strip():
                continue
            group_key = (block, bkey)
            block_label[group_key] = block
            if name_anchor == name_cell:
                total_rows[group_key].add(row)
            for grade in (1, 2, 3):
                for sem in (1, 2):
                    col = lay.get(f"g{grade}s{sem}")
                    if not col or anchor.get((row, col), (row, col)) != (row, col):
                        continue
                    value = module.num(ws.cell(row, col).value)
                    if value is not None and value > 0:
                        filled_rows[(group_key, grade, sem)].add(row)
        out = set()
        for (group_key, grade, sem), rows in filled_rows.items():
            cand_count = len(total_rows[group_key])
            if len(rows) > 1 and cand_count > 1 and len(rows) >= cand_count:
                out.add((block_label[group_key], grade, sem))
        return out

    module.ambiguous_curriculum_groups = ambiguous_curriculum_groups


def _timetable(module):
    """시간표: 한 차수에 같은 과목 분반이 둘 이상이면 담당자가 정한다(소유자 결정 2026-12-22).

    원본 4.0은 늘 거부하고, 반편성 5.0은 '같은 차수 최대 강좌 수'로 허용한다. 담당자가 함께 열기로 정한 과목
    (차수의 same_subject_ok)만 통과시키고, 정하지 않은 과목은 원본처럼 막는다. 교실·교사·학생 검사는 그대로다.
    """
    original = module.wave_subject_issues

    def wave_subject_issues(wave):
        allowed = set(wave.get("same_subject_ok") or [])
        rest = [s for s in wave.get("sections", []) if str(s.get("subject") or "").strip() not in allowed]
        return [x.replace("중복 배치할 수 없습니다.", "중복 배치하려면 처리 방법을 정해야 합니다.")
                 .replace("차수 분리로 서로 다른 행에 배치하세요.", "[수업표 편집]에서 함께 열기·차수 나누기·고정반 중 하나를 고르세요.")
                for x in original(dict(wave, sections=rest))]

    module.wave_subject_issues = wave_subject_issues
    timetable_penalty.install(module)


ADJUST = {"placement": _placement, "sisu": _sisu, "timetable": _timetable}



def load_timetable(m, path, cache):
    """작업 파일에 내장되어 이번 작업 폴더에 복원된 결과만 참조한다."""
    annual = m.load_annual(str(path), cache)
    for term in annual["terms"].values():
        if not term.get("result_bytes"):
            term["result"] = ""
        for run in term.get("comparison_runs", []):
            embedded = run.get("result_files", {})
            for key in ("attempts", "winners"):
                for record in run.get("manifest", {}).get(key, []):
                    if record.get("id") not in embedded:
                        record.pop("path", None)
    return annual


def requires_mode(m, table):
    config = m.read_json_sheet(table, m.POLICY_SHEET, {})
    return isinstance(config, dict) and config.get("mode") == "v24"
