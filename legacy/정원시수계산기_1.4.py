# -*- coding: utf-8 -*-
"""정원·시수 계산기 1.4 — 한 파일 판.

학교 교육과정 편성표(전학년 시트)와 선택과목 인원으로 교과별 시수·교사 1인 평균 시수를 계산하고,
교과별 교사 수를 늘리고 줄이는 정원 조정안(하나)의 변화를 엑셀 보고서로 만듭니다(교사 수·증감 칸은 엑셀에서 바꾸면 다시 계산).
선택과목 인원은 프로그램이 만든 학년·학기별 엑셀 양식으로 입력합니다(만두 이동수업 결과 파일도 보조로 읽음).
학년·학기마다 진로(창체 학점) 행(기본 1학점)을 자동으로 넣고(창체 진로 일부를 교과 교사 시수로 운영하는 학교 기준 — 필요 없으면 ②에서 '포함' 해제),
전체 시수를 학급 수 × 학급당 비교 시수(기본 30 = 교과 29 + 진로 1)와 견줍니다. 평균 시수 판정 범위(기본 14~19시간)와 함께
① 학교 정보의 '학교 기준'에서 학교마다 정하고 작업 파일에 저장합니다(법정 기준이 아닌 학교 안 비교용 참고값).

필요 구성 요소:
    python -m pip install openpyxl PySide6
실행:
    python 정원시수계산기.py
화면 없이 엑셀 만들기:
    python 정원시수계산기.py --엑셀 편제표.xlsx "2027 전학년" 결과.xlsx     (시트 이름 생략 시 '전학년' 시트 자동 추천)
    python 정원시수계산기.py --엑셀 작업파일.sisu 결과.xlsx

코드 구성
  1. 핵심 자료·계산   (편제표 열 지정·읽기, 진로 행, 담당 자동 지정, 선택 인원 양식, 분배(반/시간), 시수·1인 평균)
  2. 엑셀 출력        (요약·교과별 시수·정원 조정·과목별 시수·교양·진로 배정·점검·도움말 — 교사 수·증감 칸만 수식 연결)
  3. 화면(PySide6)
  4. 실행
"""
import sys

##############################################################################
# ============================================================
# 1. 핵심 자료·계산 (화면과 무관)
# ============================================================
import copy
import json
import math
import os
import re
from collections import Counter, OrderedDict, defaultdict
from datetime import datetime

import openpyxl

APP_NAME = "정원·시수 계산기"
APP_VERSION = "1.4"
APP_BUILD = "1.4.3 (2026-11-28)"     # 배포본 식별(화면 정보·작업 파일에 기록)
SCHEMA_VERSION = 3                 # 작업 파일 형식: 1 = 1.2까지, 2 = 학교 기준(criteria)·빌드 기록
PROJECT_EXT = ".sisu"

MODES = ["학급수", "학급수/2(올림)", "학급수/2(내림)", "선택인원", "직접"]
MODE_HELP = {
    "학급수": "그 학년 학급 수만큼 개설(학교 지정 과목)",
    "학급수/2(올림)": "교차 운영(예: 기술·가정↔한문) — 학급 수의 절반(올림)",
    "학급수/2(내림)": "교차 운영 — 학급 수의 절반(내림)",
    "선택인원": "선택 인원 ÷ 분반 기준 인원(올림) = 분반기준 반수",
    "직접": "반수를 직접 입력",
}
BASES = ["calc", "actual", "calc_n", "actual_n"]
BASIS_LABEL = {"calc": "분반기준", "actual": "실제 운영", "calc_n": "다음 학년도 분반기준", "actual_n": "다음 학년도 실제 운영"}

# 담당(시수가 모이는 곳) 종류
#  normal : 교사 수를 입력하는 일반 교과(또는 세부 과목)
#  common : 교과 안 공통 시수(통합사회 등) — 세부에 나누지 않고 교과 계에서만 계산
#  pending: 교양 등 아직 다른 교과로 나누지 않은 시수(분배 필요)
#  special: 진로전담·수석교사 등 — 전체 평균에서 제외
DEFAULT_BUCKETS = [
    ("국어", "국어", "normal"), ("수학", "수학", "normal"), ("영어", "영어", "normal"),
    ("사회(윤리)", "사회", "normal"), ("사회(지리)", "사회", "normal"), ("사회(역사)", "사회", "normal"),
    ("사회(일반사회)", "사회", "normal"), ("사회(공통)", "사회", "common"),
    ("과학(물리)", "과학", "normal"), ("과학(화학)", "과학", "normal"), ("과학(생명과학)", "과학", "normal"),
    ("과학(지구과학)", "과학", "normal"), ("과학(공통)", "과학", "common"),
    ("체육", "체육", "normal"), ("음악", "음악", "normal"), ("미술", "미술", "normal"),
    ("기술·가정", "기술·가정", "normal"), ("정보", "정보", "normal"), ("한문", "한문", "normal"),
    ("일본어", "일본어", "normal"), ("중국어", "중국어", "normal"),
    ("분배 필요", "분배 필요", "pending"),
    ("진로전담교사", "진로전담교사", "special"), ("수석교사", "수석교사", "special"),
]
KIND_LABEL = {"normal": "일반", "common": "교과 공통", "pending": "분배 필요", "special": "평균 제외"}

PREFIX_RE = re.compile(r"^\s*\(([^)]{1,8})\)\s*")


def text(value):
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def one_line(value):
    return re.sub(r"\s+", " ", text(value)).strip()


def strip_prefix(name):
    return PREFIX_RE.sub("", one_line(name))


def name_prefix(name):
    m = PREFIX_RE.match(one_line(name))
    return m.group(1) if m else ""


def subject_key(value):
    """과목명 비교용: (경남온) 같은 머리말·공백 무시, 로마 숫자 통일(만두 반편성 프로그램과 같은 규칙 + 머리말 제거)."""
    t = strip_prefix(value)
    t = re.sub(r"\s+", "", t)
    t = t.replace("Ⅰ", "1").replace("Ⅱ", "2").replace("Ⅲ", "3").replace("ㆍ", "·").replace("・", "·")
    return t.lower()


def num(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    t = text(v).replace(",", "")
    if re.fullmatch(r"-?\d+(\.\d+)?", t):
        return float(t)
    return None


def as_int(v, default=None):
    x = num(v)
    if x is None:
        return default
    return int(math.floor(x + 0.5))


def count_cell(v):
    """인원·반수 칸: (올바름, 값). 빈칸 → (True, None), 0 이상 정수 → (True, n), 문자·음수·소수 → (False, None)"""
    if v is None or (isinstance(v, str) and not v.strip()):
        return True, None
    x = num(v)
    if x is None or x < 0 or abs(x - round(x)) > 1e-9:
        return False, None
    return True, int(round(x))


DIVISOR_MIN, DIVISOR_MAX = 1, 60      # 분반 기준 인원 허용 범위(화면 숫자 상자와 같음)


def valid_divisor(v):
    """분반 기준 인원: 1~60 정수면 그 값, 아니면 None(화면·양식·작업 파일에서 같은 규칙)"""
    x = num(v)
    if x is None or abs(x - round(x)) > 1e-9 or not (DIVISOR_MIN <= round(x) <= DIVISOR_MAX):
        return None
    return int(round(x))


def xl_round(x):
    """엑셀 ROUND(x,0)과 같게(0.5는 올림)."""
    return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))


def fmt(x, d=1):
    if x is None or x == "":
        return ""
    if isinstance(x, (int, float)):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return f"{x:.{d}f}"
    return str(x)


def now_stamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


# ------------------------------------------------------------
# 담당 교과(세부) 자동 지정
# ------------------------------------------------------------
SOC_RULES = [
    ("사회(공통)", ["통합사회"]),
    ("사회(일반사회)", ["한국사회"]),
    ("사회(역사)", ["한국사", "역사", "세계사", "동아시아"]),
    ("사회(윤리)", ["윤리", "도덕", "인문학과"]),
    ("사회(지리)", ["지리", "도시의미래", "기후변화와지속", "세계시민"]),
    ("사회(일반사회)", ["사회와문화", "사회문화", "경제", "정치", "법과", "금융", "국제관계", "사회문제", "한국사회"]),
]
SCI_RULES = [
    ("과학(공통)", ["통합과학", "과학탐구실험", "융합과학", "과학의역사", "과학과제", "기후변화와환경"]),
    ("과학(물리)", ["물리", "역학", "전자기", "양자"]),
    ("과학(화학)", ["화학", "물질과에너지"]),
    ("과학(생명과학)", ["생명", "세포", "생물", "유전"]),
    ("과학(지구과학)", ["지구", "행성", "우주"]),
]
INFO_WORDS = ["정보", "인공지능", "데이터", "소프트웨어", "프로그래밍"]
LANG_WORDS = [("일본어", ["일본"]), ("중국어", ["중국"]), ("독일어", ["독일"]), ("프랑스어", ["프랑스"]),
              ("스페인어", ["스페인"]), ("러시아어", ["러시아"]), ("아랍어", ["아랍"]), ("베트남어", ["베트남"])]


def guess_bucket(area, name):
    """교과(군)·과목명으로 담당을 추정한다. (담당, 메모)"""
    a = re.sub(r"\s+", "", text(area))
    if "증배" in a or "운영과목" in a:
        a = ""
    n = re.sub(r"\s+", "", strip_prefix(name))
    def rules(rs, fallback):
        for b, words in rs:
            if any(w in n for w in words):
                return b, ""
        return fallback, "세부 과목 자동 판정 못함 — 담당을 확인하세요"
    if "한문" in n and ("한문" in a or "외국어" in a or not a):
        return "한문", ""
    if "외국어" in a:
        for b, words in LANG_WORDS:
            if any(w in n for w in words):
                return b, ""
        return "일본어", "제2외국어 — 담당 확인"
    if "국어" in a:
        return "국어", ""
    if "수학" in a:
        return "수학", ""
    if "영어" in a:
        return "영어", ""
    if "사회" in a or "역사" in a or "도덕" in a:
        return rules(SOC_RULES, "사회(공통)")
    if "과학" in a:
        return rules(SCI_RULES, "과학(공통)")
    if "체육" in a:
        return "체육", ""
    if "예술" in a or "음악" in a or "미술" in a:
        if "음악" in n:
            return "음악", ""
        if "미술" in n:
            return "미술", ""
        return "음악", "예술 과목 — 음악/미술 확인"
    if "정보" in a or "기술" in a or "가정" in a:
        if any(w in n for w in INFO_WORDS):
            return "정보", ""
        return "기술·가정", ""
    if "외국어" in a or "한문" in a:
        for b, words in LANG_WORDS:
            if any(w in n for w in words):
                return b, ""
        return "일본어", "제2외국어 — 담당 확인"
    if "교양" in a:
        return "분배 필요", "교양 — 담당 교과로 분배하세요"
    # 교과(군)이 비었거나 낯선 경우: 과목명으로 한 번 더
    for b, words in SOC_RULES[1:] + SCI_RULES[1:] + SOC_RULES[:1] + SCI_RULES[:1]:
        if any(w in n for w in words):
            return b, "교과(군) 없음 — 과목명으로 추정"
    for b, words in LANG_WORDS:
        if any(w in n for w in words):
            return b, "교과(군) 없음 — 과목명으로 추정"
    return "분배 필요", "담당 교과를 정하세요"


# ------------------------------------------------------------
# 프로젝트
# ------------------------------------------------------------
DEFAULT_SETTINGS = {
    "school_name": "",
    "year": datetime.now().year + 1,           # 기준 학년도(편제표 학년도)
    "classes_now": {"1": 8, "2": 8, "3": 8},     # 학급 수(편제표 학년도 한 해만)
    "divisor": {f"{g}-{s}": 29 for g in (1, 2, 3) for s in (1, 2)},   # 분반 기준 인원 — 학년·학기별(③ 이동수업에서 정함)
    # 학교 기준(비교용 — 법정 기준 아님): 평균 시수 판정 범위, 학급당 비교 시수, 진로(창체) 자동 행
    "criteria": {"low": 14, "high": 19, "per_class": 30, "career_use": True,
                 "career": {f"{g}-{s}": 1 for g in (1, 2, 3) for s in (1, 2)}},
}
SETTING_KEYS = ("school_name", "year", "classes_now", "divisor", "criteria")


class Project:
    def __init__(self):
        self.settings = copy.deepcopy(DEFAULT_SETTINGS)
        self.rows = []            # 과목 행(학년·학기마다 한 행)
        self.buckets = [{"name": n, "dept": d, "kind": k} for n, d, k in DEFAULT_BUCKETS]
        self.teachers = {}        # 담당 → 기준 학년도 교사 수(합계 = 정교사 + 정원외 기간제) — 모든 계산은 이 합계로
        self.temps = {}           # 담당 → 그중 정원외 기간제 교사 수(1년 근무)
        self.curriculum_review = []  # 이수학점 미확인 항목(시간표 가져오기 차단)
        self.external_staff = []   # 학기별 겸임·강사: 정원 제외, 담당 시수 공제
        self.temps_s = {}         # 담당 → [1학기만, 2학기만] 근무하는 기간제 수(교사 수에는 0.5명씩, 그 학기 계산에는 1명)
        self.marks = {}           # 화면 형광펜 표시 {"adjust": [[담당, 열, 색], …]} — 화면에서만 씀(엑셀에는 안 나감)
        self.alloc = {}           # 행 id(str) → {담당: 반수} (교양 분배, 진로·수석 담당 수업)
        self.scenarios = [{"name": "조정안", "delta": {}}]     # 정원 조정은 하나(여러 안 비교 없음)
        self.source = {"path": "", "sheet": "", "layout": None}
        self.blocks = []          # 선택군 편성 학점 합 [{block, grade, sem, credits}] — 학급당 학점 점검용
        self.import_log = []
        self.active = -1          # (예전 판 호환) 지금은 안 고르기 없음
        self.auto_excl = []       # ④ 자동 배정에서 뺀 교과(⑥ 재배정에도 똑같이 적용)
        self.balance_w = BALANCE_W  # (예전 판 호환 — 쓰지 않음)
        self.sem_w = SEM_W          # ④ 자동 배정: 그 학기 부담 보조 무게(주 기준은 1·2학기 평균)
        self.path = ""

    # ---------- 조회 ----------
    def cls_now(self, g):
        return int(self.settings["classes_now"].get(str(g), 0) or 0)

    def cls_next(self, g):
        """(이전 판 호환) 학급 수는 한 해만 쓰므로 같은 값"""
        return self.cls_now(g)

    def divisor(self, g, s=None):
        """분반 기준 인원 — 학년·학기별. 없으면 그 학년 값, 그것도 없으면 29"""
        d = self.settings.get("divisor", {})
        v = d.get(f"{g}-{s}") if s else None
        if v is None:
            v = d.get(f"{g}-1", d.get(str(g), 29))
        return float(v or 0)

    def set_divisor(self, g, s, v):
        self.settings.setdefault("divisor", {})[f"{g}-{s}"] = float(v)

    def bucket(self, name):
        for b in self.buckets:
            if b["name"] == name:
                return b
        return None

    def bucket_names(self, kinds=None):
        return [b["name"] for b in self.buckets if kinds is None or b["kind"] in kinds]

    def ensure_bucket(self, name):
        if self.bucket(name) is None:
            dept = name.split("(")[0] if "(" in name else name
            kind = "normal"
            if name.endswith("(공통)"):
                kind = "common"
            # 분배 필요 앞에 넣는다
            idx = next((i for i, b in enumerate(self.buckets) if b["kind"] in ("pending", "special")), len(self.buckets))
            self.buckets.insert(idx, {"name": name, "dept": dept, "kind": kind})

    def remove_bucket(self, name):
        """담당을 지우며 교사 수·기간제·학기 기간제·정원 조정 증감·자동 배정 제외·형광펜 표시도 함께 지운다
        (같은 이름으로 다시 만들 때 예전 값이 되살아나지 않게). 쓰는 과목·배정이 있으면 부르지 않는다."""
        self.external_staff = [x for x in self.external_staff if x["bucket"] != name]
        self.buckets = [b for b in self.buckets if b["name"] != name]
        for d in (self.teachers, self.temps, self.temps_s):
            d.pop(name, None)
        for sc in self.scenarios:
            for key in SC_KEYS.values():
                (sc.get(key) or {}).pop(name, None)
        self.auto_excl = [x for x in self.auto_excl if x != name]
        if self.marks.get("adjust"):
            self.marks["adjust"] = [m for m in self.marks["adjust"] if m[0] != name]

    def row_by_id(self, rid):
        for r in self.rows:
            if r["id"] == rid:
                return r
        return None

    def next_id(self):
        return max([r["id"] for r in self.rows] + [0]) + 1

    def depts(self):
        """교과 단위 묶음: [(교과, [담당…])] 순서 유지.
        '평균 제외'(진로전담·수석 등) 담당은 교과 묶음을 일반 교과와 같게 적어도 따로 한 묶음으로 둔다
        — 교과 계·전체 합계에 시수가 두 번 들어가지 않게."""
        return [(k[1], v) for k, _lab, v in self.dept_groups()]

    def dept_groups(self):
        """[(내부 키, 표시 이름, [담당…])] — 키는 ('dept', 교과) 또는 ('special', 담당): 이름이 같아도 서로 다른 묶음"""
        out = OrderedDict()
        for b in self.buckets:
            key = ("special", b["name"]) if b["kind"] == "special" else ("dept", b["dept"])
            out.setdefault(key, []).append(b["name"])
        return [(k, k[1], v) for k, v in out.items()]

    # ---------- 교사 수(정교사 + 정원외 기간제) ----------
    def temp(self, name):
        return float(self.temps.get(name, 0) or 0)

    def temp_s(self, name):
        """[1학기만 기간제, 2학기만 기간제]"""
        v = self.temps_s.get(name) or [0, 0]
        return [float(v[0] or 0), float(v[1] or 0)]

    def regular(self, name):
        t1, t2 = self.temp_s(name)
        return max(0.0, float(self.teachers.get(name, 0) or 0) - self.temp(name) - 0.5 * (t1 + t2))

    def sem_teachers(self, name):
        """학기별 교사 수 [1학기, 2학기] = 정교사 + 기간제 + 그 학기만 기간제"""
        t1, t2 = self.temp_s(name)
        base = self.regular(name) + self.temp(name)
        return [base + t1, base + t2]

    def set_staff(self, name, regular=None, temp=None, s1=None, s2=None):
        """정교사·정원외 기간제·1학기만/2학기만 기간제 중 바뀐 값만 넣으면 합계(교사 수)를 다시 맞춘다.
        교사 수 = 정교사 + 기간제 + 0.5 × (1학기만 + 2학기만)"""
        reg = self.regular(name) if regular is None else max(0.0, float(regular or 0))
        tmp = self.temp(name) if temp is None else max(0.0, float(temp or 0))
        o1, o2 = self.temp_s(name)
        t1 = o1 if s1 is None else max(0.0, float(s1 or 0))
        t2 = o2 if s2 is None else max(0.0, float(s2 or 0))
        self.temps[name] = tmp
        if t1 or t2:
            self.temps_s[name] = [t1, t2]
        else:
            self.temps_s.pop(name, None)
        self.teachers[name] = reg + tmp + 0.5 * (t1 + t2)

    # ---------- 저장 ----------
    def to_dict(self):
        return {"app": APP_NAME, "version": APP_VERSION, "schema": SCHEMA_VERSION, "build": APP_BUILD, "saved_at": now_stamp(), "settings": self.settings,
                "curriculum_review": self.curriculum_review, "compatibility": {"requires": ["external_staff"] if self.external_staff else [], "warnings": timetable_compatibility_warnings(self)}, "external_staff": self.external_staff, "rows": self.rows, "buckets": self.buckets, "teachers": self.teachers, "temps": self.temps, "temps_s": self.temps_s, "marks": self.marks, "alloc": self.alloc,
                "scenarios": self.scenarios, "active": self.active, "auto_excl": self.auto_excl, "balance_w": self.balance_w, "sem_w": self.sem_w, "source": self.source, "import_log": self.import_log, "blocks": self.blocks}

    def save(self, path):
        validate_project(copy.deepcopy(self))      # 다시 열 수 없는 상태로는 저장하지 않음(열 때와 같은 검사)
        if os.path.exists(path):                   # 덮어쓰기 전 이전 판을 하나 남김(.bak)
            try:
                import shutil
                shutil.copy2(path, path + ".bak")
            except OSError:
                pass
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)
        self.path = path

    @classmethod
    def load(cls, path):
        try:
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(f"작업 파일이 손상되었거나 이 프로그램의 파일이 아닙니다({exc.__class__.__name__}).")
        sv = d.get("schema", 1) if isinstance(d, dict) else 1
        if isinstance(sv, int) and not isinstance(sv, bool) and sv > SCHEMA_VERSION:
            raise ValueError(f"더 새 판({d.get('build') or d.get('version')})에서 만든 작업 파일입니다(형식 {sv}). "
                             f"이 프로그램({APP_BUILD})으로 열면 내용이 빠질 수 있어 열지 않습니다 — 새 판을 받아 여세요.")
        if not isinstance(d, dict) or (d.get("app") not in (None, APP_NAME)) \
                or not isinstance(d.get("rows"), list) or not isinstance(d.get("settings", {}), dict):
            raise ValueError("이 프로그램(정원·시수 계산기)의 작업 파일이 아닙니다.")
        p = cls()
        for k, v in d.get("settings", {}).items():
            p.settings[k] = v
        p.rows = d.get("rows", [])
        p.buckets = d.get("buckets", p.buckets)
        p.teachers = d.get("teachers", {})
        p.temps = d.get("temps", {})          # 이전 판 파일은 기간제 0(교사 수 전부 정교사)
        p.temps_s = d.get("temps_s", {})
        p.external_staff = d.get("external_staff", [])
        p.curriculum_review = d.get("curriculum_review", [])
        p.marks = d.get("marks", {})
        p.alloc = d.get("alloc", {})
        p.auto_excl = list(d.get("auto_excl", []))
        p.balance_w = float(d.get("balance_w", BALANCE_W))
        p.sem_w = float(d.get("sem_w", SEM_W))      # 예전 파일(학기만 보던 판)은 새 기준 기본값으로
        p.scenarios = d.get("scenarios", p.scenarios)
        act = d.get("active", -1) if isinstance(d.get("active", -1), int) else -1
        # 예전 판의 여러 안 → 하나로(보고 있던 안, 없으면 첫 안). 안별 교양 배정은 쓰지 않음
        keep = p.scenarios[act] if 0 <= act < len(p.scenarios) else (p.scenarios[0] if p.scenarios else {"name": "조정안", "delta": {}})
        keep = dict(keep)
        if 0 <= act and keep.get("alloc"):
            # 예전 판에서 안을 고른 채 ④를 고쳤으면 그 배정이 마지막으로 고친 배정 → 기본 배정으로 가져옴
            p.alloc = {**p.alloc, **copy.deepcopy(keep["alloc"])}
        keep.pop("alloc", None)
        keep["name"] = "조정안"
        p.scenarios = [keep]
        p.active = -1
        p.source = d.get("source", p.source)
        p.import_log = d.get("import_log", [])
        p.blocks = d.get("blocks", [])
        old_div = p.settings.get("divisor", {})
        if old_div and not any("-" in str(k) for k in old_div):          # 이전 판: 학년별 → 학년·학기별로 옮김
            p.settings["divisor"] = {f"{g}-{s_}": old_div.get(str(g), 29) for g in (1, 2, 3) for s_ in (1, 2)}
        for k in ("classes_next", "subject_hours", "career"):              # 이전 판 설정(더 쓰지 않음)
            p.settings.pop(k, None)
        for k, v in DEFAULT_SETTINGS.items():
            if isinstance(v, dict):
                for kk, vv in v.items():
                    p.settings.setdefault(k, {}).setdefault(kk, vv)
        for k, a in list(p.alloc.items()):
            if not isinstance(a, dict) or "parts" not in a:
                p.alloc[k] = {"unit": "반", "parts": dict(a or {})}
        sanitize_curriculum_blocks(p)
        validate_project(p)          # 구조·값 검사(잘못되면 열지 않고 이유를 알림)
        recheck_source_blocks(p, d.get("build"))   # 1.4.2 이전 저장 파일: 원본 편제표로 선택군 이수학점 다시 확인
        sync_career_rows(p)          # 학년·학기마다 진로(창체) 행(학교 기준 학점, 없으면 넣음)
        p.path = path
        return p

    def cls_total(self, nxt=False):
        return sum(self.cls_now(g) for g in (1, 2, 3))

    def class_hours(self, g, s=1):
        """학급 1개가 듣는 주당 학점 — 편제표에서 계산(참고용, 따로 정하지 않음)"""
        for x in class_credit_check(self):
            if x["grade"] == g and x["sem"] == s:
                return x["total"]
        return 0.0


def _finite(v, lo=0.0):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and v >= lo


def _as_whole(v):
    """정수 칸: bool은 거부, 1.0 같은 정수 실수는 1로. 아니면 None"""
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or abs(v - round(v)) > 1e-9:
        return None
    return int(round(v))


def validate_project(p):
    """불러온 작업 파일 검사. 고칠 수 없는 문제는 ValueError(앞의 몇 가지 이유), 사소한 것은 바로잡는다."""
    bad = []
    p.load_notes = []
    if not isinstance(p.rows, list) or not all(isinstance(r, dict) for r in p.rows):
        raise ValueError("작업 파일의 과목 목록(rows) 형식이 올바르지 않습니다.")
    if not isinstance(p.buckets, list) or not all(isinstance(b, dict) and isinstance(b.get("name"), str) for b in p.buckets):
        raise ValueError("작업 파일의 담당 목록(buckets) 형식이 올바르지 않습니다.")
    validate_external_staff(p)
    if not isinstance(p.curriculum_review, list) or any(not isinstance(x,str) for x in p.curriculum_review):
        raise ValueError("편제표 확인 목록 형식이 올바르지 않습니다.")
    names = [b["name"] for b in p.buckets]
    if len(set(names)) != len(names):
        bad.append("같은 이름의 담당이 두 번 있음")
    for b in p.buckets:
        if b.get("kind") not in KIND_LABEL:
            bad.append(f"담당 '{b['name']}'의 구분 값이 올바르지 않음")
        b.setdefault("dept", b["name"])
    ids = set()
    for i, r in enumerate(p.rows, 1):
        for k, v in new_row().items():          # 예전 판 파일에 없는 칸은 기본값으로
            if k != "id":
                r.setdefault(k, v)
        nm = r.get("name") or f"{i}번째 행"
        for k in ("id", "grade", "sem"):
            w_ = _as_whole(r.get(k))
            if w_ is not None:
                r[k] = w_                      # 1.0 → 1 (학급 수 찾기 등에서 '1.0'으로 어긋나지 않게)
        if _as_whole(r.get("id")) is None or r["id"] in ids:
            bad.append(f"'{nm}': 행 번호(id)가 없거나 겹침")
        else:
            ids.add(r["id"])
        if isinstance(r.get("grade"), bool) or isinstance(r.get("sem"), bool) or r.get("grade") not in (1, 2, 3) or r.get("sem") not in (1, 2):
            bad.append(f"'{nm}': 학년·학기 값이 올바르지 않음")
        if not _finite(r.get("credits", 0)):
            bad.append(f"'{nm}': 학점이 0 이상 숫자가 아님")
        if r.get("mode") not in MODES:
            bad.append(f"'{nm}': 반수 산출 방식 '{r.get('mode')}'을(를) 알 수 없음")
        for k in ("students", "actual"):
            v = r.get(k)
            if v is not None and not (count_cell(v)[0] and _finite(v)):
                bad.append(f"'{nm}': {('선택 인원' if k == 'students' else '분반 수')} '{v}'이(가) 0 이상 정수가 아님")
        if not isinstance(r.get("dept"), str) or not r.get("dept"):
            bad.append(f"'{nm}': 담당 값이 올바르지 않음")
        if not isinstance(r.get("name"), str):
            bad.append(f"{i}번째 행: 과목명이 글자가 아님")
        r["include"] = bool(r.get("include", True))
    for label, dct in (("교사 수", p.teachers), ("기간제", p.temps)):
        if not isinstance(dct, dict) or not all(_finite(v) for v in dct.values()):
            bad.append(f"{label} 값에 0 이상 숫자가 아닌 것이 있음")
    if not bad and isinstance(p.temps_s, dict):
        for n in set(p.teachers) | set(p.temps) | set(p.temps_s):
            ts_ = p.temps_s.get(n) or [0, 0]
            if not (isinstance(ts_, list) and len(ts_) == 2 and all(_finite(x) for x in ts_)):
                continue
            comp = float(p.temps.get(n, 0) or 0) + 0.5 * (ts_[0] + ts_[1])
            tot_ = float(p.teachers.get(n, 0) or 0)
            if tot_ + 1e-9 < comp:          # 합계가 기간제 구성보다 작음 → 정교사 0명으로 보고 합계를 맞춤
                p.teachers[n] = comp
                p.load_notes.append(f"'{n}' 교사 수 합계 {fmt(tot_)}명이 기간제 구성 {fmt(comp)}명보다 작아 합계를 {fmt(comp)}명(정교사 0명)으로 고쳤습니다. ① 학교 정보에서 확인하세요.")
    if not isinstance(p.temps_s, dict) or not all(isinstance(v, list) and len(v) == 2 and all(_finite(x) for x in v) for v in p.temps_s.values()):
        bad.append("학기 기간제 값 형식이 올바르지 않음")
    for b_ in (p.blocks if isinstance(p.blocks, list) else [None]):
        if not (isinstance(b_, dict) and _as_whole(b_.get("grade")) in (1, 2, 3) and not isinstance(b_.get("grade"), bool)
                and _as_whole(b_.get("sem")) in (1, 2) and not isinstance(b_.get("sem"), bool) and _finite(b_.get("credits"))):
            bad.append("선택군 학점 목록(blocks) 형식이 올바르지 않음")
            break
        b_["grade"], b_["sem"] = int(b_["grade"]), int(b_["sem"])
    st = p.settings
    if _as_whole(st.get("year")) is None:
        bad.append("학년도 값이 정수가 아님")
    if not isinstance(st.get("classes_now"), dict) or not all(_finite(v) and abs(v - round(v)) < 1e-9 and v <= 60 for v in st["classes_now"].values()):
        bad.append("학급 수는 0~60 정수여야 함")
    crit = st.get("criteria")
    if crit is not None:
        dflt = DEFAULT_SETTINGS["criteria"]
        if not isinstance(crit, dict):
            st["criteria"] = copy.deepcopy(dflt)
            p.load_notes.append("학교 기준 형식이 올바르지 않아 기본값으로 되돌렸습니다.")
        else:
            lo, hi, pc = _as_whole(crit.get("low")), _as_whole(crit.get("high")), _as_whole(crit.get("per_class"))
            if lo is None or hi is None or not (0 <= lo < hi <= 40):
                crit["low"], crit["high"] = dflt["low"], dflt["high"]
                p.load_notes.append(f"평균 시수 판정 범위가 올바르지 않아 기본값 {dflt['low']}~{dflt['high']}시간으로 되돌렸습니다.")
            if pc is None or not (1 <= pc <= 80):
                crit["per_class"] = dflt["per_class"]
                p.load_notes.append(f"학급당 비교 시수가 올바르지 않아 기본값 {dflt['per_class']}로 되돌렸습니다.")
            crit["career_use"] = bool(crit.get("career_use", True))
            car = crit.get("career")
            if not isinstance(car, dict) or not all(_finite(v) and v <= 10 for v in car.values()):
                crit["career"] = copy.deepcopy(dflt["career"])
                p.load_notes.append("진로(창체) 학점 설정이 올바르지 않아 기본값(학기마다 1학점)으로 되돌렸습니다.")
    for k, v in list((st.get("divisor") or {}).items()):
        if valid_divisor(v) is None:
            if _finite(v, 1e-9):       # 예전 판에서 소수 등으로 저장된 값 → 가장 가까운 허용 값으로 고치고 알림
                nv = min(DIVISOR_MAX, max(DIVISOR_MIN, int(math.floor(v + 0.5))))
                st["divisor"][k] = nv
                p.load_notes.append(f"분반 기준 인원({k}) {fmt(v)} → {nv}명으로 고침({DIVISOR_MIN}~{DIVISOR_MAX} 정수만 씀). ③에서 확인하세요.")
            else:
                bad.append(f"분반 기준 인원({k}) '{v}'이(가) {DIVISOR_MIN}~{DIVISOR_MAX} 정수가 아님")
    for sc in p.scenarios:
        for key in SC_KEYS.values():
            if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in (sc.get(key) or {}).values()):
                bad.append("정원 조정 증감에 숫자가 아닌 값이 있음")
    for k, a in list(p.alloc.items()):
        parts = (a or {}).get("parts", a) if isinstance(a, dict) else None
        if not isinstance(parts, dict) or not all(_finite(v) for v in parts.values()):
            bad.append(f"배정 기록({k})의 값이 올바르지 않음")
        elif not str(k).isdigit() or int(k) not in ids:
            p.alloc.pop(k)                  # 없는 행을 가리키는 배정은 버림
        elif (a or {}).get("unit", "반") not in ("반", "시간"):
            bad.append(f"배정 기록({k})의 단위가 올바르지 않음")
    if bad:
        raise ValueError("작업 파일을 열 수 없습니다 — " + " / ".join(bad[:6]) + (f" 외 {len(bad) - 6}건" if len(bad) > 6 else ""))
    for r in p.rows:                         # 목록에 없는 담당은 추가
        p.ensure_bucket(r["dept"])
    # 배정 받는 담당이 목록에 없으면 그 시수가 집계에서 빠짐 → 담당을 되살리고 알림
    lost = sorted({b for a in p.alloc.values() for b in ((a or {}).get("parts", a) or {}) if p.bucket(b) is None})
    for b in lost:
        p.ensure_bucket(b)
    if lost:
        p.load_notes.append(f"배정 받는 담당이 담당 목록에 없어 다시 넣었습니다: {', '.join(lost)} — ① 학교 정보에서 교사 수를 확인하세요.")


def new_row(**kw):
    r = {"id": 0, "grade": 1, "sem": 1, "block": "", "area": "", "name": "", "credits": 0, "mode": "학급수",
         "include": True, "dept": "분배 필요", "students": None, "actual": None, "students_next": None,
         "actual_next": None, "note": "", "src_row": None, "career": False}
    r.update(kw)
    return r


# ------------------------------------------------------------
# 편제표(전학년 시트) 읽기
# ------------------------------------------------------------
def sheet_names(path):
    wb = openpyxl.load_workbook(path, read_only=True)
    names = wb.sheetnames
    wb.close()
    return names


def guess_all_grade_sheet(names):
    """'전학년'이 들어간 시트 중 예시·작성요령이 아닌 것을 먼저 추천."""
    cands = [n for n in names if "전학년" in n.replace(" ", "")]
    good = [n for n in cands if "예시" not in n]
    return (good or cands or names)[0] if names else ""


def _merged_lookup(ws):
    anchor = {}
    for rng in ws.merged_cells.ranges:
        a = (rng.min_row, rng.min_col)
        for r in range(rng.min_row, rng.max_row + 1):
            for c in range(rng.min_col, rng.max_col + 1):
                anchor[(r, c)] = a
    return anchor


LAYOUT_ROLES = [
    ("block", "구분(학교지정·선택군)", False), ("area", "교과(군)", False), ("type", "과목 유형", False),
    ("name", "과목", True), ("base", "기본 학점", False), ("oper", "운영 학점", False),
    ("g1s1", "1학년 1학기 학점", True), ("g1s2", "1학년 2학기 학점", True), ("g2s1", "2학년 1학기 학점", True),
    ("g2s2", "2학년 2학기 학점", True), ("g3s1", "3학년 1학기 학점", True), ("g3s2", "3학년 2학기 학점", True),
    ("open1", "개설 여부 1학기(O/X)", False), ("open2", "개설 여부 2학기(O/X)", False),
]
ROLE_LABEL = {k: v for k, v, _ in LAYOUT_ROLES}


def col_letter(c):
    return openpyxl.utils.get_column_letter(c) if c else ""


def _find_layout(ws, anchor):
    """머리글 행과 열 위치를 찾는다(경남 편제표 양식 기준, 열 순서가 달라도 머리글로 찾음).
    돌려주는 값: {'header': 머리글 행, 'start': 자료 시작 행, 역할: 열 번호 …}"""
    def val(r, c):
        a = anchor.get((r, c), (r, c))
        return re.sub(r"\s+", "", text(ws.cell(*a).value))
    for hr in range(1, min(ws.max_row, 20) + 1):
        cells = {c: val(hr, c) for c in range(1, min(ws.max_column, 40) + 1)}
        if "과목" in cells.values() and any(v.startswith("1학년") for v in cells.values()):
            lay = {"header": hr, "start": hr + 2}
            gcol, ocol = {}, None
            for c, v in cells.items():
                if v.startswith("구분") and "block" not in lay:
                    lay["block"] = c
                elif v.startswith("교과") and "area" not in lay:
                    lay["area"] = c
                elif "유형" in v and "type" not in lay:
                    lay["type"] = c
                elif v == "과목" and "name" not in lay:
                    lay["name"] = c
                elif v.startswith("기본") and "base" not in lay:
                    lay["base"] = c
                elif v.startswith("운영") and "oper" not in lay:
                    lay["oper"] = c
                elif v.startswith("개설") and ocol is None:
                    ocol = c
                for g in (1, 2, 3):
                    if v.startswith(f"{g}학년") and g not in gcol:
                        gcol[g] = c
            for g, c in gcol.items():
                s1, s2 = c, c + 1
                for cc in (c, c + 1):
                    t = re.sub(r"\s+", "", text(ws.cell(hr + 1, cc).value))
                    if t.startswith("1학기"):
                        s1 = cc
                    elif t.startswith("2학기"):
                        s2 = cc
                lay[f"g{g}s1"], lay[f"g{g}s2"] = s1, s2
            if ocol:
                lay["open1"], lay["open2"] = ocol, ocol + 1
                for cc in (ocol, ocol + 1):
                    t = re.sub(r"\s+", "", text(ws.cell(hr + 1, cc).value))
                    if t.startswith("1학기"):
                        lay["open1"] = cc
                    elif t.startswith("2학기"):
                        lay["open2"] = cc
            if "name" in lay and len(gcol) == 3:
                return lay
    raise ValueError("머리글(구분·교과(군)·과목·1학년·2학년·3학년)을 찾지 못했습니다. [열 확인]에서 직접 지정하세요.")


def detect_layout(path, sheet, max_rows=80, max_cols=24):
    """열 확인 화면용: (자동 인식한 열 지정 또는 None, 미리보기 표, 오류 문구)"""
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb[sheet]
    anchor = _merged_lookup(ws)
    try:
        lay, err = _find_layout(ws, anchor), ""
    except ValueError as exc:
        lay, err = None, str(exc)
    grid = []
    for r in range(1, min(ws.max_row, max_rows) + 1):
        grid.append([one_line(ws.cell(*anchor.get((r, c), (r, c))).value) if (r, c) in anchor and anchor[(r, c)][0] == r
                     else one_line(ws.cell(r, c).value) for c in range(1, min(ws.max_column, max_cols) + 1)])
    wb.close()
    return lay, grid, err


def layout_problems(lay):
    miss = [ROLE_LABEL[k] for k, _l, need in LAYOUT_ROLES if need and not lay.get(k)]
    out = [f"꼭 필요한 열이 비었습니다: {', '.join(miss)}"] if miss else []
    used = Counter(v for k, v in lay.items() if k not in ("header", "start") and v)
    dup = [col_letter(c) for c, n in used.items() if n > 1]
    if dup:
        out.append(f"같은 열을 두 역할에 지정했습니다: {', '.join(dup)}")
    return out


def _norm_block(raw, prev):
    b = re.sub(r"\s+", "", text(raw))
    if not b:
        return prev
    if "지정" in b:
        return "학교지정"
    if "선택군" in b:
        return b
    if "증배" in b:
        return "증배운영"
    if "학점" in b or "소계" in b or "총계" in b or "창의" in b:
        return "__합계__"
    return b


def _open_flag(v):
    t = text(v).upper().replace("○", "O").replace("×", "X").replace("0", "O")
    if t.startswith("O"):
        return True
    if t.startswith("X"):
        return False
    return None


def parse_curriculum(path, sheet, layout=None):
    """전학년 편성표 시트를 과목 행(학년·학기별)으로 바꾼다. (rows, report, blocks)"""
    wb = openpyxl.load_workbook(path, data_only=True)
    if sheet not in wb.sheetnames:
        raise ValueError(f"시트 '{sheet}'가 없습니다.")
    ws = wb[sheet]
    anchor = _merged_lookup(ws)
    lay = dict(layout) if layout else _find_layout(ws, anchor)
    probs = layout_problems(lay)
    if probs:
        wb.close()
        raise ValueError(" / ".join(probs))

    def val(r, c, fill=True):
        if not c:
            return None
        a = anchor.get((r, c), (r, c)) if fill else (r, c)
        return ws.cell(*a).value

    raws, report, badc = [], [], []
    prev_block = ""
    bcol = lay.get("block")
    for r in range(int(lay.get("start") or (lay.get("header", 0) + 2)), ws.max_row + 1):
        braw = val(r, bcol)
        blk = _norm_block(braw, prev_block) if bcol else "학교지정"
        if bcol and not text(braw) and blk.startswith("선택군") and (r, bcol) in anchor and anchor[(r, bcol)][0] == r:
            blk = f"선택군({r}행~)"     # 이름 없는 새 병합 칸 → 별도 묶음
        name_cell = (r, lay["name"])
        name_anchor = anchor.get(name_cell, name_cell)
        name = one_line(ws.cell(*name_anchor).value)
        if blk == "__합계__":
            prev_block = ""
            continue
        prev_block = blk
        cols, own = {}, {}
        for g in (1, 2, 3):
            for s in (1, 2):
                c = lay.get(f"g{g}s{s}")
                v = num(val(r, c))
                if v:
                    cols[(g, s)] = v
                v2 = num(val(r, c, False))
                if v2:
                    own[(g, s)] = v2
        if not name and not own:
            continue
        for (g, s), v in own.items():
            if v < 0:
                badc.append(f"{r}행 '{name}' {g}학년 {s}학기 학점 {fmt(v)}")
        for k_, lab_ in (("base", "기본 학점"), ("oper", "운영 학점")):
            v = num(val(r, lay.get(k_)))
            if v is not None and v < 0:
                badc.append(f"{r}행 '{name}' {lab_} {fmt(v)}")
        blk_anchor = anchor.get((r, bcol or 1), (r, bcol or 1))
        raws.append({
            "r": r, "block": blk, "block_key": (blk, blk_anchor), "area": one_line(val(r, lay.get("area"))),
            "type": one_line(val(r, lay.get("type"))), "name": name, "name_anchor": name_anchor,
            "is_cont": name_anchor != name_cell, "own": own,
            "base": num(val(r, lay.get("base"))), "oper": num(val(r, lay.get("oper"))), "cols": cols,
            "open": {1: _open_flag(val(r, lay.get("open1"), False)) if lay.get("open1") else None,
                     2: _open_flag(val(r, lay.get("open2"), False)) if lay.get("open2") else None},
        })
    if badc:
        wb.close()
        raise ValueError(f"'{sheet}' 시트에 0보다 작은 학점이 있어 읽지 않았습니다(지금 작업은 그대로): " + " / ".join(badc[:6])
                         + (f" 외 {len(badc) - 6}건" if len(badc) > 6 else "") + " — 편제표를 고친 뒤 다시 읽으세요.")
    nocache = 0       # 수식인데 저장된 계산값이 없는 칸(엑셀에서 열어 저장하지 않은 파일) — 그 학점은 빈칸으로 읽힘
    try:
        wbf = openpyxl.load_workbook(path)
        wsf = wbf[sheet]
        ccols = [lay.get(f"g{g}s{s}") for g in (1, 2, 3) for s in (1, 2)] + [lay.get("name"), lay.get("oper")]
        for r in range(int(lay.get("start") or (lay.get("header", 0) + 2)), ws.max_row + 1):
            for c in ccols:
                fv = wsf.cell(r, c).value if c else None
                if isinstance(fv, str) and fv.startswith("=") and ws.cell(r, c).value is None:
                    nocache += 1
        wbf.close()
    except Exception:
        nocache = 0
    wb.close()

    # 선택군(블록)별 편성 학년·학기 열과 '학생 1명이 이수하는 학점 합'(학급당 학점 점검용)
    block_cols = defaultdict(set)
    block_sum = defaultdict(float)
    block_label = {}
    for x in raws:
        if x["block"].startswith("선택군"):
            block_cols[x["block_key"]].update(x["cols"].keys())
            block_label[x["block_key"]] = x["block"]
            for gs, v in x["own"].items():
                block_sum[(x["block_key"], gs)] += v
    blocks = [{"block": block_label[k], "grade": gs[0], "sem": gs[1], "credits": v}
              for (k, gs), v in sorted(block_sum.items(), key=lambda t: (t[0][1], t[0][0][1]))]
    cont_area = defaultdict(list)
    for x in raws:
        if x["is_cont"]:
            cont_area[x["name_anchor"]].append(x["area"])

    rows = []
    nid = 1

    def add(**kw):
        nonlocal nid
        dept, why = guess_bucket(kw.get("area", ""), kw["name"])
        note = "; ".join(t for t in [kw.pop("note", ""), why] if t)
        pre = name_prefix(kw["name"])
        include = True
        if pre == "경남온":
            include = False
            note = "; ".join(t for t in [note, "경남온라인학교 과목 — 본교 교사 시수가 아니면 제외(기본 제외)"] if t)
        elif pre == "공동":
            include = False
            note = "; ".join(t for t in [note, "공동교육과정 — 본교가 거점이면 포함으로 바꾸세요(기본 제외)"] if t)
        if kw.pop("closed", False):
            include = False
        rows.append(new_row(id=nid, dept=dept, include=include, note=note, **kw))
        nid += 1

    for x in raws:
        if x["is_cont"] or not x["name"]:
            continue
        name = x["name"]
        parts = [p.strip() for p in re.split(r"↔|<->|⇄", name) if p.strip()]
        if x["block"].startswith("선택군"):
            cands = sorted(block_cols[x["block_key"]])
            if not cands:
                report.append(f"{x['r']}행 '{name}': 선택군 학기 칸이 비어 있어 건너뜀")
                continue
            o = x["open"]
            closed = o[1] is False and o[2] is False
            pick = [gs for gs in cands if o[gs[1]] is not False] if not closed else cands
            notes = []
            if not pick:
                pick = cands
                notes.append("개설 여부와 학기 칸이 맞지 않음 — 학기 확인")
            if closed:
                notes.append("개설 여부 X(미개설) — 기본 제외")
            for (g, s) in pick:
                own = x["cols"].get((g, s))
                cr = x["oper"] or own or x["base"] or 0
                n2 = list(notes)
                if own and x["oper"] and abs(own - x["oper"]) > 1e-9:
                    n2.append(f"운영학점 {fmt(x['oper'])}과 학기 칸 {fmt(own)}이 다름 — 학점 확인")
                add(grade=g, sem=s, block=x["block"], area=x["area"], name=name, credits=cr, mode="선택인원",
                    note="; ".join(n2), src_row=x["r"], closed=closed)
            continue
        if not x["cols"]:
            report.append(f"{x['r']}행 '{name}': 학년·학기 칸에 학점이 없어 건너뜀")
            continue
        mode = "선택인원" if x["block"] == "증배운영" else "학급수"
        if len(parts) == 2 and mode == "학급수":
            areas = [x["area"]] + cont_area.get(x["name_anchor"], [])
            for (g, s), v in sorted(x["cols"].items()):
                for i, p in enumerate(parts):
                    up = (i == 0) == (s == 1)
                    add(grade=g, sem=s, block=x["block"], area=areas[i] if i < len(areas) and areas[i] else p, name=p,
                        credits=v, mode="학급수/2(올림)" if up else "학급수/2(내림)",
                        note=f"교차 운영({name}) — 학기마다 학급 절반씩", src_row=x["r"])
            continue
        for (g, s), v in sorted(x["cols"].items()):
            add(grade=g, sem=s, block=x["block"], area=x["area"], name=name, credits=v, mode=mode, src_row=x["r"])
    rows.sort(key=lambda r: (r["grade"], r["sem"], 0 if r["mode"] != "선택인원" else 1, r["src_row"] or 0))
    for i, r in enumerate(rows, 1):
        r["id"] = i
    report.insert(0, f"'{sheet}' 시트에서 과목 행 {len(rows)}개(학년·학기별)를 읽었습니다. 선택과목 {sum(1 for r in rows if r['mode'] == '선택인원')}개.")
    if nocache:
        report.insert(1, f"⚠ 계산값이 저장되지 않은 수식 칸 {nocache}개는 빈칸으로 읽었습니다 — 편제표를 엑셀에서 한 번 열어 저장한 뒤 다시 읽으세요.")
    return rows, report, blocks, lay


CAREER_BLOCK = "창체(진로)"
CAREER_NAME = "진로(창체 학점)"


CAREER_CREDITS = 1     # 진로(창체) 자동 행 기본 학점 — 학교 기준(① 학교 정보)에서 학년·학기별로 바꿈


def career_credit(project, g, s):
    """그 학년·학기 진로(창체) 자동 행 학점(학교 기준). 0이면 행을 만들지 않음"""
    c = project.settings.get("criteria") or {}
    if not c.get("career_use", True):
        return 0.0
    v = (c.get("career") or {}).get(f"{g}-{s}", CAREER_CREDITS)
    return float(v or 0)


def sync_career_rows(project):
    """학년·학기마다 진로(창체) 행(학급 수 × 학교 기준 학점)을 자동으로 넣는다. 학점은 ① 학교 기준에서 정함.
    학점이 0이거나 '진로 자동 행 사용'을 끄면 그 행(과 배정)을 뺀다. 이미 있는 행의 담당·분배·포함 여부는 그대로 둔다."""
    keep = {(r["grade"], r["sem"]): r for r in project.rows if r.get("career")}
    out = [r for r in project.rows if not r.get("career")]
    if not out:                 # 편제표를 읽기 전에는 넣지 않음
        project.rows = out
        return
    for g in (1, 2, 3):
        for s in (1, 2):
            r = keep.get((g, s))
            cr_ = career_credit(project, g, s)
            if cr_ <= 0:
                if r is not None:
                    project.alloc.pop(str(r["id"]), None)
                continue
            if r is None:
                r = new_row(id=0, grade=g, sem=s, block=CAREER_BLOCK, area="창의적 체험활동", name=CAREER_NAME,
                            mode="학급수", dept="분배 필요", career=True,
                            note="창체 진로 시간을 학점으로 운영(학점은 ① 학교 기준) — 담당 교과로 분배(자동 배정 가능)")
                r["id"] = max([x["id"] for x in out + list(keep.values())] + [0]) + 1
                keep[(g, s)] = r
                project.alloc.setdefault(str(r["id"]), {"unit": "반", "parts": {}})
                r["include"] = True              # 새로 만든 행만 포함으로 시작 — 사용자가 끈 포함 여부는 그대로 둔다
            r["credits"] = cr_
            out.append(r)
    out.sort(key=lambda r: (r["grade"], r["sem"], 2 if r.get("career") else (0 if r["mode"] != "선택인원" else 1), r.get("src_row") or 0))
    project.rows = out


def load_curriculum(project, path, sheet, layout=None):
    rows, report, blocks, lay = parse_curriculum(path, sheet, layout)
    project.rows = rows
    project.blocks = blocks
    for r in rows:
        project.ensure_bucket(r["dept"])
    project.alloc = {}
    project.source = {"path": path, "sheet": sheet, "layout": lay}
    project.import_log = report
    for r in rows:
        if r["dept"] == "분배 필요" and r["include"]:
            project.alloc[str(r["id"])] = {"unit": "반", "parts": {}}
    sync_career_rows(project)
    validate_project(copy.deepcopy(project))      # 작업 파일과 같은 검사(통과해야 현재 작업을 바꿈)
    return report


def class_credit_check(project):
    """학년·학기별 학급 1개가 듣는 주당 학점 = 학교 지정 + 선택군 이수 학점 + 진로(창체) 1. 참고용(기준값과 비교하지 않음)"""
    out = []
    for g in (1, 2, 3):
        for s in (1, 2):
            fixed = 0.0
            for r in project.rows:
                if r["grade"] != g or r["sem"] != s or r.get("career") or r["mode"] == "선택인원" or r["block"] == "증배운영":
                    continue
                fixed += float(r["credits"] or 0) * (0.5 if r["mode"].startswith("학급수/2") else 1)
            el = sum(b["credits"] for b in project.blocks if b["grade"] == g and b["sem"] == s)
            car = sum(float(r["credits"] or 0) for r in project.rows if r.get("career") and r["grade"] == g and r["sem"] == s)
            tot = fixed + el + car
            out.append({"grade": g, "sem": s, "fixed": fixed, "elective": el, "career": car, "total": tot,
                        "target": None, "ok": True})
    return out


# ------------------------------------------------------------
# 이동수업 결과(만두 반편성·이동수업) 가져오기
# ------------------------------------------------------------
def read_move_result(path):
    """이동수업결과_*.xlsx(과목통계 시트) 또는 .mban 작업 파일 → {'grade':g|None, 'sems': {학기: {과목: (인원, 강좌)}}}"""
    warn = []
    if path.lower().endswith(".mban"):
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        grade = as_int(d.get("settings", {}).get("target_grade"))
        sems = {}
        subjects = d.get("subjects", {})
        all_sems = set(subjects) | {k for st in d.get("students", []) for k, v in st.get("electives", {}).items() if v}
        for sem in all_sems:
            dem = Counter()
            for st in d.get("students", []):
                dem.update(st.get("electives", {}).get(sem, []))
            sec = Counter()
            for b in d.get("moves", {}).get(sem, {}).get("blocks", []):
                for e in b.get("rooms", []):
                    sec[e.get("subject")] += 1
            names = list(subjects.get(sem, {}).keys()) or list(dem.keys())
            out = {}
            for s in names:
                manual = subjects.get(sem, {}).get(s, {}).get("sections")
                ok_m, v_m = count_cell(manual)
                if not ok_m:
                    warn.append(f"{sem} '{s}': 강좌 수 '{manual}'은(는) 0 이상 정수가 아님 — 강좌 수는 가져오지 않음(기존 분반 수 유지)")
                out[s] = (dem.get(s, 0), sec.get(s) if sec.get(s) else v_m)
            m = re.search(r"\d", str(sem))
            if m:
                sems[int(m.group(0))] = out
        return {"grade": grade, "sems": sems, "kind": "mban", "warn": warn}
    wb = openpyxl.load_workbook(path, data_only=True)
    sem = None
    m = re.search(r"_(\d)학기", os.path.basename(path))
    if m:
        sem = int(m.group(1))
    out = {}
    if "과목통계" in wb.sheetnames:
        ws = wb["과목통계"]
        head = [re.sub(r"\s+", "", text(c.value)) for c in ws[1]]
        def col(*keys):
            for i, h in enumerate(head):
                if any(k in h for k in keys):
                    return i
            return None
        ci, cn, cs = col("과목"), col("신청", "인원"), col("개설", "강좌수", "강좌")
        if ci is None or cn is None:
            raise ValueError("'과목통계' 시트에서 과목·신청 인원 열을 찾지 못했습니다.")
        for i, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
            nm = one_line(row[ci]) if ci < len(row) else ""
            if not nm:
                continue
            ok_n, v_n = count_cell(row[cn] if cn < len(row) else None)
            ok_s, v_s = count_cell(row[cs]) if cs is not None and cs < len(row) else (True, None)
            if not (ok_n and ok_s):     # 한 행을 모두 검사 — 음수·소수·글자면 그 과목은 가져오지 않음(기존 입력 유지)
                warn.append(f"과목통계 {i}행 '{nm}': 신청 인원·강좌 수는 0 이상 정수여야 함 — 이 과목은 가져오지 않음")
                continue
            out[nm] = (v_n or 0, v_s)
    elif "강좌별인원" in wb.sheetnames:
        ws = wb["강좌별인원"]
        head = [re.sub(r"\s+", "", text(c.value)) for c in ws[1]]
        ci, cn = head.index("과목"), head.index("인원")
        acc = defaultdict(lambda: [0, 0])
        broken = set()
        for i, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
            nm = one_line(row[ci])
            if nm:
                ok_n, v_n = count_cell(row[cn])
                if not ok_n:            # 과목통계와 같은 원칙: 강좌 하나라도 잘못되면 그 과목 전체를 가져오지 않음
                    warn.append(f"강좌별인원 {i}행 '{nm}': 인원 '{row[cn]}'은(는) 0 이상 정수가 아님 — 이 과목은 가져오지 않음(기존 입력 유지)")
                    broken.add(nm)
                acc[nm][0] += v_n or 0
                acc[nm][1] += 1
        out = {k: tuple(v) for k, v in acc.items() if k not in broken}
    else:
        wb.close()
        raise ValueError("이동수업 결과 파일이 아닙니다('과목통계' 또는 '강좌별인원' 시트 필요).")
    wb.close()
    return {"grade": None, "sems": {sem: out}, "kind": "xlsx", "warn": warn}


def match_move_result(project, grade, sem, data):
    """{과목: (인원, 강좌)}를 그 학년·학기 선택과목 행과 맞춘다. (짝 목록, 못 맞춘 과목)"""
    cands = [r for r in project.rows if r["grade"] == grade and r["sem"] == sem and not r.get("career")]
    by_key = defaultdict(list)
    for r in cands:
        by_key[subject_key(r["name"])].append(r)

    def one(rows, nm):
        """후보가 하나일 때만 확정. 여럿이면 ① 이름이 그대로 같은 행 ② 계산에 포함된 행으로 좁히고, 그래도 여럿이면 사용자에게 맡긴다."""
        if len(rows) == 1:
            return rows[0]
        same = [x for x in rows if one_line(x["name"]) == one_line(nm)]
        if len(same) == 1:
            return same[0]
        inc = [x for x in (same or rows) if x["include"]]
        return inc[0] if len(inc) == 1 else None

    pairs, miss = [], []
    for nm, (n, sec) in data.items():
        k = subject_key(nm)
        r = one(by_key[k], nm) if by_key.get(k) else None
        if r is None and not by_key.get(k):
            # 앞부분 일치(물리학 ↔ 물리학Ⅰ 등) — 후보 과목이 하나일 때만
            hits = [x for kk, xs in by_key.items() if kk.startswith(k) or k.startswith(kk) for x in xs]
            r = one(hits, nm) if hits else None
        if r is None:
            miss.append((nm, n, sec))
        else:
            pairs.append((r, nm, n, sec))
    return pairs, miss


def apply_move_pairs(pairs, set_actual=True):
    for r, _nm, n, sec in pairs:
        if not (count_cell(n)[0] and count_cell(sec)[0]):
            continue                               # 0 이상 정수가 아니면 넣지 않음(기존 입력 유지)
        r["students"] = n
        if r["mode"] in ("학급수", "학급수/2(올림)", "학급수/2(내림)"):
            continue
        if r["mode"] != "선택인원":
            r["mode"] = "선택인원"
        if set_actual and sec is not None:
            r["actual"] = sec


# ------------------------------------------------------------
# 계산(엑셀 수식과 같은 규칙)
# ------------------------------------------------------------
def _sections(mode, cls, n, div, direct):
    if mode == "학급수":
        return cls
    if mode == "학급수/2(올림)":
        return math.ceil(cls / 2)
    if mode == "학급수/2(내림)":
        return cls // 2
    if mode == "선택인원":
        if not n or not div:
            return 0
        return math.ceil(n / div - 1e-12)
    return direct or 0


def row_calc(project, r):
    """한 행의 반수·시수. 엑셀 '과목별시수' 시트 M~X열과 같은 값."""
    g = r["grade"]
    cls, div = project.cls_now(g), project.divisor(g, r["sem"])
    n = r.get("students")
    # 분반 수 입력은 '선택인원'·'직접'에서만 쓴다(학급수 계열로 바꾼 뒤 남은 예전 분반 수가 숨어서 계산되지 않게)
    direct = r.get("actual") if r["mode"] in ("선택인원", "직접") else None
    by_sec = r["mode"] == "선택인원" and n is None and direct is not None
    # 선택 인원 없이 분반 수만 넣은 과목: 분반 수를 그대로 기준 반수로 씀(사전 시뮬레이션·인원 미확정)
    calc = direct if by_sec else _sections(r["mode"], cls, n, div, direct)
    actual = direct if direct is not None else calc
    nn = n                    # 학급 수는 한 해만 쓰므로 '_n'(예전 다음 학년도) 값은 지금 값과 같다
    calc_n = calc
    actual_n = actual
    cr = float(r.get("credits") or 0)
    on = 1 if r.get("include") else 0
    return {"cls": cls, "by_sec": by_sec, "calc": calc, "actual": actual, "diff": actual - calc, "n_next": nn, "calc_n": calc_n,
            "actual_n": actual_n, "h_calc": cr * calc * on, "h_actual": cr * actual * on,
            "h_calc_n": cr * calc_n * on, "h_actual_n": cr * actual_n * on}


def alloc_of(project, rid):
    """분배: (단위 '반'|'시간', {담당: 값})"""
    a = project.alloc.get(str(rid))
    if not a:
        return "반", {}
    if "parts" not in a:
        return "반", {k: v for k, v in a.items() if v}
    return a.get("unit", "반"), {k: v for k, v in a.get("parts", {}).items() if v}


def alloc_taken(project, r, c=None):
    """분배로 다른 담당에게 가는 시수. {기준: {담당: 시수}} — 나머지는 원래 담당.
    반 단위: 시수 × 반수 ÷ max(실제 반수, 분배 반수 합) / 시간 단위: 적은 시간(그 기준 시수를 넘으면 비율로 줄임)"""
    unit, parts = alloc_of(project, r["id"])
    c = c or row_calc(project, r)
    tot = sum(parts.values())
    out = {k: {} for k in BASES}
    if tot <= 0:
        return out
    for k in BASES:
        h = c["h_" + k]
        if unit == "시간":
            coef = min(1.0, h / tot)
        else:
            m = max(c["actual"], tot)
            coef = h / m if m else 0
        for b, v in parts.items():
            out[k][b] = v * coef
    return out


PENDING = "분배 필요"


def is_liberal_row(r):
    """교양·진로(창체) 등 담당 교과를 정해 나눠야 하는 과목(원래 담당 '분배 필요')"""
    return r.get("dept") == PENDING


def aggregate_full(project):
    """담당별 학기별 시수와, 그중 교양·진로 배정으로 받은 시수.
    반환: (agg, lib) — 각각 {담당: {기준: [1학기, 2학기]}}"""
    def blank():
        return {k: [0.0, 0.0] for k in BASES}
    agg = {b["name"]: blank() for b in project.buckets}
    lib = {b["name"]: blank() for b in project.buckets}
    for r in project.rows:
        c = row_calc(project, r)
        s = 0 if r["sem"] == 1 else 1
        taken = alloc_taken(project, r, c)
        lb = is_liberal_row(r)
        for k in BASES:
            given = sum(taken[k].values())
            agg.setdefault(r["dept"], blank())[k][s] += c["h_" + k] - given
            for b2, h in taken[k].items():
                agg.setdefault(b2, blank())[k][s] += h
                if lb:
                    lib.setdefault(b2, blank())[k][s] += h
    return agg, lib


def aggregate(project):
    return aggregate_full(project)[0]


def avg2(x):
    return (x[0] + x[1]) / 2


def summary(project, teachers=None):
    """담당·교과별 요약. teachers 생략 시 기준 학년도 교사 수.
    줄마다 hours(시수), lib(그중 교양·진로 배정), per(교사 1명당 시수), lib_per(1인 교양·진로 몫)"""
    t = project.teachers if teachers is None else teachers
    tsem = teachers_sem(project, teachers)          # 학기별 교사 수(학기 기간제 반영)
    agg, libh = aggregate_full(project)
    zero = {k: [0.0, 0.0] for k in BASES}

    def per_of(h, n):
        """n = 교사 수(숫자) 또는 [1학기, 2학기]. 한 학기가 0명이면 연간 교사 수로 나눔"""
        ns = list(n) if isinstance(n, (list, tuple)) else [n, n]
        avg_n = (ns[0] + ns[1]) / 2
        ns = [x if x > 1e-9 else avg_n for x in ns]
        return {k: [h[k][i] / ns[i] for i in (0, 1)] for k in BASES}

    def sem_sum(names):
        out = [0.0, 0.0]
        for n in names:
            v = tsem(n)
            out[0] += v[0]
            out[1] += v[1]
        return out
    lines = []
    tot = {"teachers": 0.0, "lib": {k: [0.0, 0.0] for k in BASES}, **{k: [0.0, 0.0] for k in BASES}}
    tot_ts = [0.0, 0.0]
    for dept, names in project.depts():
        kinds = {n: project.bucket(n)["kind"] for n in names}
        if all(k == "special" for k in kinds.values()):
            continue
        normal = [n for n in names if kinds[n] == "normal"]
        detail = len(names) > 1
        T = sum(float(t.get(n, 0) or 0) for n in normal)
        TS = sem_sum(normal)
        hours = {k: [sum(agg[n][k][i] for n in names) for i in (0, 1)] for k in BASES}
        lib = {k: [sum(libh.get(n, zero)[k][i] for n in names) for i in (0, 1)] for k in BASES}
        if detail:
            lines.append({"level": "dept", "dept": dept, "name": f"{dept} 계", "kind": "subtotal", "teachers": T, "tsem": TS, "hours": hours, "lib": lib})
            for n in names:
                tn = float(t.get(n, 0) or 0) if kinds[n] == "normal" else None
                per = lper = None
                if kinds[n] == "normal" and tn:
                    per = per_of(agg[n], tsem(n))            # 세부: 자기 과목 시수만(공통 시수는 교과 계에서만)
                    lper = per_of(libh.get(n, zero), tsem(n))
                lines.append({"level": "detail", "dept": dept, "name": n, "kind": kinds[n], "teachers": tn,
                              "hours": agg[n], "lib": libh.get(n, zero), "per": per, "lib_per": lper})
        else:
            n = names[0]
            k0 = kinds[n]
            lines.append({"level": "dept", "dept": dept, "name": n, "kind": k0,
                          "teachers": T if k0 == "normal" else None, "tsem": TS, "hours": hours, "lib": lib})
        tot["teachers"] += T
        tot_ts[0] += TS[0]
        tot_ts[1] += TS[1]
        for k in BASES:
            for i in (0, 1):
                tot[k][i] += hours[k][i]
                tot["lib"][k][i] += lib[k][i]
    for ln in lines:
        if ln["level"] == "dept" and ln.get("teachers"):
            ln["per"] = per_of(ln["hours"], ln["tsem"])
            ln["lib_per"] = per_of(ln["lib"], ln["tsem"])
        ln.setdefault("per", None)
        ln.setdefault("lib_per", None)
    specials = []
    for b in project.buckets:
        if b["kind"] == "special":
            n = b["name"]
            tn = float(t.get(n, 0) or 0)
            specials.append({"name": n, "teachers": tn, "tsem": tsem(n), "hours": agg[n], "lib": libh.get(n, zero),
                             "per": per_of(agg[n], tsem(n)) if tn else None, "lib_per": per_of(libh.get(n, zero), tsem(n)) if tn else None})
    tot["tsem"] = tot_ts
    tot["per"] = per_of(tot, tot_ts) if tot["teachers"] else None
    tot["lib_per"] = per_of(tot["lib"], tot_ts) if tot["teachers"] else None
    # 진로전담·수석교사까지 넣은 전체(참고)
    al = {"teachers": tot["teachers"] + sum(sp["teachers"] for sp in specials),
          "tsem": [tot_ts[i] + sum(sp["tsem"][i] for sp in specials) for i in (0, 1)]}
    for k in BASES:
        al[k] = [tot[k][i] + sum(sp["hours"][k][i] for sp in specials) for i in (0, 1)]
    al["lib"] = {k: [tot["lib"][k][i] + sum(sp["lib"][k][i] for sp in specials) for i in (0, 1)] for k in BASES}
    al["per"] = per_of(al, al["tsem"]) if al["teachers"] else None
    al["lib_per"] = per_of(al["lib"], al["tsem"]) if al["teachers"] else None
    tot["all"] = al
    return lines, tot, specials


# ------------------------------------------------------------
# 교양·진로 자동 배정 — 진로전담·수석교사 제외, 학기별 교사 1명당 시수가 고르게
# ------------------------------------------------------------
BALANCE_W = 0.5       # (1.3.1까지 쓰던 '두 학기 차이 줄이기' 무게 — 지금은 쓰지 않음, 예전 작업 파일 호환용)
SEM_W = 0.1           # 자동 배정 보조 무게: 1·2학기 평균(주 기준)에 더해 '그 학기 부담'을 얼마나 볼지(0 = 1·2학기 평균만) — ④ 창에서 바꿈
AUTO_BASIS = "max"    # 자동 배정 비교 기준: 교과·학기마다 '선택 인원 기준 시수'와 '실제 운영 시수' 중 많은 쪽


def auto_assign_units(project):
    """자동 배정 단위. 세부 과목이 있는 교과(사회·과학)는 교과 하나로 묶는다:
    부담 = 교과 전체 시수(세부 + 교과 공통) ÷ 교과 전체 교사 수(= 화면의 '교과 계'), 받은 반은 교과 공통 줄(사회(공통) 등)에 넣는다.
    반환: [{key, label, members, normal, target, T}] — 진로전담·수석·교사 0명 교과는 뺀다."""
    out = []
    for dept, names in project.depts():
        kinds = {n: project.bucket(n)["kind"] for n in names}
        normal = [n for n in names if kinds[n] == "normal"]
        if not normal:
            continue
        T = sum(float(project.teachers.get(n, 0) or 0) for n in normal)
        if T <= 0:
            continue
        ts_ = teachers_sem(project)
        TS0 = [sum(ts_(n)[i] for n in normal) for i in (0, 1)]       # 학기별 실제 교사 수(0이면 그 학기에는 배정 안 함)
        TS = [x if x > 1e-9 else T for x in TS0]
        if len(names) > 1:
            commons = [n for n in names if kinds[n] == "common"]
            out.append({"key": dept, "label": f"{dept}(교과 전체)", "members": list(names), "normal": normal,
                        "target": commons[0] if commons else None, "T": T, "TS": TS, "TS0": TS0})
        else:
            out.append({"key": normal[0], "label": normal[0], "members": [normal[0]], "normal": normal, "target": normal[0], "T": T, "TS": TS, "TS0": TS0})
    return out


def auto_assign_eligible(project):
    return [u["key"] for u in auto_assign_units(project)]


def auto_assign(project, eligible=None, keep_manual=True, keep_special=True, keep_cleared=False):
    """'분배 필요'(교양·진로) 과목을 반 단위로 교과에 나눈다. 진로전담·수석교사와 교사 0명 교과는 넣지 않는다.
    규칙: 한 반씩, 그 반을 받은 뒤의 '1·2학기 평균 시수'(학기마다 교과 시수 ÷ 그 학기 교사 수, 이미 받은 교양 포함, 두 학기 평균)가
    가장 작은 교과에 준다 — 1·2학기 평균이 이미 높은 교과는 한 학기가 가볍더라도 받지 않는다.
    보조로 그 학기 부담(학기 평균)도 작은 무게(sem_w)로 함께 본다(같은 수준이면 그 학기가 가벼운 교과).
    비교하는 교과 시수는 교과·학기마다 '선택 인원 기준'(선택 인원 ÷ 분반 기준 인원으로 만든 반수, 인원이 없으면 입력한 분반 수)과
    '실제 운영'(이동수업으로 실제 여는 반) 시수 중 많은 쪽.
    사회·과학처럼 세부 과목이 있는 교과는 '교과 계'(세부 + 교과 공통 시수 ÷ 교과 전체 교사 수)로 비교하고,
    받은 반은 세부 과목이 아니라 교과 공통 줄(사회(공통)·과학(공통))에 넣는다(공통 시수처럼 교과 계에서만 계산).
    같으면 ① 두 학기 평균이 작은 교과 ② 이 과목을 이미 받은 교과 ③ 목록 순서. 학점이 큰 과목부터.
    keep_manual=True면 사용자가 직접 고친 과목은 그대로 둔다.
    keep_special=True면 진로전담·수석교사에게 직접 준 반은 남기고 나머지 반만 나눈다.
    keep_cleared=True면 ④에서 비워 둔 과목(배정 기록은 있는데 비어 있고 '자동'이 아님)은 그대로 비워 둔다. 반환: 배정한 과목 수"""
    units = auto_assign_units(project)
    if eligible is None and getattr(project, "auto_excl", None):      # ④에서 뺀 교과는 계속 뺌(⑥ 재배정 포함)
        units = [u for u in units if u["key"] not in project.auto_excl]
    if eligible is not None:
        want = set(eligible)
        units = [u for u in units if u["key"] in want or any(m in want for m in u["members"])]
    targets = []
    for r in project.rows:
        if not is_liberal_row(r) or not r["include"]:
            continue
        a = project.alloc.get(str(r["id"])) or {}
        unit, old = alloc_of(project, r["id"])
        if keep_manual and old and not a.get("auto", False):
            continue
        if keep_cleared and str(r["id"]) in project.alloc and not old and not a.get("auto", False):
            continue
        fixed = {k: v for k, v in old.items() if keep_special and unit == "반" and project.bucket(k) and project.bucket(k)["kind"] == "special"}
        targets.append((r, fixed))
        project.alloc[str(r["id"])] = {"unit": "반", "parts": dict(fixed), "auto": True}
    if not targets or not units:
        return 0          # 받을 교과가 없으면 예전 자동 배정은 비운 채 '분배 필요'로 남김(확인할 점에 나옴)
    agg, _ = _gross_aggregate_full(project)
    deductions = external_hours(project)
    for b_, v_ in agg.items():
        for basis in BASES:
            v_[basis] = [v_[basis][i] - deductions[b_][i] for i in (0,1)]
    for b_, v_ in agg.items():          # 비교용 시수 = 두 기준 중 많은 쪽(교과·학기마다)
        v_[AUTO_BASIS] = [max(v_["calc"][i], v_["actual"][i]) for i in (0, 1)]
    tsf = teachers_sem(project)

    def own(n, i):
        t_ = tsf(n)[i]
        return max(0.,agg[n][AUTO_BASIS][i]) / t_ if t_ > 1e-9 else float("inf")
    # 부담 B = 1·2학기 평균 시수 A(= (1학기 평균 + 2학기 평균) ÷ 2, 화면 '두 학기 평균'과 같은 값, 사회·과학은 교과 계)
    #        + w × (더 무거운 학기 평균 − A)  — 뒤 항은 한 학기에 너무 쏠리지 않게 보는 보조(작은 무게 w, 0이면 A만).
    # 반은 '받은 뒤의 B'가 가장 작은 교과에 준다(최댓값 최소화) → 1·2학기 평균이 이미 높은 교과는
    # 한 학기가 가볍더라도 다른 교과가 그 수준까지 찬 뒤에만 받는다.
    w = float(getattr(project, "sem_w", SEM_W))
    uh = [[sum(agg[mm][AUTO_BASIS][i] for mm in u["members"]) for i in (0, 1)] for u in units]   # 교과별 학기 시수

    def unit_hours(k,i):
        return sum(max(0.,agg[n][AUTO_BASIS][i]) for n in units[k]["members"])

    def annual(k):
        T0, T1 = units[k]["TS"]
        return (unit_hours(k,0) / T0 + unit_hours(k,1) / T1) / 2

    def burden(k):
        T0, T1 = units[k]["TS"]
        L0, L1 = unit_hours(k,0) / T0, unit_hours(k,1) / T1
        A = (L0 + L1) / 2
        return A + w * (max(L0, L1) - A)

    def after(k, i, h):
        """반 하나(h시간)를 k 교과의 i학기에 준 뒤의 (부담, 1·2학기 평균)"""
        dest = dest_of(units[k], i)
        agg[dest][AUTO_BASIS][i] += h
        out = (burden(k), annual(k))
        agg[dest][AUTO_BASIS][i] -= h
        return out
    targets.sort(key=lambda x: (-float(x[0]["credits"] or 0), x[0]["grade"], x[0]["sem"], x[0]["id"]))
    secs = []               # 자동으로 준 반: [행 id, 학기, 학점, 교과 번호, 받은 담당]

    def dest_of(u, i):
        return u["target"] or min([n for n in u["normal"] if tsf(n)[i] > 1e-9] or u["normal"],
                                  key=lambda n: (round(own(n, i), 6), u["normal"].index(n)))
    for r, fixed in targets:
        i = 0 if r["sem"] == 1 else 1
        c = row_calc(project, r)
        cr = float(r["credits"] or 0)
        got = Counter()
        cand = [k for k in range(len(units)) if units[k]["TS0"][i] > 1e-9]     # 그 학기에 교사가 있는 교과만
        for _sec in range(max(0, int(round(c["actual"] - sum(fixed.values()))))):
            if not cand:
                break                                  # 받을 교과가 없으면 '분배 필요'로 남김(확인할 점에 나옴)
            ui = min(cand, key=lambda k: (round(after(k, i, cr)[0], 6), round(after(k, i, cr)[1], 6), 0 if got[k] else 1, k))
            dest = dest_of(units[ui], i)
            agg[dest][AUTO_BASIS][i] += cr
            uh[ui][i] += cr
            secs.append([r["id"], i, cr, ui, dest])
            got[ui] += 1
    # 다듬기: 한 반씩 정하는 방식(탐욕)은 전체로 가장 고른 배정을 보장하지 않으므로,
    # 자동으로 준 반을 다른 교과로 옮기거나 두 교과가 서로 바꿔 두 교과 중 더 높은 부담이 내려가면 바꾼다(직접 고친 몫·진로전담/수석 몫은 그대로)
    def pair_max(a, b):
        return max(burden(a), burden(b))

    def shift(sec, ui):
        """반 하나(sec)를 ui 교과로 옮김(되돌릴 때도 씀). 반환: 이전 교과 번호"""
        _rid, i_, cr_, old_u, old_d = sec
        agg[old_d][AUTO_BASIS][i_] -= cr_
        uh[old_u][i_] -= cr_
        nd = dest_of(units[ui], i_)
        agg[nd][AUTO_BASIS][i_] += cr_
        uh[ui][i_] += cr_
        sec[3], sec[4] = ui, nd
        return old_u

    for _round in range(60):
        better = False
        for sec in secs:                                   # ① 한 반 옮기기
            i_ = sec[1]
            for v in range(len(units)):
                if v == sec[3] or units[v]["TS0"][i_] <= 1e-9:
                    continue
                a = sec[3]
                f0 = pair_max(a, v)
                shift(sec, v)
                if pair_max(a, v) < f0 - 1e-9:
                    better = True
                else:
                    shift(sec, a)
        for x in range(len(secs)):                         # ② 두 반 바꾸기(학기·학점이 다를 때 의미 있음)
            for y in range(x + 1, len(secs)):
                s1_, s2_ = secs[x], secs[y]
                if s1_[3] == s2_[3] or (s1_[1] == s2_[1] and abs(s1_[2] - s2_[2]) < 1e-9):
                    continue
                if units[s2_[3]]["TS0"][s1_[1]] <= 1e-9 or units[s1_[3]]["TS0"][s2_[1]] <= 1e-9:
                    continue                               # 그 학기에 교사가 없는 교과로는 옮기지 않음
                a, b = s1_[3], s2_[3]
                f0 = pair_max(a, b)
                shift(s1_, b)
                shift(s2_, a)
                if pair_max(a, b) < f0 - 1e-9:
                    better = True
                else:
                    shift(s1_, a)
                    shift(s2_, b)
        if not better:
            break
    for r, fixed in targets:
        parts = Counter(fixed)
        for sec in secs:
            if sec[0] == r["id"]:
                parts[sec[4]] += 1
        project.alloc[str(r["id"])] = {"unit": "반", "parts": dict(parts), "auto": True}
    return len(targets)


# ------------------------------------------------------------
# 기존 자료(학교 정보) 불러오기 — .sisu 작업 파일 또는 교사 수가 있는 엑셀
# ------------------------------------------------------------
TEACHER_ALIAS = [
    ("사회(윤리)", ["윤리", "도덕"]), ("사회(지리)", ["지리"]), ("사회(역사)", ["역사", "한국사"]),
    ("사회(일반사회)", ["일사", "일반사회", "일반 사회"]), ("과학(물리)", ["물리"]), ("과학(화학)", ["화학"]),
    ("과학(생명과학)", ["생물", "생명"]), ("과학(지구과학)", ["지학", "지구"]),
    ("기술·가정", ["기술", "기가", "가정"]), ("진로전담교사", ["진로"]), ("수석교사", ["수석"]),
]


def map_teacher_name(project, raw):
    """'국어과'·'일사'·'물리' 같은 이름을 담당 이름으로. 교과 합계(사회과·과학과)는 ('__dept__', 교과)"""
    t = re.sub(r"\s+", "", one_line(raw))
    if not t:
        return None
    names = {re.sub(r"\s+", "", b["name"]): b["name"] for b in project.buckets}
    if t in names:
        return names[t]
    t2 = re.sub(r"(교과|과)$", "", t)
    if t2 in names:
        return names[t2]
    for b, words in TEACHER_ALIAS:
        if any(t2.startswith(w) or t2 == w for w in words):
            return b
    depts = {d for d, _n in project.depts()}
    if t2 in depts:
        return ("__dept__", t2)
    return None


def read_school_info(project, path):
    """다른 파일에서 학교 정보만 가져올 값을 찾는다. 반환: {'teachers':{}, 'settings':{}, 'buckets':[], 'notes':[], 'source':''}"""
    out = {"teachers": {}, "temps": {}, "temps_s": {}, "settings": {}, "buckets": [], "notes": [], "source": os.path.basename(path)}
    if path.lower().endswith(PROJECT_EXT):
        old = Project.load(path)
        out["teachers"] = dict(old.teachers)
        out["temps"] = dict(old.temps)
        out["temps_s"] = copy.deepcopy(old.temps_s)
        out["buckets"] = [dict(b) for b in old.buckets]
        for k in SETTING_KEYS:
            out["settings"][k] = copy.deepcopy(old.settings.get(k))
        out["notes"].append(f"작업 파일에서 학교 이름·학년도·학급 수·기준 값·교사 수 {len(old.teachers)}개 담당을 찾았습니다.")
        return out
    wb = openpyxl.load_workbook(path, data_only=True)
    best = None
    for ws in wb.worksheets:
        found, dept_tot, miss, temps, temps_s = {}, {}, [], {}, {}
        exact_hit = set()
        for r in range(1, min(ws.max_row, 80) + 1):
            heads = {c: re.sub(r"\s+", "", text(ws.cell(r, c).value)) for c in range(1, min(ws.max_column, 30) + 1)}
            tcol = next((c for c, h in heads.items() if "교사" in h and "평균" not in h and "시수" not in h and "기간제" not in h), None)
            if not tcol:
                continue
            # 이름 열: 담당·세부·교과·구분·과목이 들어간 머리글(시수·교사·합계 같은 숫자 열 제목은 제외).
            # 이름 열이 없는 줄(병합된 큰 제목 줄 등)은 머리글로 보지 않음
            def name_rank(h):
                if not h or any(w in h for w in ("시수", "교사", "기간제", "합계", "평균", "인원", "학기")):
                    return None
                if "담당" in h or "세부" in h:
                    return 0
                if h.startswith("교과"):
                    return 1
                if h.startswith("구분") or h.startswith("과목"):
                    return 2
                return None
            ncands = sorted((name_rank(h), c) for c, h in heads.items() if c < tcol and name_rank(h) is not None)
            if not ncands:
                continue
            kcol = next((c for c, h in heads.items() if "기간제" in h and "학기" not in h and c != tcol), None)   # 정원외 기간제 열(1년)
            s1col = next((c for c, h in heads.items() if h.startswith("1학기") and "기간제" in h), None)          # 1학기만 기간제
            s2col = next((c for c, h in heads.items() if h.startswith("2학기") and "기간제" in h), None)          # 2학기만 기간제
            t_is_regular = "정교사" in heads[tcol]                                               # 그 열이 정교사만이면 합계 = 정교사 + 기간제
            ncol = ncands[0][1]
            for rr in range(r + 1, min(ws.max_row, r + 60) + 1):
                nm = ws.cell(rr, ncol).value
                v = num(ws.cell(rr, tcol).value)
                nmt = re.sub(r"\s+", "", one_line(nm))
                lab = re.sub(r"\s+", "", text(ws.cell(rr, 1).value)) if ncol != 1 else ""
                # 합계·소계·설명 줄은 건너뜀('진로전담·수석교사 제외' 같은 합계 줄이 진로전담교사로 읽히지 않게)
                if nm is None or v is None or nmt.startswith("(") or nmt in ("전체", "합계", "계", "소계", "총계") \
                        or lab in ("전체", "합계", "총계") or any(w in nmt for w in ("제외", "포함", "합계", "소계")):
                    continue
                k = (num(ws.cell(rr, kcol).value) or 0) if kcol else 0
                k1 = (num(ws.cell(rr, s1col).value) or 0) if s1col else 0
                k2 = (num(ws.cell(rr, s2col).value) or 0) if s2col else 0
                total = v + k + 0.5 * (k1 + k2) if t_is_regular else v
                if not t_is_regular and total + 1e-9 < k + 0.5 * (k1 + k2):
                    out["notes"].append(f"'{one_line(nm)}': 교사 수 합계 {fmt(v)}명이 기간제 {fmt(k + 0.5 * (k1 + k2))}명보다 작아 합계를 기간제 기준으로 고침")
                    total = k + 0.5 * (k1 + k2)
                m = map_teacher_name(project, nm)
                if m is None:
                    miss.append(one_line(nm))
                elif isinstance(m, tuple):
                    dept_tot[m[1]] = total
                elif m not in found or (nmt == re.sub(r"\s+", "", m) and m not in exact_hit):
                    if nmt == re.sub(r"\s+", "", m):
                        exact_hit.add(m)            # 담당 이름이 그대로 같은 줄이 별칭으로 맞춘 줄보다 우선
                    found[m] = total
                    temps[m] = k
                    if k1 or k2:
                        temps_s[m] = [k1, k2]
                    else:
                        temps_s.pop(m, None)
        if found and (best is None or len(found) > len(best[1])):
            best = (ws.title, found, dept_tot, miss, temps, temps_s)
    wb.close()
    if not best:
        out["notes"].append("교사 수 표(머리글에 '교사'가 들어간 열)를 찾지 못했습니다.")
        return out
    title, found, dept_tot, miss, temps, temps_s = best
    out["teachers"] = found
    out["temps"] = {k: v for k, v in temps.items() if v}
    out["temps_s"] = temps_s
    out["notes"].append(f"'{title}' 시트에서 교사 수 {len(found)}개 담당을 찾았습니다."
                        + (f" 정원외 기간제 {fmt(sum(temps.values()))}명 포함." if any(temps.values()) else " (기간제 열이 없어 모두 정교사로 넣음)"))
    for d, v in dept_tot.items():
        sub = [b["name"] for b in project.buckets if b["dept"] == d and b["kind"] == "normal"]
        got = sum(found.get(n, 0) for n in sub)
        if sub and not any(n in found for n in sub):
            out["notes"].append(f"{d} 교사 {fmt(v)}명은 세부 과목별 수가 없어 넣지 않았습니다 — 세부별로 직접 넣으세요.")
        elif abs(got - v) > 1e-9:
            out["notes"].append(f"{d} 합계 {fmt(v)}명 ≠ 세부 합 {fmt(got)}명 — 확인하세요.")
    for m in sorted(set(miss))[:10]:
        out["notes"].append(f"'{m}'은 담당 이름과 맞지 않아 건너뜀")
    return out


def _apply_school_info_unchecked(project, info):
    for b in info.get("buckets", []):
        cur = project.bucket(b["name"])
        if cur is not None and (cur.get("dept"), cur.get("kind")) != (b.get("dept"), b.get("kind")) and b.get("kind") in KIND_LABEL:
            cur["dept"], cur["kind"] = b.get("dept", cur["dept"]), b["kind"]      # 작년 파일의 담당 정의(묶음·구분)를 따름
        if cur is None:
            project.buckets.insert(len(project.buckets) if b["kind"] == "special" else
                                   next((i for i, x in enumerate(project.buckets) if x["kind"] in ("pending", "special")), len(project.buckets)), dict(b))
    for k, v in info.get("settings", {}).items():
        if v is not None:
            project.settings[k] = copy.deepcopy(v)
    for n, v in info.get("teachers", {}).items():
        project.teachers[n] = v
        project.temps[n] = float(info.get("temps", {}).get(n, 0) or 0)
        ts_ = (info.get("temps_s") or {}).get(n)
        if ts_:
            project.temps_s[n] = list(ts_)
        else:
            project.temps_s.pop(n, None)
    if project.rows:
        sync_career_rows(project)


def apply_school_info(project, info):
    proposed = copy.deepcopy(project)
    _apply_school_info_unchecked(proposed, info)
    validate_project(proposed)
    project.__dict__.update(proposed.__dict__)


SC_KEYS = {"reg": "delta", "tmp": "delta_t", "s1": "delta_s1", "s2": "delta_s2"}


def sc_delta(sc, name, part="reg"):
    """안의 증감: part='reg' 정교사(예전 판의 '증감'도 정교사로 봄), 'tmp' 정원외 기간제(1년),
    's1'/'s2' 한 학기만 근무하는 기간제(1학기만·2학기만 — 교사 수에는 0.5명씩, 그 학기 계산에는 1명)"""
    d = sc.get(SC_KEYS[part], {}) or {}
    return float(d.get(name, 0) or 0)


def sc_counts(project, sc, n):
    """안의 (정교사, 기간제, 1학기만, 2학기만) — 0보다 작아지지 않게(엑셀과 같은 규칙)"""
    b1, b2 = project.temp_s(n)
    return (max(0.0, project.regular(n) + sc_delta(sc, n, "reg")), max(0.0, project.temp(n) + sc_delta(sc, n, "tmp")),
            max(0.0, b1 + sc_delta(sc, n, "s1")), max(0.0, b2 + sc_delta(sc, n, "s2")))


def sc_negative(project, sc):
    """증감 때문에 0보다 작아지는 담당 목록(0으로 계산함)"""
    out = []
    for b in project.buckets:
        if b["kind"] in ("normal", "special") and sc:
            n = b["name"]
            b1, b2 = project.temp_s(n)
            if (project.regular(n) + sc_delta(sc, n, "reg") < -1e-9 or project.temp(n) + sc_delta(sc, n, "tmp") < -1e-9
                    or b1 + sc_delta(sc, n, "s1") < -1e-9 or b2 + sc_delta(sc, n, "s2") < -1e-9):
                out.append(n)
    return out


def scenario_teachers(project, sc, parts=False):
    """안의 담당별 교사 수 = 현재 교사 수 + 정교사 증감 + 정원외 기간제 증감 + 0.5 × (1학기만 + 2학기만 기간제).
    parts=True면 {담당: (정교사, 기간제(학기 기간제 0.5씩 포함), 합계)}"""
    t = {}
    for b in project.buckets:
        if b["kind"] in ("normal", "special"):
            n = b["name"]
            reg, tmp, s1, s2 = sc_counts(project, sc, n)
            tmp = tmp + 0.5 * (s1 + s2)
            t[n] = (reg, tmp, reg + tmp) if parts else reg + tmp
    return t


def scenario_teachers_sem(project, sc):
    """학기별 교사 수 {담당: [1학기, 2학기]} — 1학기만 기간제는 1학기에만 1명, 2학기만 기간제는 2학기에만 1명"""
    t = {}
    for b in project.buckets:
        if b["kind"] in ("normal", "special"):
            n = b["name"]
            reg, tmp, s1, s2 = sc_counts(project, sc, n)
            t[n] = [reg + tmp + s1, reg + tmp + s2]
    return t


def teachers_sem(project, teachers=None):
    """학기별 교사 수 조회 함수: 프로젝트에 _tsem(안의 학기별 교사 수)이 있으면 그것, 없으면 두 학기 같은 값"""
    t = project.teachers if teachers is None else teachers
    ts = getattr(project, "_tsem", None) if teachers is None else None

    def f(n):
        if ts and n in ts:
            return list(ts[n])
        if teachers is None:
            return project.sem_teachers(n)          # 학교 정보의 1학기만·2학기만 기간제 반영
        v = float(t.get(n, 0) or 0)
        return [v, v]
    return f


def clear_liberal(project):
    """교양·진로(분배 필요) 과목의 배정을 모두 비운다(진로전담·수석 몫 포함). 과목 시수 나누기(시간 단위)는 그대로."""
    n = 0
    for r in project.rows:
        if is_liberal_row(r):
            if alloc_of(project, r["id"])[1]:
                n += 1
            project.alloc[str(r["id"])] = {"unit": "반", "parts": {}, "auto": False}
    return n


def sc_has_delta(sc):
    return any(abs(float(v or 0)) > 1e-9 for key in SC_KEYS.values() for v in ((sc or {}).get(key) or {}).values())


def scenario_project(project, sc, edit=False):
    """정원 조정 후 프로젝트: 교사 수 = 현재 + 증감(학기 기간제 포함). 교양·진로 배정은 ④ 배정 그대로.
    edit=True면 배정 사전을 원래 것과 같이 씀. sc가 None이거나 증감이 없으면 원래 프로젝트."""
    if sc is None:
        return project
    if not sc_has_delta(sc):
        return project
    sp = copy.copy(project)
    sp._sc = sc
    sp.teachers = scenario_teachers(project, sc)
    sp._tsem = scenario_teachers_sem(project, sc)
    cnt = {n: sc_counts(project, sc, n) for n in project.teachers}
    sp.temps = {n: c[1] for n, c in cnt.items()}
    sp.temps_s = {n: [c[2], c[3]] for n, c in cnt.items()}
    # 교양·진로 배정은 ④ 것 그대로(④ 자동 배정이 이미 ⑥ 조정 후 인원으로 나눔) — edit면 같은 사전
    sp.alloc = project.alloc if edit else copy.deepcopy(project.alloc)
    return sp


def assign_view(project):
    """④ 자동 배정이 쓰는 프로젝트: 교사 수 = ⑥ 정원 조정 후(증감 반영), 배정 사전은 원래 것을 같이 씀"""
    sc = project.scenarios[0] if project.scenarios else None
    return scenario_project(project, sc, edit=True) if sc else project


def reassign_auto(project):
    """'자동' 과목을 ⑥ 정원 조정 후 교사 수로 다시 나눔(직접 고친 과목·비워 둔 과목·진로전담/수석 몫·④에서 뺀 교과는 그대로).
    입력이 바뀔 때마다 불러 ④·⑤·⑥·엑셀이 같은 배정을 보게 한다."""
    if not project.rows:
        return 0
    return auto_assign(assign_view(project), keep_manual=True, keep_special=True, keep_cleared=True)


def active_scenario(project):
    """지금 고른 안(None = 현재)"""
    i = getattr(project, "active", -1)
    return project.scenarios[i] if isinstance(i, int) and 0 <= i < len(project.scenarios) else None


# ------------------------------------------------------------
# 교과별 세부 시수 — 교과(세부)마다 어떤 과목을 학년·학기별로 몇 시간 맡는지
# ------------------------------------------------------------
GS = [(g, s_) for g in (1, 2, 3) for s_ in (1, 2)]
DETAIL_ORDER = {"교과": 0, "공통": 1, "나눠 받음": 2, "교양": 3, "진로(창체)": 4, "미배정": 5}


def detail_items(project):
    """담당(세부)별 과목 목록(실제 운영 기준). {담당: [항목]}
    항목: grade, sem, name, block, credits, sections(반수, 시간 단위로 나눈 몫이면 None), hours, kind, note
    kind — 교과(자기 교과 과목) · 공통(통합사회·통합과학 등 교과 공통 줄) · 나눠 받음(다른 교과 과목 시수를 시간 단위로 맡음)
           · 교양 · 진로(창체) · 미배정(교양·진로 중 아직 교과를 안 정한 몫)
    담당별 1학기·2학기 시수 합은 aggregate()의 실제 운영 시수와 같다. 계산 제외 과목·반수 0 과목은 넣지 않는다."""
    out = defaultdict(list)
    for r in project.rows:
        if not r["include"]:
            continue
        c = row_calc(project, r)
        if c["h_actual"] <= 1e-9:
            continue
        unit, parts = alloc_of(project, r["id"])
        taken = {b: h for b, h in alloc_taken(project, r, c)["actual"].items() if h > 1e-9}
        lib = is_liberal_row(r)
        lib_kind = "진로(창체)" if r.get("career") else "교양"
        cr = float(r["credits"] or 0)
        base = {"grade": r["grade"], "sem": r["sem"], "name": r["name"], "block": r.get("block", ""), "credits": cr, "rid": r["id"]}
        left = c["h_actual"] - sum(taken.values())
        if left > 1e-9:
            bk = project.bucket(r["dept"])
            if lib:
                kind = "미배정"
            else:
                kind = "공통" if bk and bk["kind"] == "common" else "교과"
            if unit == "반" and taken:
                sec = max(0.0, c["actual"] - sum(parts.values()))
            else:
                sec = c["actual"] if not taken else None
            note = ""
            if taken and not lib:
                note = "나눠 맡김: " + ", ".join(f"{b} {fmt(round(h, 1))}시간" for b, h in taken.items())
            out[r["dept"]].append({**base, "sections": sec, "hours": left, "kind": kind, "note": note})
        for b, h in taken.items():
            if lib:
                kind, note = lib_kind, ""
            else:
                kind, note = "나눠 받음", f"원래 {r['dept']} 과목"
            sec = parts.get(b) if unit == "반" else None
            if unit == "반" and sec and cr and abs(sec * cr - h) > 1e-6:
                note = (note + "; " if note else "") + "반수가 실제보다 많아 비율로 줄임"
            out[b].append({**base, "sections": sec, "hours": h, "kind": kind, "note": note})
    for b in out:
        out[b].sort(key=lambda x: (DETAIL_ORDER.get(x["kind"], 9), x["grade"], x["sem"], x["name"]))
    return out


def dept_detail(project):
    """교과마다 요약 줄과 과목 목록. [{dept, names, teachers, lines:[{label, kind, cells:{(g,s):(과목 수, 시수)}, s1, s2}], items}]
    요약 줄: 세부 교과(사회·과학)마다 '교과 과목', 교과 공통 줄은 '공통 과목', 그리고 교양·진로(창체)·나눠 받음은 따로, 마지막은 계"""
    items = detail_items(project)
    out = []
    for gkey, dept, names in project.dept_groups():
        kinds = {n: project.bucket(n)["kind"] for n in names}
        its = [dict(x, bucket=n) for n in names for x in items.get(n, [])]
        tn = sum(float(project.teachers.get(n, 0) or 0) for n in names if kinds[n] in ("normal", "special"))
        if not its and not tn:
            continue
        multi = len(names) > 1
        groups = []          # (라벨, 종류, 항목들)
        for n in names:
            own = [x for x in its if x["bucket"] == n and x["kind"] in ("교과", "공통", "미배정")]
            if own or (kinds[n] == "normal" and multi):
                lab = (n if multi else dept) + (" — 공통 과목" if kinds[n] == "common" else (" — 담당 미정" if kinds[n] == "pending" else " — 교과 과목"))
                groups.append((lab, "공통" if kinds[n] == "common" else "교과", own))
        for k, lab in (("나눠 받음", "다른 교과 과목 나눠 받음"), ("교양", "교양 배정"), ("진로(창체)", "진로(창체) 배정")):
            sub = [x for x in its if x["kind"] == k]
            if sub:
                groups.append((lab, k, sub))
        lines = []
        for lab, k, sub in groups + [("계", "계", its)]:
            # 과목 수 = 서로 다른 원본 과목 행 수(한 과목을 여러 담당이 나눠 맡아도 1과목). 시수는 몫을 모두 더함
            cells = {gs: (len({x["rid"] for x in sub if (x["grade"], x["sem"]) == gs}),
                          sum(x["hours"] for x in sub if (x["grade"], x["sem"]) == gs)) for gs in GS}
            lines.append({"label": lab, "kind": k, "cells": cells,
                          "s1": sum(v[1] for gs, v in cells.items() if gs[1] == 1), "s2": sum(v[1] for gs, v in cells.items() if gs[1] == 2)})
        its.sort(key=lambda x: (DETAIL_ORDER.get(x["kind"], 9), names.index(x["bucket"]), x["grade"], x["sem"], x["name"]))
        out.append({"key": gkey, "dept": dept, "names": names, "teachers": tn, "special": all(v == "special" for v in kinds.values()),
                    "lines": lines, "items": its})
    return out


def move_compare(project):
    """학년·학기별 선택과목(이동수업) 반수: 분반기준 vs 실제"""
    out = []
    for g in (1, 2, 3):
        for s in (1, 2):
            rs = [r for r in project.rows if r["grade"] == g and r["sem"] == s and r["mode"] == "선택인원" and r["include"]]
            if not rs:
                continue
            cs = [row_calc(project, r) for r in rs]
            out.append({"grade": g, "sem": s, "count": len(rs), "students": sum(r.get("students") or 0 for r in rs),
                        "calc": sum(c["calc"] for c in cs), "actual": sum(c["actual"] for c in cs),
                        "h_calc": sum(c["h_calc"] for c in cs), "h_actual": sum(c["h_actual"] for c in cs),
                        "calc_n": sum(c["calc_n"] for c in cs), "actual_n": sum(c["actual_n"] for c in cs)})
    return out


def _sections_at(rows, d):
    """분반 기준 인원이 d일 때 이 과목들의 분반기준 반수 합(row_calc와 같은 규칙: 인원이 없으면 입력한 분반 수 그대로)"""
    tot = 0
    for r in rows:
        n = r.get("students")
        if n is None:
            tot += int(r.get("actual") or 0)
        elif n > 0:
            tot += math.ceil(n / d - 1e-12)
    return tot


def _even_divisor(rows, base):
    """분반기준 반수 합이 base(선택과목 수 × 학급 수)와 같아지는 분반 기준 인원.
    반환: (같아지는 인원 범위 (작은 값, 큰 값) 또는 None, 반수가 base 이하가 되는 가장 작은 인원 또는 None)"""
    if base is None:
        return None, None
    tots = {d: _sections_at(rows, d) for d in range(DIVISOR_MIN, DIVISOR_MAX + 1)}
    eq = [d for d, t in tots.items() if abs(t - base) < 1e-9]
    le = next((d for d, t in tots.items() if t <= base + 1e-9), None)
    return ((eq[0], eq[-1]) if eq else None), le


def elective_base(project):
    """학년·학기·선택군별 이동수업 반수 비교 — 지금 반수 vs '1인 선택과목 수 × 학급 수'(이동수업으로 반을 늘리지 않을 때의 반 수).
    1인 선택과목 수 = 선택군 이수 학점(편제표) ÷ 그 선택군 과목 학점(가장 흔한 값).
    같아지는 인원 = 분반기준 반수 합이 '과목 수 × 학급 수'와 같아지는 분반 기준 인원(1~60명).
    반환: [{grade, sem, classes, divisor, k, base, calc, actual, students, eq, le, blocks:[같은 항목 + block, credits, subj_credit, odd]}, …]
    선택군 밖 선택과목(증배운영 등)은 비교에서 빼고 others에 적는다. 계산 제외 과목(경남온 등)은 반 수에 넣지 않는다."""
    out = []
    for g in (1, 2, 3):
        for s in (1, 2):
            sel = [r for r in project.rows if r["grade"] == g and r["sem"] == s and r["mode"] == "선택인원" and not r.get("career")]
            if not sel:
                continue
            cls = project.cls_now(g)
            bcred = defaultdict(float)
            for b in project.blocks:
                if b["grade"] == g and b["sem"] == s:
                    bcred[b["block"]] += float(b["credits"] or 0)
            blocks, others = [], []
            for name, cred in bcred.items():
                rs = [r for r in sel if r["block"] == name]
                if not rs or cred <= 0:
                    continue
                sc = Counter(float(r["credits"] or 0) for r in rs if float(r["credits"] or 0) > 0).most_common(1)
                subj = sc[0][0] if sc else 0
                k = cred / subj if subj else None
                inc = [r for r in rs if r["include"]]
                cs = [row_calc(project, r) for r in inc]
                base = k * cls if k is not None else None
                eq, le = _even_divisor(inc, base)
                blocks.append({"block": name, "credits": cred, "subj_credit": subj, "k": k, "base": base,
                               "odd": k is not None and abs(k - round(k)) > 1e-9,
                               "calc": sum(c["calc"] for c in cs), "actual": sum(c["actual"] for c in cs),
                               "students": sum(r.get("students") or 0 for r in inc), "rows": inc, "eq": eq, "le": le})
            others = [r for r in sel if r["block"] not in bcred and r["include"]]
            allr = [r for b in blocks for r in b["rows"]]
            ks = [b["k"] for b in blocks]
            k = sum(ks) if blocks and all(x is not None for x in ks) else None
            base = k * cls if k is not None else None
            eq, le = _even_divisor(allr, base)
            cs = [row_calc(project, r) for r in allr]
            out.append({"grade": g, "sem": s, "classes": cls, "divisor": project.divisor(g, s), "k": k, "base": base,
                        "calc": sum(c["calc"] for c in cs), "actual": sum(c["actual"] for c in cs),
                        "students": sum(r.get("students") or 0 for r in allr), "eq": eq, "le": le,
                        "blocks": blocks, "others": others})
    return out


def eq_text(eq, le):
    """같아지는 분반 기준 인원 글자: '31~33명', '30명', 같아지지 않으면 '없음(31명부터 이하)'"""
    if eq:
        return f"{eq[0]}명" if eq[0] == eq[1] else f"{eq[0]}~{eq[1]}명"
    if le is None:
        return "없음(60명이어도 많음)"
    return f"없음({le}명부터 기준 이하)" if le > DIVISOR_MIN else "없음(1명이어도 기준 이하)"


def baseline_compare(project):
    """전체 시수 vs 학급 수 × 학급당 학점(편제표에서 계산). 학년·학기별과 합계."""
    out = []
    per = {(x["grade"], x["sem"]): x["total"] for x in class_credit_check(project)}
    for g in (1, 2, 3):
        for s in (1, 2):
            rs = [row_calc(project, r) for r in project.rows if r["grade"] == g and r["sem"] == s]
            hc = per[(g, s)]
            out.append({"grade": g, "sem": s, "classes": project.cls_now(g), "classes_n": project.cls_next(g), "per_class": hc,
                        "base": project.cls_now(g) * hc, "base_n": project.cls_next(g) * hc,
                        **{k: sum(c["h_" + k] for c in rs) for k in BASES}})
    tot = {}
    for s in (1, 2):
        xs = [x for x in out if x["sem"] == s]
        tot[s] = {k: sum(x[k] for x in xs) for k in ["base", "base_n"] + BASES}
    return out, tot


STD_PER_CLASS = 30          # 학급당 비교 시수(기본 교과 29 + 진로 1) — 학교 기준에서 바꿈. apply_criteria()가 작업마다 맞춤


def school_compare(project):
    """학교 전체 시수 비교(학기별 + 두 학기 평균).
    total = 편제표로 계산한 전체 시수(실제 운영), teacher = 교사들이 맡은 시수 합(겸임·강사 포함)(교과·교과 공통·진로전담·수석),
    pending = 아직 교과를 정하지 않은 교양·진로, base30 = 3개 학년 학급 수 × 30, avg = 교사 1명당 평균(진로전담·수석 제외)"""
    agg = aggregate(project)
    _l, tot, _s = summary(project)
    out = {}
    for i, key in ((0, 1), (1, 2)):
        total = sum(v["actual"][i] for v in agg.values())
        pend = sum(agg[b["name"]]["actual"][i] for b in project.buckets if b["kind"] == "pending" and b["name"] in agg)
        out[key] = {"total": total, "teacher": total - pend, "pending": pend, "base30": project.cls_total() * criteria(project)["per_class"],
                    "avg": tot["per"]["actual"][i] if tot["per"] else None, "teachers": tot["teachers"]}
    out["avg"] = {k: (out[1][k] + out[2][k]) / 2 if out[1][k] is not None and out[2][k] is not None else None
                  for k in ("total", "teacher", "pending", "base30", "avg")}
    out["avg"]["teachers"] = tot["teachers"]
    return out


def warnings(project):
    w = []
    agg = aggregate(project)
    pend = avg2(agg.get("분배 필요", {}).get("actual", [0, 0]))
    if pend > 1e-9:
        w.append(f"'분배 필요' 시수 {fmt(pend)}시간(학기 평균)이 남았습니다 — ④ 교양·진로 배정에서 교과에 나누세요.")
    for r in project.rows:
        unit, parts = alloc_of(project, r["id"])
        if parts and r["include"]:
            c = row_calc(project, r)
            tot = sum(parts.values())
            if unit == "반" and tot > c["actual"] + 1e-9:
                w.append(f"{r['grade']}-{r['sem']} {r['name']}: 분배한 반수 {fmt(tot)}가 실제 운영 반수 {fmt(c['actual'])}보다 많음(비율로 줄여 계산)")
            if unit == "시간" and tot > c["h_actual"] + 1e-9:
                w.append(f"{r['grade']}-{r['sem']} {r['name']}: 가져간 {fmt(tot)}시간이 과목 시수 {fmt(c['h_actual'])}보다 많음(비율로 줄여 계산)")
    missing = [r for r in project.rows if r["mode"] == "선택인원" and r["include"] and r.get("students") is None and r.get("actual") is None]
    if missing:
        w.append(f"선택 인원과 분반 수가 모두 빈 선택과목 {len(missing)}개(0반으로 계산) — ③ 이동수업에서 둘 중 하나를 넣으세요.")
    direct_miss = [r for r in project.rows if r["mode"] == "직접" and r["include"] and r.get("actual") is None]
    if direct_miss:
        w.append(f"반수 산출이 '직접'인데 반수가 빈 과목 {len(direct_miss)}개(0반으로 계산): "
                 + ", ".join(f"{r['grade']}-{r['sem']} {r['name']}" for r in direct_miss[:5]) + " — ③ 이동수업에서 분반 수를 넣으세요.")
    dup = [r for r in project.rows if not r.get("career") and r["include"]
           and ("창의" in (r.get("area") or "") or re.sub(r"\s+", "", r["name"]) in ("진로", "진로활동", "창체진로"))]
    if dup:
        w.append("편제표에 진로(창체)로 보이는 과목 행이 있습니다(" + ", ".join(f"{r['grade']}-{r['sem']} {r['name']}" for r in dup[:4])
                 + f") — 자동으로 넣은 '{CAREER_NAME}' {fmt(CAREER_CREDITS)}학점과 겹치면 한쪽을 ② 화면에서 '포함' 해제하세요.")
    for b in project.buckets:
        if b["kind"] in ("normal", "special") and float(project.teachers.get(b["name"], 0) or 0) > 0:
            ts = project.sem_teachers(b["name"])
            h = agg.get(b["name"], {}).get("actual", [0, 0])
            for i in (0, 1):
                if h[i] > 1e-9 and ts[i] <= 1e-9:
                    w.append(f"'{b['name']}' {i + 1}학기 시수 {fmt(h[i])}시간이 있는데 그 학기 교사가 0명(학기 기간제만 있음) — "
                             f"평균은 연간 교사 수로 나눈 참고값입니다. 그 학기 수업 담당을 정하세요.")
    for sc in project.scenarios:
        if sc_has_delta(sc):
            sagg = aggregate(scenario_project(project, sc))
            sts = scenario_teachers_sem(project, sc)
            zero = []
            for n_, v_ in sts.items():
                for i_ in (0, 1):
                    if v_[i_] <= 1e-9 and sagg.get(n_, {}).get("actual", [0, 0])[i_] > 1e-9:
                        zero.append(f"{n_} {i_ + 1}학기")
            if zero:
                w.append(f"⑥ 정원 조정 후 교사가 0명인데 수업 시수가 남은 교과(학기): {', '.join(zero)} — 그 학기 수업을 맡을 사람을 정하세요.")
        neg = sc_negative(project, sc)
        if neg:
            w.append(f"⑥ '{sc['name']}': 증감 때문에 교사 수가 0보다 작아지는 교과({', '.join(neg)}) — 0명으로 계산합니다. 증감을 고치세요.")
    frac = [b["name"] for b in project.buckets if b["kind"] in ("normal", "special")
            and (abs(project.temp(b["name"]) - round(project.temp(b["name"]))) > 1e-9
                 or abs(project.regular(b["name"]) - round(project.regular(b["name"]))) > 1e-9)]
    if frac:
        w.append("정교사·기간제 수가 0.5처럼 정수가 아닌 교과: " + ", ".join(frac)
                 + " — 한 학기만 근무하는 기간제는 ① 학교 정보의 '1학기 기간제'·'2학기 기간제' 칸에 1명으로 넣으세요.")
    for b in project.buckets:
        if b["kind"] in ("normal", "special"):
            h = avg2(agg.get(b["name"], {}).get("actual", [0, 0]))
            tn = float(project.teachers.get(b["name"], 0) or 0)
            if h > 1e-9 and not tn:
                w.append(f"'{b['name']}' 시수 {fmt(h)}(학기 평균)가 있는데 교사 수가 0입니다.")
    return w


# ------------------------------------------------------------
# 이동수업(선택과목) 입력 양식 — 엑셀로 내려받아 채운 뒤 다시 읽기
# ------------------------------------------------------------
def export_input_template(project, path):
    from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "안내"
    lines = ["선택과목(이동수업) 입력 양식 — 학년·학기별 시트",
             "옅은 파랑 칸만 채우세요: '선택 인원'(학생 수), '분반 수'(이동수업으로 실제 개설할 반 수, 비우면 분반기준 반수와 같음).",
             "선택 인원을 모르면(사전 시뮬레이션 등) 비워 두고 '분반 수'만 넣어도 됩니다 — 그 과목은 분반 수로 계산합니다.",
             "'분반기준 반수'는 선택 인원 ÷ 분반 기준 인원(올림)으로 자동 계산됩니다. 분반 기준 인원은 각 시트 맨 위에 있습니다.",
             "A열 ID는 프로그램과 연결하는 번호이니 지우거나 바꾸지 마세요. 행 순서는 바꿔도 됩니다.",
             "다 채운 뒤 프로그램 ③ 이동수업 화면의 [엑셀 양식 읽기]로 불러옵니다."]
    for i, t in enumerate(lines, 1):
        ws.cell(i, 1, t).font = Font(name="맑은 고딕", size=12 if i == 1 else 10, bold=False)
    ws.column_dimensions["A"].width = 110
    colors = ["F7F8FA"] * 6
    thin = Side(style="thin", color="343A40")
    bd = Border(left=thin, right=thin, top=thin, bottom=thin)
    n = 0
    for g in (1, 2, 3):
        for s in (1, 2):
            rs = [r for r in project.rows if r["grade"] == g and r["sem"] == s and r["mode"] == "선택인원"]
            if not rs:
                continue
            sh = wb.create_sheet(f"{g}학년 {s}학기")
            n += 1
            sh["A1"] = f"{g}학년 {s}학기 선택과목"
            sh["A1"].font = Font(name="맑은 고딕", size=13, bold=False)
            sh["D1"] = "분반 기준 인원"
            sh["E1"] = project.divisor(g, s)
            sh["E1"].fill = PatternFill("solid", fgColor="E7F0FF")
            sh["E1"].font = Font(name="맑은 고딕", color="343A40", bold=False)
            sh["F1"] = f"학급 수 {project.cls_now(g)}"
            heads = ["ID", "선택군", "과목", "담당", "학점", "선택 인원", "분반 수(실제 운영)\n인원 없이 이것만 넣어도 됨", "분반기준 반수", "실제 반수", "비고"]
            for j, h in enumerate(heads, 1):
                c = sh.cell(3, j, h)
                c.font = Font(name="맑은 고딕", bold=False)
                c.fill = PatternFill("solid", fgColor=colors[(n - 1) % len(colors)])
                c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                c.border = bd
            sh.row_dimensions[3].height = 34
            for i, r in enumerate(rs):
                q = 4 + i
                vals = [r["id"], r["block"], r["name"], r["dept"], r["credits"], r.get("students"), r.get("actual"), None, None,
                        "" if r["include"] else "계산 제외 과목"]
                for j, v in enumerate(vals, 1):
                    c = sh.cell(q, j, v)
                    if isinstance(v, str) and v.startswith("="):
                        c.data_type = "s"          # 과목명 등 글자가 수식으로 바뀌지 않게
                    c.font = Font(name="맑은 고딕", color="343A40" if j in (6, 7) else ("999999" if not r["include"] else "000000"))
                    c.border = bd
                    if j in (6, 7):
                        c.fill = PatternFill("solid", fgColor="E7F0FF")
                    c.alignment = Alignment(horizontal="left" if j in (2, 3, 4, 10) else "center")
                sh.cell(q, 8, f'=IF(F{q}="",IF(G{q}="","",G{q}),IF($E$1=0,0,ROUNDUP(F{q}/$E$1,0)))').border = bd
                sh.cell(q, 9, f'=IF(G{q}<>"",G{q},H{q})').border = bd
                for j in (8, 9):
                    sh.cell(q, j).alignment = Alignment(horizontal="center")
            last = 3 + len(rs)
            q = last + 1
            sh.cell(q, 3, "합계").font = Font(name="맑은 고딕", bold=False)
            for j in (6, 8, 9):
                L = openpyxl.utils.get_column_letter(j)
                sh.cell(q, j, f"=SUM({L}4:{L}{last})").font = Font(name="맑은 고딕", bold=False)
            dv = DataValidation(type="whole", operator="between", formula1="0", formula2="2000", allow_blank=True,
                                error="0 이상의 정수를 넣으세요.", showErrorMessage=True)
            sh.add_data_validation(dv)
            dv.add(f"F4:G{last}")
            for j, w_ in enumerate([6, 12, 24, 14, 6, 10, 16, 10, 9, 16], 1):
                sh.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w_
            sh.freeze_panes = "F4"
    wb.save(path)
    return path


def read_input_template(project, path):
    """양식을 읽어 선택 인원·실제 반수를 넣는다. (넣은 행 수, 경고 목록)"""
    wb = openpyxl.load_workbook(path, data_only=True)
    done, warn = 0, []
    by_name = defaultdict(list)
    for r_ in project.rows:
        if not r_.get("career"):
            by_name[(r_["grade"], r_["sem"], subject_key(r_["name"]))].append(r_)
    written = set()
    for ws in wb.worksheets:
        m = re.match(r"\s*(\d)\s*학년\s*(\d)\s*학기", ws.title)
        if not m:
            continue
        g, s = int(m.group(1)), int(m.group(2))
        head_row = None
        for r in range(1, 8):
            vals = [re.sub(r"\s+", "", text(ws.cell(r, c).value)) for c in range(1, 12)]
            if "과목" in vals and "ID" in vals:
                head_row = r
                cols = {v: i + 1 for i, v in enumerate(vals) if v}
                break
        if head_row is None:
            warn.append(f"'{ws.title}': 머리글(ID·과목)을 찾지 못함")
            continue
        c_id, c_nm = cols.get("ID"), cols.get("과목")
        has_div = re.sub(r"\s+", "", text(ws["D1"].value)) == "분반기준인원"
        dv_ = valid_divisor(ws["E1"].value) if has_div else None
        if dv_ is not None:
            project.set_divisor(g, s, dv_)          # 양식 맨 위 분반 기준 인원도 읽음
        elif has_div and text(ws["E1"].value):
            warn.append(f"{g}학년 {s}학기: 분반 기준 인원 '{text(ws['E1'].value)}'은(는) {DIVISOR_MIN}~{DIVISOR_MAX} 정수가 아님 — 원래 값 {fmt(project.divisor(g, s))} 유지")
        c_n = next((c for k, c in cols.items() if k.startswith("선택인원")), None)
        c_a = next((c for k, c in cols.items() if k.startswith("실제운영반수") or k.startswith("분반수")), None)
        for r in range(head_row + 1, ws.max_row + 1):
            nm = one_line(ws.cell(r, c_nm).value)
            rid = as_int(ws.cell(r, c_id).value)
            if not nm or nm == "합계":
                continue
            row = project.row_by_id(rid) if rid else None
            blk = one_line(ws.cell(r, cols["선택군"]).value) if cols.get("선택군") else ""
            # ID는 편제표를 다시 읽으면 다른 과목에 다시 쓰일 수 있다 → 학년·학기·과목명에 더해 선택군도 같아야 ID를 믿는다
            if row is None or row["grade"] != g or row["sem"] != s or subject_key(row["name"]) != subject_key(nm) \
                    or (blk and one_line(row["block"]) != blk):
                cands = by_name.get((g, s, subject_key(nm)), [])
                if len(cands) > 1:
                    same = [x for x in cands if blk and one_line(x["block"]) == blk]
                    if len(same) != 1:
                        warn.append(f"'{ws.title}' {r}행 '{nm}': 같은 이름 과목이 {len(cands)}개인데 ID가 없거나 맞지 않아 어느 과목인지 알 수 없음 — 건너뜀(A열 ID를 되살리세요)")
                        continue
                    cands = same
                row = cands[0] if cands else None
            if row is None:
                warn.append(f"{g}학년 {s}학기 '{nm}': 편제표에 없는 과목 — 건너뜀")
                continue
            if row["id"] in written:
                warn.append(f"'{ws.title}' {r}행 '{nm}': 같은 과목이 양식에 두 번 있음 — 앞 행 값만 넣고 이 행은 건너뜀")
                continue
            # 한 행을 모두 검사한 뒤 반영(빈칸 = 비움, 0 이상 정수만, 잘못된 값이면 그 행은 원래 값 유지)
            ok_n, v_n = count_cell(ws.cell(r, c_n).value) if c_n else (True, row.get("students"))
            ok_a, v_a = count_cell(ws.cell(r, c_a).value) if c_a else (True, row.get("actual"))
            if not (ok_n and ok_a):
                bad_v = ws.cell(r, c_n).value if not ok_n else ws.cell(r, c_a).value
                warn.append(f"'{ws.title}' {r}행 '{nm}': '{bad_v}'은(는) 0 이상 정수가 아님 — 이 행은 원래 값 유지")
                continue
            row["students"] = v_n
            if c_a:
                row["actual"] = v_a
            written.add(row["id"])
            done += 1
    wb.close()
    return done, warn


NEW_YEAR_ITEMS = [
    ("staff", "담당 정의·교사 수(정교사·기간제)", True),
    ("criteria", "학교 기준(판정 범위·학급당 비교 시수·진로 학점)", True),
    ("divisor", "분반 기준 인원", True),
    ("classes", "학급 수(새 학년도 학급 수로 꼭 확인)", True),
    ("excl", "자동 배정에서 뺀 교과·두 학기 무게", True),
]


def new_year_project(old, year, keep):
    """새 학년도 작업: 학교 프로필만 가져오고 학생 집단에 따라 달라지는 값은 비운다.
    가져오지 않음 — 편제표 과목, 선택 인원·분반 수, 교양·진로 배정, 정원 조정 증감, 형광펜, 편제표 위치.
    keep: NEW_YEAR_ITEMS 키 집합. 전년도 작업 파일은 건드리지 않는다(새 작업은 아직 저장 전)."""
    p = Project()
    p.settings["school_name"] = old.settings.get("school_name", "")
    p.settings["year"] = int(year)
    p.buckets = copy.deepcopy(old.buckets)          # 담당 이름·묶음·구분은 학교 프로필 → 늘 가져옴
    if "staff" in keep:
        p.teachers, p.temps, p.temps_s = copy.deepcopy(old.teachers), copy.deepcopy(old.temps), copy.deepcopy(old.temps_s)
    else:
        p.teachers = {b["name"]: 0 for b in p.buckets}
    if "criteria" in keep:
        p.settings["criteria"] = copy.deepcopy(old.settings.get("criteria", DEFAULT_SETTINGS["criteria"]))
    if "divisor" in keep:
        p.settings["divisor"] = copy.deepcopy(old.settings.get("divisor", DEFAULT_SETTINGS["divisor"]))
    if "classes" in keep:
        p.settings["classes_now"] = copy.deepcopy(old.settings.get("classes_now", DEFAULT_SETTINGS["classes_now"]))
    if "excl" in keep:
        p.auto_excl = list(getattr(old, "auto_excl", []))
        p.sem_w = float(getattr(old, "sem_w", SEM_W))
    p.import_log = [f"{old.settings.get('year')}학년도 작업에서 새 {year}학년도 작업을 만들었습니다(가져온 항목: "
                    + ", ".join(lab for k, lab, _d in NEW_YEAR_ITEMS if k in keep) + "). 편제표를 새로 읽으세요."]
    return p


def merge_inputs(old, new):
    """편제표를 다시 불러올 때 이전 입력값을 옮긴다(학년·학기·과목명이 같은 행). 옮긴 행 수를 돌려준다."""
    for k in SETTING_KEYS:
        if k in old.settings:
            new.settings[k] = copy.deepcopy(old.settings[k])
    merged = copy.deepcopy(old.buckets)
    for b in new.buckets:
        if not any(x["name"] == b["name"] for x in merged):
            merged.insert(len(merged) if b["kind"] == "special" else
                          next((i for i, x in enumerate(merged) if x["kind"] in ("pending", "special")), len(merged)), dict(b))
    new.buckets = merged
    new.teachers = dict(old.teachers)
    new.temps = dict(getattr(old, "temps", {}))
    new.temps_s = copy.deepcopy(getattr(old, "temps_s", {}))
    new.scenarios = copy.deepcopy(old.scenarios)
    sync_career_rows(new)
    # 짝 맞추기: ① 학년·학기·편성 구분·과목명이 그대로 같은 행 ② (남은 것 중) 학년·학기·과목명이 같은 행이 옛·새 양쪽에 하나뿐일 때.
    # 옛 행 하나를 새 행 여러 개에 쓰지 않는다(같은 과목이 두 선택군에 있을 때 입력이 뒤섞이지 않게).
    used, pairs = set(), []
    exact = defaultdict(list)
    for o in old.rows:
        exact[(o["grade"], o["sem"], o.get("block", ""), one_line(o["name"]))].append(o)
    rest = []
    for r in new.rows:
        c = [o for o in exact.get((r["grade"], r["sem"], r.get("block", ""), one_line(r["name"])), []) if o["id"] not in used]
        if c:
            used.add(c[0]["id"])
            pairs.append((r, c[0]))
        else:
            rest.append(r)
    loose_old, loose_new = defaultdict(list), defaultdict(list)
    for o in old.rows:
        if o["id"] not in used:
            loose_old[(o["grade"], o["sem"], subject_key(o["name"]))].append(o)
    for r in rest:
        loose_new[(r["grade"], r["sem"], subject_key(r["name"]))].append(r)
    for k, rs in loose_new.items():
        if len(rs) == 1 and len(loose_old.get(k, [])) == 1:
            pairs.append((rs[0], loose_old[k][0]))
    moved = {o["id"] for _r, o in pairs}
    # ②에서 직접 추가한 행(편제표에서 온 행이 아님)은 새 편제표에 없더라도 그대로 옮김
    nid = max([r["id"] for r in new.rows] + [0])
    new._merge_manual = []
    for o in old.rows:
        if o["id"] in moved or o.get("career") or o.get("src_row") is not None:
            continue
        nid += 1
        r = copy.deepcopy(o)
        r["id"] = nid
        new.rows.append(r)
        pairs.append((r, o))
        moved.add(o["id"])
        new.ensure_bucket(r["dept"])
        new._merge_manual.append(f"{o['grade']}-{o['sem']} {o['name']}")
    # 옮기지 못한 것: 입력값·배정이 있던 편제표 과목
    new._merge_lost = [f"{o['grade']}-{o['sem']} {o['name']}({o.get('block', '')})" for o in old.rows
                       if o["id"] not in moved and not o.get("career")
                       and (o.get("students") is not None or o.get("actual") is not None or alloc_of(old, o["id"])[1])]
    idmap, kept = {}, 0
    for r, o in pairs:
        kept += 1
        idmap[str(o["id"])] = str(r["id"])
        for k in ("students", "actual", "students_next", "actual_next", "include", "dept"):
            r[k] = o.get(k)
        if o.get("mode") == "직접":
            r["mode"] = "직접"
    new.alloc = {k: v for k, v in new.alloc.items()}
    for oid, a in old.alloc.items():
        if oid in idmap:
            new.alloc[idmap[oid]] = copy.deepcopy(a) if "parts" in a else {"unit": "반", "parts": dict(a)}
    for sc in new.scenarios:              # 안마다 저장한 배정도 새 행 번호로 옮김
        if sc.get("alloc") is not None:
            sc["alloc"] = {idmap[oid]: copy.deepcopy(a) for oid, a in sc["alloc"].items() if oid in idmap}
    new.active = getattr(old, "active", -1)
    new.marks = copy.deepcopy(getattr(old, "marks", {}))
    new.auto_excl = list(getattr(old, "auto_excl", []))
    new.sem_w = float(getattr(old, "sem_w", SEM_W))
    # 담당을 옛 값으로 되돌린 행은 '분배 필요' 미리 올림을 다시 맞춘다
    for k in list(new.alloc):
        r = new.row_by_id(int(k))
        if r is not None and not alloc_of(new, r["id"])[1] and r["dept"] != "분배 필요":
            new.alloc.pop(k)
    return kept


##############################################################################
# ============================================================
# 2. 엑셀 보고서 — 읽기 쉬운 통계 위주(교사 수·증감만 바꾸면 다시 계산)
# ============================================================
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL

LOW, HIGH = 14, 19          # 1인 주당 시수 보는 범위(기본값) — 학교 기준에서 바꿈. apply_criteria()가 작업마다 맞춤


def career_text(project):
    """진로(창체) 자동 행 설정을 한 줄로(안내 문구용)"""
    c = criteria(project)
    if not c.get("career_use", True):
        return "쓰지 않음"
    vals = [float((c.get("career") or {}).get(f"{g}-{s_}", CAREER_CREDITS) or 0) for g in (1, 2, 3) for s_ in (1, 2)]
    if len(set(vals)) == 1:
        return f"학기마다 {fmt(vals[0])}학점" if vals[0] > 0 else "모든 학기 0학점(행 없음)"
    return "학년·학기별 " + " / ".join(f"{g}-{s_} {fmt(v)}" for (g, s_), v in zip(GS, vals))


def criteria(project):
    c = dict(DEFAULT_SETTINGS["criteria"])
    c.update(project.settings.get("criteria") or {})
    return c


def apply_criteria(project):
    """작업 파일의 학교 기준(판정 범위·학급당 비교 시수)을 계산·화면·엑셀이 함께 쓰도록 맞춘다"""
    global LOW, HIGH, STD_PER_CLASS
    c = criteria(project)
    LOW, HIGH, STD_PER_CLASS = int(c["low"]), int(c["high"]), int(c["per_class"])
    if "HELP" in globals():
        HELP.update(build_help())
    globals()["BAND_TIP"] = band_tip()
FONT = "맑은 고딕"
# 색: 한 가지 색 4단계 X_P0(밝음)→X_P3(진함). 맞닿는 면은 한 단계 차이까지, 그 이상은 사이에 한 단계 칸을 둠.
X_INK = "343A40"                       # 기본 글자 — 선은 X_K4
X_TITLE = "4C6EF5"                     # 제목·강조 글자
X_K1, X_K2, X_K3, X_K4 = "F4F6F8", "4C6EF5", "C75B5B", "343A40"   # 그래프·글씨·선 음영(분홍 심 바깥으로)
GRAY = "6C757D"                        # 보조 글자
X_P0, X_P1, X_P2, X_P3 = "F7F8FA", "E7F0FF", "F1F3F5", "AFC4E8"
X_BG, X_MINT, X_PINK, X_PURPLE = X_P0, X_P1, X_P2, X_P3      # (앞 판 이름 호환)
X_BLUE = X_P3
HEAD_BG = X_P1                  # 머리글·합계 줄
SUB_BG = X_P0                   # 소계 줄
G_LIGHT = X_P0                  # 보조(해당 없음·평균 제외)
IN_BG = X_P1                    # 바꿀 수 있는 칸
HOT = X_K3                      # 19시간 넘음(밑줄 + 진한 오류 강조색 글자)
F_BASE = Font(name=FONT, size=11, color=X_INK)
F_BOLD = Font(name=FONT, size=11, bold=False, color=X_INK)
F_HEAD = Font(name=FONT, size=10, bold=False, color=X_TITLE)
F_TITLE = Font(name=FONT, size=16, bold=False, color=X_TITLE)
F_SUB = Font(name=FONT, size=10, color=GRAY)
F_INPUT = Font(name=FONT, size=11, bold=False, color=X_INK)
F_RED = Font(name=FONT, size=11, bold=False, color=HOT, underline="single")
F_BIG = Font(name=FONT, size=16, bold=False, color=X_TITLE)
F_LINKF = Font(name=FONT, size=11, color=GRAY)
F_QUOTE = Font(name=FONT, size=11, bold=False, italic=False, color=X_INK)
F_FEAT = F_QUOTE
DEPT_L = [X_P2, X_P1] * 4      # 교과 이름 칸: 두 단계 번갈아
DEPT_N = [X_P1, None] * 4    # 그 옆 칸(X_P2 옆은 P1로 완충)
RAIN_L = ["FFFFFF"] * 8
RAIN_D = [HEAD_BG] * 8
SHEET_TAB = [X_P3, X_P2, X_P1] * 3
FILL_INPUT = PatternFill("solid", fgColor=IN_BG)
FILL_TOTAL = PatternFill("solid", fgColor=HEAD_BG)
FILL_SUB = PatternFill("solid", fgColor=SUB_BG)
FILL_GRAY = PatternFill("solid", fgColor=G_LIGHT)
FILL_SPECIAL = PatternFill("solid", fgColor=G_LIGHT)
FILL_LIB = PatternFill("solid", fgColor=X_BG)
FILL_CAREER = PatternFill("solid", fgColor=X_P1)
THIN = Side(style="thin", color=X_K4)
NOLINE = Side(style=None)
BORDER = Border(left=NOLINE, right=NOLINE, top=NOLINE, bottom=THIN)
HEAD_BORDER = Border(top=Side(style="thin", color=X_K4), bottom=Side(style="thin", color=X_K4))
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
NOWRAP = Alignment(horizontal="left", vertical="center", wrap_text=False)
NUM1 = '0.0;-0.0;"-"'
NUM0 = '0;-0;"-"'
DELTA = '+0.0;-0.0;"0"'


def _fill(c):
    return PatternFill("solid", fgColor=c)


def _c(ws, r, c, v=None, font=F_BASE, fill=None, fmt=None, align=CENTER, border=True, literal=False):
    """literal=True: 사용자가 넣은 글자(과목명 등)는 '='로 시작해도 수식이 아니라 글자로 기록"""
    cell = ws.cell(r, c)
    if v is not None:
        cell.value = v
        if literal and isinstance(v, str) and v.startswith("="):
            cell.data_type = "s"
    cell.font = font
    if fill:
        cell.fill = fill
    if fmt:
        cell.number_format = fmt
    cell.alignment = align
    if border:
        cell.border = BORDER
    return cell


def _inp(ws, r, c, v=None, fmt=None):
    return _c(ws, r, c, v, font=F_INPUT, fill=FILL_INPUT, fmt=fmt)


def _head(ws, r, headers, start=1, height=36):
    for i, h in enumerate(headers):
        if h is not None:
            _c(ws, r, start + i, h, font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
    ws.row_dimensions[r].height = height


def _text(ws, r, c, v, font=F_SUB):
    return _c(ws, r, c, v, font=font, align=NOWRAP, border=False)


def _title(ws, title, sub=""):
    ws["A1"] = title
    ws["A1"].font = F_TITLE
    ws.row_dimensions[1].height = 28
    if sub:
        ws["A2"] = sub
        ws["A2"].font = F_SUB
    ws.sheet_view.showGridLines = False


def _widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[CL(i)].width = w


def _sheet(wb, title, i, first=False):
    ws = wb.active if first else wb.create_sheet(title)
    ws.title = title
    if SHEET_TAB[i % len(SHEET_TAB)]:
        ws.sheet_properties.tabColor = SHEET_TAB[i % len(SHEET_TAB)]
    ws._rain_d = RAIN_D[i % len(RAIN_D)]
    ws._rain_l = RAIN_L[i % len(RAIN_L)]
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    return ws


def _band_rules(ws, rng, first):
    """평균 시수 칸: 칸 색칠·막대 없이, 19 넘으면 오류 강조색 밑줄 글자만"""
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER({first}),{first}>{HIGH})'], font=Font(bold=False, color=HOT, underline="single")))


REPORT_QUOTES = False      # True로 바꾸면 엑셀 보고서 각 시트 아래에 화면의 문구를 넣음(배포 기본값: 넣지 않음 — 관리자 보고용 문서)
X_QUOTES = [
    "나는 숫자와 절차를 확인했다. 상대의 불쾌감까지 내가 해결해야 할 의무는 없다.",
    "자신이 서운하다는 이유로 남에게 상처를 주는 사람의 말까지 내 마음에 담아둘 필요는 없다.",
    "이 일을 하며 나에게 보내준 수많은 동료들의 호의를 기억하자.",
    "다수의 선의를 잊고, 소수의 악의에 흔들리지 말자.",
]
X_FEATURED = ("숫자가 너무 나를 아프게 하면, 편제표를 수정하자.",
            "여러 과목이 공유하는 학점이 많을수록 숫자는 나를 덜 괴롭힌다.")


def fmt_num(x):
    """수식 안에 넣는 숫자"""
    return repr(round(float(x), 6))


def _quote(ws, r, text, featured=False):
    """문구 한 줄 — 모든 문구 같은 글꼴·크기·굵기·색, 왼쪽에 같은 선"""
    c = ws.cell(r, 1, text)
    c.font = F_QUOTE
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=False, indent=1)
    c.border = Border(left=Side(style="medium", color=X_K4))
    return c


def _featured(ws, r):
    _quote(ws, r, X_FEATURED[0], True)
    _quote(ws, r + 1, X_FEATURED[1], True)
    return r + 2


def _plain_title(ch, size=1200):
    """그래프 제목·축 제목을 굵지 않은 맑은 고딕으로"""
    _plain(ch.title, size)
    try:
        _plain(ch.y_axis.title, 1000)
    except Exception:
        pass


def _plain(title, size):
    """openpyxl 제목 객체의 글자를 굵지 않게 다시 씀"""
    try:
        from openpyxl.chart.text import RichText
        from openpyxl.drawing.text import CharacterProperties, Paragraph, ParagraphProperties, RegularTextRun, Font as DFont
        t = title.tx.rich.p[0].r[0].t
        cp = CharacterProperties(sz=size, b=False, latin=DFont(typeface=FONT), ea=DFont(typeface=FONT))
        title.tx.rich = RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=cp), r=[RegularTextRun(rPr=cp, t=t)])])
    except Exception:
        pass


def _soft_bars(ch):
    """그래프 막대: 그라데이션 없이 단색 — 1학기 분홍(X_P3), 2학기 살구(X_K2). 테두리 없음. 세로축 14~19시간(1시간 눈금)"""
    from openpyxl.chart.shapes import GraphicalProperties
    from openpyxl.drawing.line import LineProperties
    for s, c in zip(ch.series, (X_P3, X_K2)):
        s.graphicalProperties = GraphicalProperties(solidFill=c, ln=LineProperties(noFill=True))
    try:
        ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=X_P2, w=6350))
    except Exception:
        pass
    ch.y_axis.scaling.min = LOW
    ch.y_axis.scaling.max = HIGH
    ch.y_axis.majorUnit = 1
    ch.gapWidth = 60
    ch.overlap = -10


def _lib_avg_formula(sh, r):
    """요약의 '1인 교양·진로 배정(평균)': 학기마다 그 학기 교사 수(학기 기간제는 그 학기에 1명)로 나눈 뒤 두 학기 평균
    — 화면·교과별 시수의 평균 시수와 같은 규칙"""
    E, Q, R = f"'{sh}'!E{r}", f"'{sh}'!Q{r}", f"'{sh}'!R{r}"

    def den(q):
        ti = f"(N({E})-0.5*(N({Q})+N({R}))+N({q}))"
        return f"IF({ti}>0,{ti},{E})"
    return f"=IF(N({E})=0,\"\",(N('{sh}'!H{r})/{den(Q)}+N('{sh}'!I{r})/{den(R)})/2)"


def _judge(cells):
    mx = f"MAX({','.join(cells)})"
    mn = f"MIN({','.join(cells)})"
    return f'=IF(COUNT({",".join(cells)})=0,"",IF({mx}>{HIGH},"⚠ {HIGH}시간 넘음",IF({mn}<{LOW},"{LOW}시간 미만","적정")))'


SUBKEY = "\x00소계:"           # 보고서 소계 줄 내부 키 머리(사용자가 입력할 수 없는 글자로 시작)
RESERVED_SUFFIX = " 계"          # 담당 이름으로 쓰지 않음(화면의 '교과 계' 줄과 헷갈리지 않게)


def bucket_name_problem(project, name, kind=None):
    """새 담당 이름 검사: 문제가 있으면 이유 문자열, 없으면 ''"""
    n = name.strip()
    if not n:
        return "이름이 비었습니다."
    if project.bucket(n):
        return "같은 이름의 담당이 이미 있습니다."
    if n.endswith(RESERVED_SUFFIX) or n in ("전체", "합계", "계", "소계", "평균 제외", "분배 필요") or "\x00" in n:
        return f"'{n}'은(는) 표의 합계·소계 줄 이름과 겹칩니다. 다른 이름을 쓰세요(예: '{n.replace(' 계', '')} 융합')."
    if kind == "special" and any(lab == n for k, lab, _v in project.dept_groups() if k[0] == "dept"):
        return f"'{n}'은(는) 이미 교과 이름입니다. 평균 제외 담당은 다른 이름을 쓰세요(예: '{n} 수석')."
    return ""


def report_layout(project):
    """[(종류, 교과, 담당, 하위)] — subtotal/detail/common/pending/simple"""
    out = []
    agg = aggregate(project)
    for dept, names in project.depts():
        kinds = {n: project.bucket(n)["kind"] for n in names}
        if all(k == "special" for k in kinds.values()):
            continue
        if len(names) > 1:
            out.append(("subtotal", dept, SUBKEY + dept, names))      # 소계 줄의 내부 키(담당 이름과 겹치지 않음, 화면에는 '(교과 계)')
            for n in names:
                out.append(({"normal": "detail"}.get(kinds[n], kinds[n]), dept, n, []))
        else:
            n = names[0]
            k = kinds[n]
            empty = all(abs(x) < 1e-9 for kk in BASES for x in agg[n][kk])
            if empty and (k == "pending" or not float(project.teachers.get(n, 0) or 0)):
                continue          # 시수도 교사도 없는 줄(예: 담당 미정 0, 교사 0인 교과)은 빼서 표를 간단히
            out.append(("pending" if k == "pending" else ("common" if k == "common" else "simple"), dept, n, []))
    return out


KIND_TEXT = {"subtotal": "소계", "detail": "세부", "common": "교과 공통", "pending": "담당 미정", "simple": "교과"}


def export_excel(project, path):
    apply_criteria(project)       # 작업 파일의 학교 기준(판정 범위·학급당 비교 시수)
    project = copy.deepcopy(project)
    reassign_auto(project)        # 복사본에서 '자동' 교양·진로를 ⑥ 조정 후 인원 기준으로 맞춤(원본 작업은 바꾸지 않음 — 화면에서 이미 같게 맞춰 둠)
    wb = openpyxl.Workbook()
    year = int(project.settings.get("year") or 0)
    school = project.settings.get("school_name") or "우리 학교"
    agg, libh = aggregate_full(project)
    layout = report_layout(project)
    specials = [b["name"] for b in project.buckets if b["kind"] == "special"]
    dorder = [d for d, _ in project.depts()]
    lines, tot, sp_lines = summary(project)
    S1, S2, S3, S4, S5, S6, S7, S8 = "요약", "교과별 시수", "정원 조정", "과목별 시수", "교양·진로 배정", "점검", "도움말", "교과별 세부"
    ws1 = _sheet(wb, S1, 0, first=True)
    ws2 = _sheet(wb, S2, 1)
    ws3 = _sheet(wb, S3, 2)

    # ================= 교과별 시수(기준 학년도) =================
    # 열: A 교과 · B 담당 · C 정교사(입력) · D 정원외 기간제(입력) · E 교사 수(=C+D+0.5×(Q+R)) · Q·R 1학기만·2학기만 기간제(입력) · F~G 시수 · H~I 교양·진로 · J~L 평균 시수 · M 판정 · N~O 분반기준 · P 비고
    ws = ws2
    _title(ws, f"{year}학년도 교과별 주당 수업 시수 (실제 운영 기준)",
           f"교사 수 = 정교사 + 정원외 기간제 + 0.5 × 학기 기간제(맨 오른쪽 Q·R열). 옅은 파랑 칸을 바꾸면 교사 수와 평균 시수가 다시 계산됩니다. {HIGH}시간이 넘는 평균 시수는 오류 강조색 밑줄 글자입니다.")
    ws.merge_cells("C3:E3")
    ws.merge_cells("F3:G3")
    ws.merge_cells("H3:I3")
    ws.merge_cells("J3:L3")
    for c, t in ((3, "교사 수(명)"), (6, "교과 전체 시수"), (8, "그중 교양·진로 배정"), (10, "평균 시수")):
        _c(ws, 3, c, t, font=F_BOLD, fill=_fill(ws._rain_l))
    for c in (4, 5, 7, 9, 11, 12):
        _c(ws, 3, c, None, fill=_fill(ws._rain_l))
    _head(ws, 4, ["교과", "담당(세부)", "정교사", "정원외\n기간제", "교사 수\n(합계)", "1학기", "2학기", "1학기", "2학기", "1학기", "2학기", "평균", "판정",
                  "분반기준\n시수", "분반기준\n평균", "비고", "1학기\n기간제", "2학기\n기간제"], height=40)
    _c(ws, 3, 17, "학기 기간제(명)", font=F_BOLD, fill=_fill(ws._rain_l))
    _c(ws, 3, 18, None, fill=_fill(ws._rain_l))
    ws.merge_cells("Q3:R3")
    R0 = 5
    row2 = {}
    r = R0
    for kind, dept, name, ch in layout:
        row2[name] = r
        r += 1
    tot2 = r
    sp_head2 = r + 2
    r = sp_head2 + 1
    for n in specials:
        row2[n] = r
        r += 1
    all2 = r                                  # 전체(진로전담·수석교사 포함) 줄
    last2 = r
    sub_info = {}
    for kind, dept, name, ch in layout:
        if kind == "subtotal":
            commons = [row2[c] for c in ch if project.bucket(c)["kind"] == "common" and c in row2]
            normals = [row2[c] for c in ch if project.bucket(c)["kind"] == "normal"]
            for c in ch:
                sub_info[c] = (row2[name], commons, normals)
    dept_rows, pend_rows = [], []

    def staff_cells(r_, name):
        """정교사·정원외 기간제(입력)와 교사 수 합계(수식)"""
        _inp(ws, r_, 3, project.regular(name), fmt="0.#")
        _inp(ws, r_, 4, project.temp(name), fmt="0.#")
        t1, t2 = project.temp_s(name)
        _inp(ws, r_, 17, t1 or None, fmt="0")
        _inp(ws, r_, 18, t2 or None, fmt="0")
        _c(ws, r_, 5, f"=C{r_}+D{r_}+0.5*(N(Q{r_})+N(R{r_}))", fmt="0.#", font=F_BOLD)

    def hours_cells(r_, name, kind, ch, fill):
        if kind == "subtotal":
            members = [row2[c] for c in ch if c in row2]
            for c in (6, 7, 8, 9, 14):
                L = CL(c)
                _c(ws, r_, c, "=" + "+".join(f"{L}{m}" for m in members), fmt=NUM1, fill=fill, font=F_BOLD)
        else:
            a, l2 = agg.get(name), libh.get(name)
            _c(ws, r_, 6, a["actual"][0], fmt=NUM1, fill=fill)
            _c(ws, r_, 7, a["actual"][1], fmt=NUM1, fill=fill)
            _c(ws, r_, 8, l2["actual"][0] or None, fmt=NUM1, fill=fill)
            _c(ws, r_, 9, l2["actual"][1] or None, fmt=NUM1, fill=fill)
            _c(ws, r_, 14, avg2(a["calc"]), fmt=NUM1, fill=fill)

    def sem_T(r_, q):
        """그 학기 교사 수 = 교사 수 − 0.5 × (Q+R) + 그 학기 기간제(0명이면 교사 수)"""
        Ti = f"(N($E{r_})-0.5*(N($Q{r_})+N($R{r_}))+N(${q}{r_}))"
        return f"IF({Ti}>0,{Ti},$E{r_})"

    def calc_pair(names):
        """분반기준 학기별 시수(화면과 같은 방식으로 학기마다 나눈 뒤 평균하려고)"""
        return [sum(agg[n]["calc"][i] for n in names if n in agg) for i in (0, 1)]

    def calc_cell(r_, names, fill, font=F_BASE):
        c1, c2 = calc_pair(names)
        T = f"$E{r_}"
        _c(ws, r_, 15, f'=IF(N({T})=0,"",({fmt_num(c1)}/{sem_T(r_, "Q")}+{fmt_num(c2)}/{sem_T(r_, "R")})/2)', fmt=NUM1, fill=fill, font=font)

    def per_cells(r_, kind, name, fill, names=None):
        T = f"$E{r_}"
        for c, col, q in ((10, "F", "Q"), (11, "G", "R")):
            _c(ws, r_, c, f'=IF(N({T})=0,"",{col}{r_}/{sem_T(r_, q)})', fmt=NUM1, fill=fill, font=F_BOLD)
        calc_cell(r_, names if names is not None else [name], fill)
        _c(ws, r_, 12, f'=IF(COUNT(J{r_}:K{r_})<2,"",(J{r_}+K{r_})/2)', fmt=NUM1, fill=fill, font=F_BOLD)
        _c(ws, r_, 13, _judge([f"J{r_}", f"K{r_}"]), fill=fill)

    for kind, dept, name, ch in layout:
        r_ = row2[name]
        ci = dorder.index(dept) % 8 if dept in dorder else 0
        lab = _fill(DEPT_L[ci])
        nxt = _fill(DEPT_N[ci]) if DEPT_N[ci] else None
        fill = FILL_SUB if kind == "subtotal" else (FILL_GRAY if kind in ("common", "pending") else None)
        _c(ws, r_, 1, dept if kind in ("subtotal", "simple", "pending") else "", font=F_BOLD, fill=lab)
        _c(ws, r_, 2, name if kind != "subtotal" else "(교과 계)", align=LEFT, fill=nxt or fill, font=F_BOLD if kind == "subtotal" else F_BASE)
        if kind in ("detail", "simple"):
            staff_cells(r_, name)
        elif kind == "subtotal":
            normals = [row2[c] for c in ch if project.bucket(c)["kind"] == "normal"]
            for c in (3, 4, 5, 17, 18):
                L = CL(c)
                _c(ws, r_, c, "=" + "+".join(f"N({L}{m})" for m in normals) if normals else 0, fmt="0.#", fill=fill, font=F_BOLD)
        else:
            for c in (3, 4, 5, 17, 18):
                _c(ws, r_, c, "-", fill=FILL_GRAY)
        hours_cells(r_, name, kind, ch, fill)
        if kind in ("simple", "subtotal", "detail"):
            per_cells(r_, kind, name, fill, [c for c in ch if c in agg] if kind == "subtotal" else [name])
        else:
            for c in (10, 11, 12, 13, 15):
                _c(ws, r_, c, None, fill=FILL_GRAY)
        note = {"common": "통합사회·통합과학 등 — 세부에 나누지 않고 교과 계에서만 계산",
                "pending": "교양·진로 중 담당 교과를 아직 안 정한 시수"}.get(kind, "")
        _c(ws, r_, 16, note, font=F_RED if kind == "pending" else F_SUB, align=LEFT, fill=fill)
        if kind in ("simple", "subtotal", "pending"):
            dept_rows.append(r_)
        if kind == "pending":
            pend_rows.append(r_)
    r_ = tot2
    tparts = [x for x in dept_rows if x not in pend_rows]
    _c(ws, r_, 1, "전체", font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, r_, 2, "진로전담·수석교사 제외", align=LEFT, fill=FILL_TOTAL, font=F_BOLD)
    for c in (3, 4, 5, 17, 18):
        L = CL(c)
        _c(ws, r_, c, "=" + "+".join(f"N({L}{x})" for x in tparts) if tparts else 0, fmt="0.#", fill=FILL_TOTAL, font=F_BOLD)
    for c in (6, 7, 8, 9, 14):
        L = CL(c)
        _c(ws, r_, c, "=" + "+".join(f"{L}{x}" for x in dept_rows) if dept_rows else 0, fmt=NUM1, fill=FILL_TOTAL, font=F_BOLD)
    _tot_names = [b["name"] for b in project.buckets if b["kind"] != "special"]
    per_cells(r_, "total", "__total__", FILL_TOTAL, _tot_names)
    _c(ws, r_, 16, "담당 미정·교과 공통 시수도 전체 시수에 포함", font=F_SUB, align=LEFT, fill=FILL_TOTAL)
    _c(ws, sp_head2, 1, "평균에서 뺀 교원 — 진로전담교사·수석교사(맡은 수업 시수)", font=F_BOLD, fill=FILL_SPECIAL, align=LEFT)
    ws.merge_cells(start_row=sp_head2, start_column=1, end_row=sp_head2, end_column=16)
    for n in specials:
        r_ = row2[n]
        _c(ws, r_, 1, "평균 제외", fill=FILL_SPECIAL)
        _c(ws, r_, 2, n, align=LEFT, fill=FILL_SPECIAL)
        staff_cells(r_, n)
        hours_cells(r_, n, "special", [], None)
        for c, col, q in ((10, "F", "Q"), (11, "G", "R")):
            _c(ws, r_, c, f'=IF(N($E{r_})=0,"",{col}{r_}/{sem_T(r_, q)})', fmt=NUM1)
        calc_cell(r_, [n], None)
        _c(ws, r_, 12, f'=IF(COUNT(J{r_}:K{r_})<2,"",(J{r_}+K{r_})/2)', fmt=NUM1)
        _c(ws, r_, 13, None)
        _c(ws, r_, 16, "평균 맡은 수업", font=F_SUB, align=LEFT)
    r_ = all2
    parts_ = [tot2] + [row2[n] for n in specials]
    _c(ws, r_, 1, "전체", font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, r_, 2, "진로전담·수석교사 포함", align=LEFT, fill=FILL_TOTAL, font=F_BOLD)
    for c in (3, 4, 5, 6, 7, 8, 9, 14, 17, 18):
        L = CL(c)
        _c(ws, r_, c, "=" + "+".join(f"N({L}{x})" for x in parts_), fmt="0.#" if c in (3, 4, 5, 17, 18) else NUM1, fill=FILL_TOTAL, font=F_BOLD)
    per_cells(r_, "total", "__total_all__", FILL_TOTAL, _tot_names + list(specials))
    _c(ws, r_, 16, "참고: 진로전담·수석교사까지 넣은 전체 평균 시수", font=F_SUB, align=LEFT, fill=FILL_TOTAL)
    _band_rules(ws, f"J{R0}:L{tot2}", f"J{R0}")
    ws.conditional_formatting.add(f"M{R0}:M{tot2}", CellIsRule(operator="equal", formula=[f'"⚠ {HIGH}시간 넘음"'], font=Font(bold=False, color=HOT, underline="single")))
    _text(ws, last2 + 2, 1, "· 교사 수 = 정교사 + 정원외 기간제 + 0.5 × (1학기 기간제 + 2학기 기간제). 학기 평균 시수는 그 학기 교사 수(학기 기간제는 그 학기에 1명)로 나눈 값입니다.")
    _text(ws, last2 + 3, 1, "· 교양·진로 배정 = 교양 과목(논술·진로와 직업 등)과 진로(창체 학점)를 맡게 된 시수. 진로전담·수석교사에게는 배정하지 않음.")
    _text(ws, last2 + 4, 1, "· 분반기준 = 선택 인원 ÷ 분반 기준 인원으로 정한 반수로 계산한 시수. 실제 운영 시수와의 차이 = 이동수업으로 늘어난 시수.")
    _text(ws, last2 + 5, 1, "· 사회·과학 세부 교과 평균 시수 = 세부 과목 시수 ÷ 세부 교사 수. 통합사회·통합과학 등 공통 시수는 교과 계(교과 전체 시수 ÷ 교과 전체 교사 수)에서만 계산")
    ws.freeze_panes = "C5"
    _widths(ws, [11, 20, 8, 8, 8, 9, 9, 9, 9, 11, 11, 11, 14, 11, 11, 40, 8, 8])

    # ================= 정원 조정 =================
    ws = ws3
    scs = (project.scenarios or [{"name": "조정안", "delta": {}}])[:1]      # 정원 조정은 하나
    S = len(scs)
    cls_txt = " · ".join(f"{g}학년 {project.cls_now(g)}학급" for g in (1, 2, 3))
    _title(ws, f"{year}학년도 정원 조정 — 교과별 교사 수를 늘리고 줄여 보기",
           f"옅은 파랑 '정교사 증감'·'기간제(명)'·'학기 기간제' 칸에 -1, +1처럼 넣으면 교사 수와 평균 시수가 바로 바뀝니다. 시수는 편제표 학년도 학급 수({cls_txt})로 계산한 값(실제 운영 기준)입니다.")
    B0 = 7                                   # 첫 안이 시작하는 열
    W = 11                                   # 안마다 열 수(정교사 증감·기간제 증감·교사 수·1학기 시수·2학기 시수·1학기 평균·2학기 평균·두 학기 평균·현재보다·1학기만 기간제·2학기만 기간제)
    sc_agg = [aggregate(scenario_project(project, sc)) for sc in scs]   # 안마다 교양·진로를 조정 후 교사 수로 다시 나눈 시수
    _c(ws, 3, 3, "현재 시수(학기별)", font=F_BOLD, fill=_fill(ws._rain_l))
    _c(ws, 3, 4, None, fill=_fill(ws._rain_l))
    ws.merge_cells("C3:D3")
    _c(ws, 3, 5, "현재", font=F_BOLD, fill=_fill(ws._rain_l))
    _c(ws, 3, 6, None, fill=_fill(ws._rain_l))
    ws.merge_cells("E3:F3")
    for j, sc in enumerate(scs):
        c0 = B0 + j * W
        _inp(ws, 3, c0, sc["name"])
        ws.cell(3, c0).font = Font(name=FONT, size=12, bold=False, color=X_INK)
        for cc in range(c0 + 1, c0 + W):
            _c(ws, 3, cc, None, fill=FILL_INPUT)
        ws.merge_cells(start_row=3, start_column=c0, end_row=3, end_column=c0 + W - 1)
    heads = ["교과", "담당(세부)", "1학기", "2학기", "교사 수", "현재 평균"]
    for j in range(S):
        heads += ["정교사\n증감", "기간제\n(명)", "교사 수", "1학기\n시수", "2학기\n시수", "1학기\n평균", "2학기\n평균", "두 학기\n평균", "현재보다", "1학기\n기간제", "2학기\n기간제"]
    _head(ws, 4, heads, height=40)
    row3 = {}
    r = 5
    for kind, dept, name, ch in layout:
        row3[name] = r
        r += 1
    tot3 = r
    sp_head3 = r + 2
    r = sp_head3 + 1
    for n in specials:
        row3[n] = r
        r += 1
    all3 = r                                  # 전체(진로전담·수석교사 포함) 줄
    last3 = r
    sub3 = {}
    for kind, dept, name, ch in layout:
        if kind == "subtotal":
            commons = [row3[c] for c in ch if project.bucket(c)["kind"] == "common" and c in row3]
            for c in ch:
                sub3[c] = (row3[name], commons)
    dept3, pend3 = [], []

    def sc_cells(r_, kind, name, ch, fill, tparts=None, hparts=None):
        if kind in ("subtotal", "total", "total_all"):
            for c, L in ((3, "C"), (4, "D")):
                _c(ws, r_, c, "=" + "+".join(f"{L}{m}" for m in hparts) if hparts else 0, fmt=NUM1, fill=fill, font=F_BOLD)
        else:
            a = agg[name]
            _c(ws, r_, 3, a["actual_n"][0], fmt=NUM1, fill=fill)
            _c(ws, r_, 4, a["actual_n"][1], fmt=NUM1, fill=fill)
        for j in range(S):                    # 안별 학기 시수(교양·진로 재배정 반영)
            c0 = B0 + j * W
            for k in (0, 1):
                L = CL(c0 + 3 + k)
                if kind in ("subtotal", "total", "total_all"):
                    v = "=" + "+".join(f"{L}{m}" for m in hparts) if hparts else 0
                else:
                    v = sc_agg[j][name]["actual_n"][k]
                _c(ws, r_, c0 + 3 + k, v, fmt=NUM1, fill=fill if kind not in ("common", "pending") else FILL_GRAY,
                   font=F_BOLD if kind in ("subtotal", "total", "total_all") else F_BASE)
        if kind in ("common", "pending"):
            for c in range(5, B0 + S * W):
                if (c - B0) % W in (3, 4) and c >= B0:
                    continue
                _c(ws, r_, c, None, fill=FILL_GRAY)
            return
        src = tot2 if kind == "total" else (all2 if kind == "total_all" else row2[name])
        _c(ws, r_, 5, f"='{S2}'!E{src}", fmt="0.#", fill=fill, font=F_LINKF)
        _c(ws, r_, 6, f"='{S2}'!L{src}", fmt=NUM1, fill=fill, font=F_LINKF)
        srow, crows = sub3.get(name, (None, [])) if kind == "detail" else (None, [])
        for j in range(S):
            c0 = B0 + j * W
            dr, dt, tc = CL(c0), CL(c0 + 1), CL(c0 + 2)       # 정교사 증감, 기간제 증감, 교사 수
            q1, q2 = CL(c0 + 9), CL(c0 + 10)                   # 1학기만·2학기만 기간제(교사 수에는 0.5명씩)
            if kind in ("detail", "simple", "special"):
                t1_, t2_ = project.temp_s(name)
                base = {"reg": 0, "tmp": project.temp(name), "s1": t1_, "s2": t2_}     # 정교사는 증감, 기간제는 인원 그대로
                for k, part in ((0, "reg"), (1, "tmp"), (9, "s1"), (10, "s2")):
                    v = base[part] + sc_delta(scs[j], name, part)
                    _inp(ws, r_, c0 + k, v if (v or part == "tmp") else None, fmt=DELTA if part == "reg" else "0.#")
                _c(ws, r_, c0 + 2, f"=MAX(0,N('{S2}'!C{row2[name]})+N({dr}{r_}))+MAX(0,N({dt}{r_}))+0.5*(MAX(0,N({q1}{r_}))+MAX(0,N({q2}{r_})))", fmt="0.#", fill=fill, font=F_BOLD)
            else:
                for k, L in ((0, dr), (1, dt), (9, q1), (10, q2)):
                    _c(ws, r_, c0 + k, "=" + "+".join(f"N({L}{m})" for m in tparts) if tparts else 0, fmt=DELTA if k == 0 else "0.#", fill=fill, font=F_BOLD)
                _c(ws, r_, c0 + 2, "=" + "+".join(f"N({tc}{m})" for m in tparts) if tparts else 0, fmt="0.#", fill=fill, font=F_BOLD)
            T = f"{tc}{r_}"
            for k, q in ((0, q1), (1, q2)):     # 세부는 자기 과목 시수만(교과 공통 시수는 교과 계에서만)
                h = CL(c0 + 3 + k)
                Ti = f"(N({T})-0.5*(N({q1}{r_})+N({q2}{r_}))+N({q}{r_}))"     # 그 학기 교사 수(학기 기간제는 그 학기에 1명)
                _c(ws, r_, c0 + 5 + k, f'=IF(N({T})=0,"",{h}{r_}/IF({Ti}>0,{Ti},{T}))', fmt=NUM1, fill=fill, font=F_BOLD)
            a1, a2 = CL(c0 + 5), CL(c0 + 6)
            _c(ws, r_, c0 + 7, f'=IF(COUNT({a1}{r_}:{a2}{r_})<2,"",({a1}{r_}+{a2}{r_})/2)', fmt=NUM1, fill=fill, font=F_BOLD)
            av = CL(c0 + 7)
            _c(ws, r_, c0 + 8, f'=IF(OR({av}{r_}="",$F{r_}=""),"",{av}{r_}-$F{r_})', fmt=DELTA, fill=fill)

    for kind, dept, name, ch in layout:
        r_ = row3[name]
        ci = dorder.index(dept) % 8 if dept in dorder else 0
        lab = _fill(DEPT_L[ci])
        nxt = _fill(DEPT_N[ci]) if DEPT_N[ci] else None
        fill = FILL_SUB if kind == "subtotal" else (FILL_GRAY if kind in ("common", "pending") else None)
        _c(ws, r_, 1, dept if kind in ("subtotal", "simple", "pending") else "", font=F_BOLD, fill=lab)
        _c(ws, r_, 2, name if kind != "subtotal" else "(교과 계)", align=LEFT, fill=nxt or fill, font=F_BOLD if kind == "subtotal" else F_BASE)
        tparts = [row3[c] for c in ch if project.bucket(c)["kind"] == "normal"]
        hparts = [row3[c] for c in ch if c in row3]
        sc_cells(r_, kind, name, ch, fill, tparts, hparts)
        if kind in ("simple", "subtotal", "pending"):
            dept3.append(r_)
        if kind == "pending":
            pend3.append(r_)
    r_ = tot3
    _c(ws, r_, 1, "전체", font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, r_, 2, "진로전담·수석교사 제외", align=LEFT, fill=FILL_TOTAL, font=F_BOLD)
    sc_cells(r_, "total", "__total__", [], FILL_TOTAL, [x for x in dept3 if x not in pend3], dept3)
    _c(ws, sp_head3, 1, "평균에서 뺀 교원 — 진로전담교사·수석교사", font=F_BOLD, fill=FILL_SPECIAL, align=LEFT)
    ws.merge_cells(start_row=sp_head3, start_column=1, end_row=sp_head3, end_column=B0 + S * W - 1)
    for n in specials:
        r_ = row3[n]
        _c(ws, r_, 1, "평균 제외", fill=FILL_SPECIAL)
        _c(ws, r_, 2, n, align=LEFT, fill=FILL_SPECIAL)
        sc_cells(r_, "special", n, [], None)
    r_ = all3
    _c(ws, r_, 1, "전체", font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, r_, 2, "진로전담·수석교사 포함", align=LEFT, fill=FILL_TOTAL, font=F_BOLD)
    p3 = [tot3] + [row3[n] for n in specials]
    sc_cells(r_, "total_all", "__total_all__", [], FILL_TOTAL, p3, p3)
    for j in range(S):
        c0 = B0 + j * W
        _band_rules(ws, f"{CL(c0 + 5)}5:{CL(c0 + 7)}{tot3}", f"{CL(c0 + 5)}5")
    _text(ws, last3 + 2, 1, f"· 평균 시수가 {HIGH}시간을 넘으면 오류 강조색 밑줄 글자로 표시합니다.")
    _text(ws, last3 + 3, 1, "· 교사 수 = 지금 정교사 + 정교사 증감 + 기간제(명) + 0.5 × (1학기 기간제 + 2학기 기간제). 기간제 칸은 증감이 아니라 그 안의 인원(처음 값 = 지금 인원). 현재보다 = 조정 후 평균 − 현재 평균(+ 늘어남, − 줄어듦).")
    _text(ws, last3 + 4, 1, "· 안별 1학기·2학기 시수 = ④에서 '자동'으로 나눈 교양·진로를 그 안의 조정 후 교사 수로 다시 나눈 값(프로그램 계산; 직접 고친 과목·진로전담/수석 몫·비워 둔 과목은 그대로). 증감이 없는 안은 지금 배정 그대로.")
    _text(ws, last3 + 6, 1, "· 1학기·2학기 기간제 = 한 학기만 근무하는 기간제 인원. 교사 수에는 0.5명씩, 그 학기 평균 계산에는 1명으로 셉니다.")
    _text(ws, last3 + 5, 1, "· 엑셀에서 증감을 바꾸면 교사 수만 다시 계산되고 교양·진로 재배정은 반영되지 않습니다. 증감·학급 수·선택 인원이 바뀌면 프로그램에서 고친 뒤 보고서를 다시 만드세요.")
    ws.freeze_panes = ws.cell(5, 3)
    _widths(ws, [11, 20, 9, 9, 8, 9] + [7, 7, 8, 8, 8, 9, 9, 9, 9, 8, 8] * S)

    # ================= 요약 =================
    ws = ws1
    _title(ws, f"{school} {year}학년도 교원 수업 시수 요약", f"만든 날 {now_text()} · 실제 운영(이동수업 반수) 기준 · 진로전담·수석교사는 평균에서 제외")
    _c(ws, 4, 1, "학급 수", font=F_BOLD, fill=_fill(ws._rain_d))
    for j, t in enumerate(["1학년", "2학년", "3학년", "계"]):
        _c(ws, 4, 2 + j, t, font=F_HEAD, fill=_fill(ws._rain_d))
    q = 5
    _c(ws, q, 1, f"{year}학년도", font=F_BOLD, fill=_fill(ws._rain_l))
    for g in (1, 2, 3):
        _c(ws, q, 1 + g, project.cls_now(g))
    _c(ws, q, 5, f"=SUM(B{q}:D{q})", font=F_BOLD)
    # 핵심 숫자
    _c(ws, 4, 7, "한눈에 보기", font=F_BOLD, fill=_fill(ws._rain_d))
    _c(ws, 4, 8, "1학기", font=F_HEAD, fill=_fill(ws._rain_d))
    _c(ws, 4, 9, "2학기", font=F_HEAD, fill=_fill(ws._rain_d))
    _c(ws, 4, 10, "평균", font=F_HEAD, fill=_fill(ws._rain_d))
    _c(ws, 5, 7, "평균 주당 시수(진로전담·수석 제외)", font=F_BOLD, fill=_fill(ws._rain_l), align=LEFT)
    for j, col in enumerate("JKL"):
        _c(ws, 5, 8 + j, f"='{S2}'!{col}{tot2}", font=F_BIG, fmt=NUM1)
    _c(ws, 6, 7, "교사 수(진로전담·수석 제외)", font=F_BOLD, fill=_fill(ws._rain_l), align=LEFT)
    _c(ws, 6, 8, f"='{S2}'!E{tot2}", font=F_BOLD, fmt="0.#")
    _c(ws, 6, 11, f"=\"정교사 \"&'{S2}'!C{tot2}&\" + 기간제 \"&'{S2}'!D{tot2}", font=F_SUB, align=NOWRAP, border=False)
    ws.merge_cells("H6:J6")
    hot_rng = f"'{S2}'!M{R0}:M{tot2 - 1}"
    _c(ws, 7, 7, f"{HIGH}시간 넘는 교과(세부)", font=F_BOLD, fill=_fill(ws._rain_l), align=LEFT)
    _c(ws, 7, 8, f'=COUNTIF({hot_rng},"⚠*")', font=F_RED, fmt='0"개"')
    ws.merge_cells("H7:J7")
    _c(ws, 8, 7, f"{LOW}시간 미만 교과(세부)", font=F_BOLD, fill=_fill(ws._rain_l), align=LEFT)
    _c(ws, 8, 8, f'=COUNTIF({hot_rng},"{LOW}시간 미만")', font=F_BOLD, fmt='0"개"')
    ws.merge_cells("H8:J8")
    _c(ws, 9, 7, "평균 주당 시수(진로전담·수석 포함)", font=F_BOLD, fill=_fill(ws._rain_l), align=LEFT)
    for j, col in enumerate("JKL"):
        _c(ws, 9, 8 + j, f"='{S2}'!{col}{all2}", font=F_BOLD, fmt=NUM1)
        # 교과별 표
    q0 = 11
    _text(ws, q0 - 1, 1, "교과별 평균 주당 시수", font=F_BOLD)
    _head(ws, q0, ["교과", "교사 수", "1학기", "2학기", "평균", "판정", "교양·진로\n배정(평균)"], height=36)
    drows = [(kind, dept, name) for kind, dept, name, ch in layout if kind in ("simple", "subtotal")]
    for i, (kind, dept, name) in enumerate(drows):
        q = q0 + 1 + i
        src = row2[name]
        ci = dorder.index(dept) % 8 if dept in dorder else 0
        _c(ws, q, 1, dept, font=F_BOLD, fill=_fill(DEPT_L[ci]))
        _c(ws, q, 2, f"='{S2}'!E{src}", fmt="0.#", fill=_fill(DEPT_N[ci]) if DEPT_N[ci] else None)
        _c(ws, q, 3, f"='{S2}'!J{src}", fmt=NUM1, font=F_BOLD)
        _c(ws, q, 4, f"='{S2}'!K{src}", fmt=NUM1, font=F_BOLD)
        _c(ws, q, 5, f"='{S2}'!L{src}", fmt=NUM1, font=F_BOLD)
        _c(ws, q, 6, f"='{S2}'!M{src}")
        _c(ws, q, 7, _lib_avg_formula(S2, src), fmt=NUM1)
    ql = q0 + len(drows)
    q = ql + 1
    _c(ws, q, 1, "전체", font=F_BOLD, fill=FILL_TOTAL)
    for c, col in ((2, "E"), (3, "J"), (4, "K"), (5, "L"), (6, "M")):
        _c(ws, q, c, f"='{S2}'!{col}{tot2}", fmt="0.#" if c == 2 else NUM1, font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, q, 7, _lib_avg_formula(S2, tot2), fmt=NUM1, fill=FILL_TOTAL)
    _band_rules(ws, f"C{q0 + 1}:E{q}", f"C{q0 + 1}")
    ws.conditional_formatting.add(f"F{q0 + 1}:F{q}", CellIsRule(operator="equal", formula=[f'"⚠ {HIGH}시간 넘음"'], font=Font(bold=False, color=HOT, underline="single")))
    if drows:
        ch_ = BarChart()
        ch_.type = "col"
        ch_.grouping = "clustered"
        ch_.title = f"교과별 평균 주당 시수(1학기·2학기) — {LOW}~{HIGH}시간 구간"
        _plain_title(ch_)
        ch_.y_axis.title = "시간"
        data = Reference(ws, min_col=3, max_col=4, min_row=q0, max_row=ql)
        cats = Reference(ws, min_col=1, min_row=q0 + 1, max_row=ql)
        ch_.add_data(data, titles_from_data=True)
        ch_.set_categories(cats)
        _soft_bars(ch_)
        ch_.height = 8.5
        ch_.width = 17
        ws.add_chart(ch_, "I11")
    # 학교 전체 시수 비교
    rows_b, tb = baseline_compare(project)
    sc_ = school_compare(project)
    k0 = q + 3
    _text(ws, k0 - 1, 1, f"학교 전체 시수 비교 — 편제표로 계산한 시수 · 교사들이 맡은 시수 합(겸임·강사 포함) · 학급 수 × {STD_PER_CLASS}(학교 기준)", font=F_BOLD)
    _head(ws, k0, ["학기", "편제표로 계산한\n전체 시수", "교사들이 맡은\n시수 합(겸임·강사 포함)", "교과 안 정한\n교양·진로", f"학급 수 × {STD_PER_CLASS}\n({project.cls_total()}학급)",
                   f"전체 시수 −\n학급 수 × {STD_PER_CLASS}"], height=40)
    for i, (key, lab) in enumerate(((1, "1학기"), (2, "2학기"), ("avg", "두 학기 평균"))):
        qq = k0 + 1 + i
        t = sc_[key]
        _c(ws, qq, 1, lab, font=F_BOLD, fill=_fill(RAIN_L[i]))
        _c(ws, qq, 2, round(t["total"], 2), fmt=NUM1, font=F_BOLD)
        _c(ws, qq, 3, round(t["teacher"], 2), fmt=NUM1)
        _c(ws, qq, 4, round(t["pending"], 2), fmt=NUM1)
        _c(ws, qq, 5, t["base30"], fmt=NUM1)
        _c(ws, qq, 6, f"=B{qq}-E{qq}", fmt=DELTA, font=F_BOLD)
    _text(ws, k0 + 4, 1, f"· 전체 시수가 학급 수 × {STD_PER_CLASS}보다 많으면 선택과목 분반(이동수업) 등으로 수업이 늘어난 것, 적으면 제외 과목(온라인·공동교육과정 등)이나 학급당 학점이 30보다 적은 학기가 있는 것입니다.")
    k0 += 1
    # 확인할 점
    w0 = k0 + 6
    _text(ws, w0 - 1, 1, "확인할 점", font=F_BOLD)
    ws_list = warnings(project) or ["특별히 확인할 점이 없습니다."]
    for i, t in enumerate(ws_list[:12]):
        _c(ws, w0 + i, 1, "· " + t, align=NOWRAP, border=False)
    _widths(ws, [19, 11, 11, 11, 11, 15, 30, 11, 11, 11])

    # ================= 과목별 시수 =================
    ws = _sheet(wb, S4, 3)
    _title(ws, f"{year}학년도 과목별 시수", "주당 시수 = 학점 × 실제 운영 반수. ★·옅은 파랑 = 진로(창체 학점), '제외' 표시 = 계산에서 뺀 과목(온라인·공동교육과정 등)")
    _head(ws, 4, ["학년", "학기", "과목", "담당 교과", "학점", "선택 인원", "선택 인원\n기준 반수", "실제\n운영 반수", "주당 시수", "비고"], height=40)
    q = 5
    for r in sorted(project.rows, key=lambda x: (x["grade"], x["sem"], 1 if x.get("career") else 0, x["id"])):
        c = row_calc(project, r)
        unit, parts = alloc_of(project, r["id"])
        fill = FILL_CAREER if r.get("career") else (FILL_GRAY if not r["include"] else None)
        notes = []
        if parts:
            notes.append(("맡은 교과: " if unit == "반" else "가져간 시간: ") + ", ".join(f"{k} {fmt(v)}{'반' if unit == '반' else '시간'}" for k, v in parts.items()))
        if not r["include"]:
            notes.append("계산 제외")
        if c.get("by_sec"):
            notes.append("선택 인원 없이 분반 수로 계산")
        vals = [r["grade"], r["sem"], r["name"], r["dept"] if r["dept"] != PENDING else "교양·진로(배정)", r["credits"],
                r.get("students") if r["mode"] == "선택인원" else None, c["calc"] if r["mode"] == "선택인원" else None, c["actual"],
                round(c["h_actual"], 2), "; ".join(notes)]
        for j, v in enumerate(vals, 1):
            _c(ws, q, j, v, literal=True, fill=fill if j <= 3 else None, fmt=NUM1 if j == 9 else ("0.##" if j == 5 else None),
               align=LEFT if j in (3, 10) else CENTER, font=F_BOLD if j in (3, 9) else F_BASE)
        q += 1
    _c(ws, q, 3, "합계", font=F_BOLD, fill=FILL_TOTAL)
    _c(ws, q, 9, f"=SUM(I5:I{q - 1})", font=F_BOLD, fill=FILL_TOTAL, fmt=NUM1)
    ws.freeze_panes = "D5"
    ws.auto_filter.ref = f"A4:J{q - 1}"
    _widths(ws, [6, 6, 26, 16, 6, 9, 10, 9, 9, 52])

    # ================= 교양·진로 배정 =================
    ws = _sheet(wb, S5, 4)
    _title(ws, "교양·진로 배정 · 진로전담/수석교사 담당 수업", "교양 과목(논술·진로와 직업 등)과 진로(창체 학점)는 진로전담·수석교사를 빼고 교과에 나눴습니다. '자동' = 프로그램이 평균 시수가 고르게 되도록 나눔, '직접' = 담당자가 고침.")
    _head(ws, 4, ["학년", "학기", "과목", "반수", "주당 시수", "맡은 교과(반수)", "나눈 방법", "아직 안 정한 시수"], height=36)
    q = 5
    for r in sorted([x for x in project.rows if is_liberal_row(x) and x["include"]], key=lambda x: (x["grade"], x["sem"], x["id"])):
        c = row_calc(project, r)
        unit, parts = alloc_of(project, r["id"])
        a = project.alloc.get(str(r["id"])) or {}
        left = c["h_actual"] - sum(alloc_taken(project, r, c)["actual"].values())
        fill = FILL_CAREER if r.get("career") else FILL_LIB
        vals = [r["grade"], r["sem"], r["name"], c["actual"], round(c["h_actual"], 2),
                ", ".join(f"{k} {fmt(v)}" for k, v in parts.items()) or "(아직 없음)", ("자동" if a.get("auto") else "직접") if parts else "-", round(left, 2)]
        for j, v in enumerate(vals, 1):
            _c(ws, q, j, v, literal=True, fill=fill if j <= 3 else None, align=LEFT if j in (3, 6) else CENTER, fmt=NUM1 if j in (5, 8) else None,
               font=F_RED if j == 8 and left > 1e-9 else F_BASE)
        q += 1
    q += 1
    _text(ws, q, 1, "교과별로 받은 교양·진로 시수", font=F_BOLD)
    q += 1
    _head(ws, q, ["교과(담당)", None, "1학기", "2학기", "학기 평균"], height=24)
    ws.merge_cells(start_row=q, start_column=1, end_row=q, end_column=2)
    q += 1
    for b in project.buckets:
        l2 = libh.get(b["name"])
        if l2 and sum(l2["actual"]) > 1e-9:
            ci_ = dorder.index(b["dept"]) % 8 if b["dept"] in dorder else 0
            _c(ws, q, 1, b["name"], align=LEFT, fill=_fill(DEPT_L[ci_]))
            _c(ws, q, 2, None)
            ws.merge_cells(start_row=q, start_column=1, end_row=q, end_column=2)
            _c(ws, q, 3, round(l2["actual"][0], 2), fmt=NUM1, fill=_fill(DEPT_N[ci_]) if DEPT_N[ci_] else None)
            _c(ws, q, 4, round(l2["actual"][1], 2), fmt=NUM1)
            _c(ws, q, 5, round(avg2(l2["actual"]), 2), fmt=NUM1, font=F_BOLD)
            q += 1
    q += 1
    _text(ws, q, 1, "과목 시수 나누기 — 한 과목을 수석·진로전담·다른 교과 교사가 나눠 맡은 시간(나머지는 원래 교과)", font=F_BOLD)
    q += 1
    _head(ws, q, ["맡은 교사", "학년", "학기", "과목", "주당 시간", "원래 교과"], height=24)
    q += 1
    any_sp = False
    for r in project.rows:
        if is_liberal_row(r):
            continue
        unit, parts = alloc_of(project, r["id"])
        if not parts:
            continue
        c = row_calc(project, r)
        taken = alloc_taken(project, r, c)["actual"]
        for k in parts:
            sp_ = project.bucket(k) and project.bucket(k)["kind"] == "special"
            for j, val in enumerate([k, r["grade"], r["sem"], r["name"], round(taken.get(k, 0), 2), r["dept"]], 1):
                _c(ws, q, j, val, literal=True, fill=FILL_SPECIAL if j == 1 and sp_ else None, fmt=NUM1 if j == 5 else None, align=LEFT if j == 4 else CENTER)
            q += 1
            any_sp = True
    if not any_sp:
        _c(ws, q, 1, "(없음)", border=False)
    _widths(ws, [16, 6, 26, 7, 10, 48, 10, 14])

    # ================= 교과별 세부 =================
    ws = _sheet(wb, S8, 7)
    _title(ws, f"{year}학년도 교과별 세부 시수 (실제 운영 기준)",
           "교과마다 학년·학기별 과목 수와 주당 시수. 사회·과학은 세부 교과별, 공통 과목(통합사회·통합과학 등)은 따로, "
           "교양·진로(창체) 배정과 다른 교과에서 나눠 받은 시수도 따로 표시. 값은 보고서를 만든 때의 계산값(수식 아님).")
    q = 4
    NC = 1 + 2 * len(GS) + 3
    for d in dept_detail(project):
        if not d["items"] and d["special"]:
            continue
        ci = dorder.index(d["dept"]) % 8 if d["dept"] in dorder else 0
        _c(ws, q, 1, d["dept"] + (" (평균 제외)" if d["special"] else ""), font=F_BOLD, fill=_fill(DEPT_L[ci]), align=LEFT)
        _c(ws, q, 2, f"교사 {fmt(d['teachers'])}명 · 주당 시수 1학기 {fmt(round(d['lines'][-1]['s1'], 1))} · 2학기 {fmt(round(d['lines'][-1]['s2'], 1))}",
           font=F_SUB, align=NOWRAP, border=False)
        q += 1
        # 요약: 머리글 두 줄(학년·학기 / 과목 수·시수)
        _c(ws, q, 1, "구분", font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
        _c(ws, q + 1, 1, None, fill=_fill(ws._rain_d)).border = HEAD_BORDER
        ws.merge_cells(start_row=q, start_column=1, end_row=q + 1, end_column=1)
        for i, (g, s_) in enumerate(GS):
            c0 = 2 + 2 * i
            _c(ws, q, c0, f"{g}학년 {s_}학기", font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
            _c(ws, q, c0 + 1, None, fill=_fill(ws._rain_d)).border = HEAD_BORDER
            ws.merge_cells(start_row=q, start_column=c0, end_row=q, end_column=c0 + 1)
            _c(ws, q + 1, c0, "과목", font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
            _c(ws, q + 1, c0 + 1, "시수", font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
        for j, t in enumerate(("1학기 계", "2학기 계", "두 학기 평균")):
            c0 = 2 + 2 * len(GS) + j
            _c(ws, q, c0, t, font=F_HEAD, fill=_fill(ws._rain_d)).border = HEAD_BORDER
            _c(ws, q + 1, c0, None, fill=_fill(ws._rain_d)).border = HEAD_BORDER
            ws.merge_cells(start_row=q, start_column=c0, end_row=q + 1, end_column=c0)
        q += 2
        for ln in d["lines"]:
            tot_row = ln["kind"] == "계"
            fill = FILL_TOTAL if tot_row else {"공통": FILL_GRAY, "교양": FILL_LIB, "진로(창체)": FILL_CAREER}.get(ln["kind"])
            _c(ws, q, 1, ln["label"], align=LEFT, fill=fill, font=F_BOLD if tot_row else F_BASE, literal=True)
            for i, gs in enumerate(GS):
                n_, h_ = ln["cells"][gs]
                _c(ws, q, 2 + 2 * i, n_ or None, fmt=NUM0, fill=fill)
                _c(ws, q, 3 + 2 * i, round(h_, 2) if n_ else None, fmt=NUM1, fill=fill, font=F_BOLD if tot_row else F_BASE)
            c0 = 2 + 2 * len(GS)
            _c(ws, q, c0, round(ln["s1"], 2), fmt=NUM1, fill=fill, font=F_BOLD)
            _c(ws, q, c0 + 1, round(ln["s2"], 2), fmt=NUM1, fill=fill, font=F_BOLD)
            _c(ws, q, c0 + 2, round((ln["s1"] + ln["s2"]) / 2, 2), fmt=NUM1, fill=fill)
            q += 1
        # 과목 목록
        if d["items"]:
            q += 1
            heads = ["과목", "구분", "담당(세부)", "학년", "학기", "학점", "반수", "주당 시수", "비고"]
            for j, h_ in enumerate(heads, 1):
                _c(ws, q, j, h_, font=F_HEAD, fill=_fill(ws._rain_l)).border = HEAD_BORDER
            ws.merge_cells(start_row=q, start_column=9, end_row=q, end_column=NC)
            q += 1
            for x in d["items"]:
                fill = {"공통": FILL_GRAY, "교양": FILL_LIB, "진로(창체)": FILL_CAREER}.get(x["kind"])
                vals = [x["name"], x["kind"], x["bucket"], x["grade"], x["sem"], x["credits"],
                        x["sections"], round(x["hours"], 2), x["note"] or (x["block"] if x["block"] not in ("학교지정", CAREER_BLOCK) else "")]
                for j, val in enumerate(vals, 1):
                    _c(ws, q, j, val, literal=True, fill=fill if j <= 3 else None, align=LEFT if j in (1, 3, 9) else CENTER,
                       fmt=NUM1 if j == 8 else ("0.##" if j in (6, 7) else None), font=F_RED if x["kind"] == "미배정" and j == 2 else F_BASE)
                ws.merge_cells(start_row=q, start_column=9, end_row=q, end_column=NC)
                q += 1
        q += 2
    _widths(ws, [24] + [7, 8] * len(GS) + [9, 9, 9])
    ws.column_dimensions["B"].width = 11
    ws.column_dimensions["C"].width = 14
    ws.freeze_panes = "B4"
    wb.move_sheet(ws, offset=-(len(wb.sheetnames) - 1 - wb.sheetnames.index(S2) - 1))

    # ================= 점검 =================
    ws = _sheet(wb, S6, 5)
    _title(ws, "편제표·시수 점검", "편제표 오류와 이동수업으로 늘어난 시수를 확인합니다.")
    _text(ws, 3, 1, "① 학급 하나가 주당 듣는 학점(참고용) — 학교 지정 + 선택군 이수 학점 + 진로(창체) 1", font=F_BOLD)
    _head(ws, 4, ["학년", "학기", "학교 지정", "선택 과목", "진로(창체)", "합계", "분반 기준\n인원"], height=34)
    q = 5
    for x in class_credit_check(project):
        vals = [x["grade"], x["sem"], x["fixed"], x["elective"], x["career"], x["total"], project.divisor(x["grade"], x["sem"])]
        for j, v in enumerate(vals, 1):
            _c(ws, q, j, v, fmt="0.##" if 3 <= j <= 7 else None, font=F_BOLD if j == 6 else F_BASE,
               fill=_fill(RAIN_L[(x["grade"] - 1) * 2 + x["sem"] - 1]) if j <= 2 else None)
        q += 1
    q += 1
    _text(ws, q, 1, "② 학년·학기별 전체 시수 — 학급 수 × 학급당 학점과 비교", font=F_BOLD)
    q += 1
    _head(ws, q, ["학년", "학기", "학급 수", "학급당\n학점", "기준 시수", "실제 운영\n총시수", "차이"], height=40)
    q += 1
    for x in rows_b:
        vals = [x["grade"], x["sem"], x["classes"], x["per_class"], x["base"], round(x["actual"], 2), round(x["actual"] - x["base"], 2)]
        for j, v in enumerate(vals, 1):
            _c(ws, q, j, v, fmt=DELTA if j == 7 else (NUM1 if j in (4, 5, 6) else None),
               fill=_fill(RAIN_L[(x["grade"] - 1) * 2 + x["sem"] - 1]) if j <= 2 else None, font=F_BOLD if j in (6, 7) else F_BASE)
        q += 1
    q += 1
    _text(ws, q, 1, "③ 선택과목(이동수업) 반수 — 선택 인원 기준 반수와 실제 운영 반수", font=F_BOLD)
    q += 1
    _head(ws, q, ["학년", "학기", "선택과목 수", "선택 인원 합", "선택 인원\n기준 반수", "실제\n운영 반수", "늘어난 반", "늘어난 시수"], height=40)
    q += 1
    for m in move_compare(project):
        vals = [m["grade"], m["sem"], m["count"], m["students"], m["calc"], m["actual"], m["actual"] - m["calc"], round(m["h_actual"] - m["h_calc"], 2)]
        for j, v in enumerate(vals, 1):
            _c(ws, q, j, v, fmt=NUM1 if j == 8 else None, fill=_fill(RAIN_L[(m["grade"] - 1) * 2 + m["sem"] - 1]) if j <= 2 else None,
               font=F_BOLD if j in (7, 8) else F_BASE)
        q += 1
    q += 1
    _text(ws, q, 1, "④ 이동수업 반 수 vs 1인 선택과목 수 × 학급 수 — 이동수업으로 반을 늘리지 않을 때와 비교, 같아지는 분반 기준 인원", font=F_BOLD)
    q += 1
    _head(ws, q, ["학년", "학기", "선택군", "1인 선택\n과목 수", "학급 수", "기준 반수\n(과목×학급)", "분반기준\n반수", "실제\n운영 반수",
                  "분반기준\n−기준", "실제\n−기준", "지금 분반\n기준 인원", "같아지는\n분반 기준 인원"], height=40)
    q += 1
    for x in elective_base(project):
        fill_ = _fill(RAIN_L[(x["grade"] - 1) * 2 + x["sem"] - 1])
        lines_ = [("계", x)] + [(b["block"], b) for b in x["blocks"]] if len(x["blocks"]) > 1 else [("계" if not x["blocks"] else x["blocks"][0]["block"], x)]
        for lab, b in lines_:
            tot_ = lab == "계"
            has = b["base"] is not None
            vals = [x["grade"], x["sem"], lab, b["k"] if has else "선택군 학점 없음", x["classes"], b["base"] if has else None, b["calc"], b["actual"],
                    (b["calc"] - b["base"]) if has else None, (b["actual"] - b["base"]) if has else None, x["divisor"],
                    eq_text(b["eq"], b["le"]) if has else ""]
            for j, v in enumerate(vals, 1):
                _c(ws, q, j, v, literal=True, fmt=DELTA if j in (9, 10) else ("0.##" if j in (4, 6) else None),
                   fill=fill_ if j <= 2 else (FILL_SUB if tot_ and len(x["blocks"]) > 1 else None),
                   font=F_BOLD if j in (6, 12) or tot_ else F_BASE, align=LEFT if j == 3 else CENTER)
            q += 1
    _text(ws, q + 1, 1, "· 1인 선택과목 수 = 선택군 이수 학점 ÷ 과목 학점(편제표). 기준 반수 = 1인 선택과목 수 × 그 학년 학급 수.")
    _text(ws, q + 2, 1, "· 같아지는 분반 기준 인원 = 분반기준 반수(선택 인원 ÷ 분반 기준 인원, 올림) 합이 기준 반수와 같아지는 인원. 없으면 기준 이하가 되는 가장 작은 인원.")
    _widths(ws, [8, 8, 16, 12, 12, 12, 12, 12, 12, 12, 12, 22])

    # ================= 도움말 =================
    ws = _sheet(wb, S7, 6)
    _title(ws, "이 보고서 보는 법")
    help_lines = [
        ("요약", "학급 수, 평균 주당 시수(1학기·2학기·평균), 교과별 평균 시수와 그래프, 전체 시수 점검, 확인할 점"),
        ("교과별 시수", "교과(사회·과학은 세부 과목)별 1학기·2학기 시수와 평균 시수. 교사 수 = 정교사 + 정원외 기간제 + 0.5 × 학기 기간제(옅은 파랑 칸)이고, 칸을 바꾸면 다시 계산됩니다."),
        ("교과별 세부", "교과마다 학년·학기별 과목 수와 주당 시수. 사회·과학은 세부 교과별, 공통 과목·교양·진로(창체)·나눠 받은 시수는 따로 줄을 두고 아래에 과목 목록."),
        ("정원 조정", "교과별 정교사·정원외 기간제를 늘리거나 줄이면(옅은 파랑 '정교사 증감'·'기간제(명)' 칸) 평균 시수가 어떻게 바뀌는지 보는 표."),
        ("과목별 시수", "학년·학기별 과목, 학점, 반수, 주당 시수. 선택과목은 선택 인원과 반수."),
        ("교양·진로 배정", "교양 과목(논술·진로와 직업 등)과 진로(창체 학점)를 어느 교과가 몇 반 맡는지, 과목 시수 나누기(수석·진로전담·다른 교과 교사가 맡은 시간)."),
        ("점검", "편제표 학급당 학점(참고)·학기별 분반 기준 인원, 학급 수 × 학급당 학점과의 차이, 이동수업으로 늘어난 반·시수, 1인 선택과목 수 × 학급 수와 비교·같아지는 분반 기준 인원."),
        ("색", f"옅은 파랑 칸 = 바꿀 수 있는 칸(정교사·기간제·증감) · 오류 강조색 밑줄 글자 = {HIGH}시간 넘음 · 요약 그래프 = {LOW}~{HIGH}시간 구간만 · ★ = 진로(창체 1학점) · 교과 이름 칸 진하기 번갈아 = 교과 구분"),
        ("빠진 교원", "보건·영양·상담·사서·교장·교감·특수학급(도움반) 등 수업 시수로 정원을 계산하지 않는 교원은 넣지 않았습니다. 진로전담·수석교사는 평균에서 뺐습니다."),
        ("주의", "학교 안에서 검토하기 위한 계산 자료입니다. 교원 정원 배정 기준은 시·도교육청 지침을 따릅니다."),
    ]
    for i, (a, b) in enumerate(help_lines):
        _c(ws, 3 + i, 1, a, font=F_BOLD, fill=_fill(RAIN_L[i % 8]), align=LEFT)
        _c(ws, 3 + i, 2, b, align=LEFT)
        ws.row_dimensions[3 + i].height = 34
    _widths(ws, [16, 120])
    # 문구 — 시트마다 아래쪽에(굵은 두 줄 문구는 요약·교과별 시수·정원 조정·도움말)
    plan = {S1: (True, 0), S2: (True, 1), S3: (True, 3), S4: (False, 1), S5: (False, 2), S6: (False, 0), S7: (True, 2)}
    for w_ in (wb.worksheets if REPORT_QUOTES else []):
        feat, qi = plan.get(w_.title, (False, 0))
        r_ = w_.max_row + 2
        if feat:
            r_ = _featured(w_, r_) + 1
        _quote(w_, r_, X_QUOTES[qi])
    wb.active = 0
    try:
        from openpyxl.workbook.properties import CalcProperties
        wb.calculation = CalcProperties(fullCalcOnLoad=True)
    except Exception:
        pass
    wb.save(path)
    return path


def now_text():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


##############################################################################
# ============================================================
# 3. 화면(PySide6) — 왼쪽 단계 목록 · 한 색 4단계(#FCF8F8 바탕 → #F5AFAF), 맞닿는 면은 한 단계 차이 · 노트북 화면(1366×768)에 맞춤
# ============================================================
import random
import sys
import traceback

from PySide6.QtCore import QEasingCurve, QEvent, QObject, QPropertyAnimation, QRectF, QSettings, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QAction, QColor, QDesktopServices, QFont, QKeySequence, QPainter, QPalette, QPen
from PySide6.QtWidgets import (
    QAbstractItemView, QAbstractSpinBox, QApplication, QButtonGroup, QCheckBox, QComboBox, QDialog, QDialogButtonBox,
    QDoubleSpinBox, QFileDialog, QFormLayout, QFrame, QGraphicsOpacityEffect, QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox, QPushButton, QRadioButton, QScrollArea, QSizePolicy,
    QHeaderView, QSpinBox, QSplitter, QStackedWidget, QStyledItemDelegate, QTabWidget, QTableWidget, QTableWidgetItem, QTextBrowser,
    QVBoxLayout, QWidget,
)

PROGRAM = f"{APP_NAME} {APP_VERSION}"
STEPS = ["시작", "① 학교 정보", "② 편제표·과목", "③ 이동수업(학기별)", "④ 교양·진로 배정", "⑤ 현재 시수", "⑥ 정원 조정", "⑦ 엑셀 보고서"]
# 색: 한 가지 색의 4단계(P0 가장 밝음 → P3 가장 진함). 가장 밝은 P0이 바탕.
#  규칙 — 맞닿는 면은 한 단계까지만 차이. 두 단계 이상이면 사이에 한 단계 띠(테두리·그라데이션)를 넣어 완충.
#  그래프·강조 버튼은 가운데가 진하고 바깥으로 갈수록 밝게(바깥 끝은 P1 이하라 바탕과 바로 맞닿아도 됨).
SETTINGS_ORG, SETTINGS_APP = "Mandu", "JeongwonSisu"


def _dark_pref():
    """보기 > 다크 모드(설정에 저장, 다음 실행부터 적용)"""
    try:
        return QSettings(SETTINGS_ORG, SETTINGS_APP).value("dark_mode", False, type=bool)
    except Exception:
        return False


DARK = _dark_pref()
if not DARK:
    # 눈이 편한 회색·파랑 색 세트
    P0 = "#F7F8FA"                         # 전체 배경
    P1 = "#E7F0FF"                         # 연한 포인트 배경(입력 칸·선택·마우스 올림)
    P2 = "#F1F3F5"                         # 사이드바·표 머리글·합계 줄
    P3 = "#AFC4E8"                         # 그래프 막대
    K1 = "#F4F6F8"                         # 표 교차행
    K2 = "#4C6EF5"                         # 메인 포인트(교양·진로 몫 막대)
    K3 = "#C75B5B"                         # 감소/오류 · 19시간 넘음
    K4 = "#AEB4BC"                         # 강한 테두리(버튼·입력 칸)
    INK = "#343A40"                        # 본문 글자
    TITLE = "#4C6EF5"                      # 제목·강조(메인 포인트)
    SUB = "#6C757D"                        # 보조 글자
    WHITE = "#FFFFFF"                      # 패널·표 바탕
    DISABLED = "#ADB5BD"
    LINE_SOFT = "#D7DBE0"                  # 일반 테두리·표 선
    ALT = K1
    SIDEBAR = P2
    HOT_BG = "#FFF3BF"                     # 경고 배경
    GOOD = "#4F7D64"                       # 증가/정상
    HL_SHOW = {}                           # 형광펜 색 그대로
else:
    # 다크 모드: 같은 구조(바탕 4단계·음영·글자 3색), 어두운 바탕에 밝은 글자. 맞닿는 면 한 단계 규칙은 그대로
    P0, P1, P2, P3 = "#1D1A22", "#26222D", "#332C3B", "#C77A90"
    K1, K2, K3, K4 = "#3A3140", "#D89C70", "#F0778F", "#6E6479"
    INK = "#E8E2EF"
    TITLE = "#CDB8F2"
    SUB = "#A89FB6"
    WHITE = "#221F28"
    DISABLED = "#5E566A"
    LINE_SOFT = "#3A3442"
    ALT = "#24212A"
    SIDEBAR = "#1A1820"
    HOT_BG = "#4A4020"
    GOOD = "#7FB894"
    HL_SHOW = {"#FFF59D": "#6A5E1C", "#DDF5C8": "#2E5530"}     # 형광펜: 어두운 바탕에서 보이는 색
BAR_N, BAR_L, BAR_H = P3, K2, K3     # 그래프 단색: 평균 시수 / 교양·진로 몫 / 19시간 넘음
SHADE = [(0.0, K3), (0.17, K2), (0.33, K1), (0.5, P3), (0.67, K1), (0.83, K2), (1.0, K3)]   # 막대 단면(가운데 분홍)
SHADE_LIB = [(0.0, K2), (0.5, K1), (1.0, K2)]                                               # 교양·진로 몫(분홍 심 없이 옅게)
WARN = K3                                  # 경고/초과 글자
EXCL = f"<b style='color:{TITLE}'>진로전담·수석 제외</b>"     # 전체 교사 수 표시의 강조(굵게)
LINE = LINE_SOFT                           # 일반 테두리·표 선
STRONG = K4                                # 강한 테두리(버튼·입력 칸)
BG = P0
MINT, PINK, PURPLE = P1, P2, P3            # (앞 판 이름 호환)
SKY, LAV, CREAM = P1, P2, P1
BLUE = P3
TAG = [P1, P2] * 4                         # 교과 이름 칸: 연한 포인트 / 사이드바 색 번갈아
TAG_NEXT = [None, None] * 4                # 교과 이름 옆 칸은 흰 바탕
TAG_DOT = [P3] * 8
PASTEL = [WHITE] * 8
DEEP = [P0] * 8
ACCENT = [INK] * 8
COL = {"window": P0, "input": P1, "gray": ALT, "special": ALT, "lib": ALT,
       "career": P1, "total": P2, "ok": GOOD, "warn": K3, "bad": K3, "head": P2}
BAR = {"s1": P3, "s2": P3, "lib": P2, "hot": P3, "low": P3}


def hgrad(edge=P1, mid=P3):
    """가로 그라데이션: 가운데 진하고 양끝 밝게"""
    return f"qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 {edge},stop:0.5 {mid},stop:1 {edge})"


def vgrad(edge=P1, mid=P3):
    return f"qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 {edge},stop:0.5 {mid},stop:1 {edge})"


def rgrad(center=P3, mid=P2, edge=P1):
    """방사형: 가운데 진하고 가장자리는 한 단계 밝게(바탕과 바로 맞닿아도 됨)"""
    return (f"qradialgradient(cx:0.5,cy:0.5,radius:0.75,fx:0.5,fy:0.5,"
            f"stop:0 {center},stop:0.55 {mid},stop:1 {edge})")


SPRING = hgrad()
RAINBOW_CSS = LINE
BTN_CSS = BLUE

QUOTES = [
    "나는 숫자와 절차를 확인했다. 상대의 불쾌감까지 내가 해결해야 할 의무는 없다.",
    "자신이 서운하다는 이유로 남에게 상처를 주는 사람의 말까지 내 마음에 담아둘 필요는 없다.",
    "이 일을 하며 나에게 보내준 수많은 동료들의 호의를 기억하자.",
    "다수의 선의를 잊고, 소수의 악의에 흔들리지 말자.",
]
# 잘 보이게 따로 내거는 문구(카드·경고 배너·보고서)
FEATURED = ("숫자가 너무 나를 아프게 하면, 편제표를 수정하자.",
            "여러 과목이 공유하는 학점이 많을수록 숫자는 나를 덜 괴롭힌다.")
QUOTES.append(" ".join(FEATURED))
CHEERS = QUOTES
SUCCESS = ["잘 마쳤습니다.", "수고하셨습니다.", "완료했습니다."]



def build_help():
    """화면 설명(ⓘ) — 학교 기준(판정 범위 등)이 바뀌면 다시 만듦"""
    return {
        0: "새 작업은 [새 작업 시작]으로 시작합니다.\n\n순서: ① 학교 정보(학교·학급 수·교사 수, 기존 자료 불러오기) → ② 편제표 읽기·과목 확인 → ③ 이동수업(학기별 선택 인원) → ④ 교양·진로 배정 → ⑤ 현재 시수 → ⑥ 정원 조정 → ⑦ 엑셀 보고서",
        1: "· 학교 이름·학년도(편제표 학년도)·학년별 학급 수(그 한 해만)를 넣습니다. 분반 기준 인원은 ③ 이동수업에서 학년·학기별로 정합니다.\n"
           "· 교과(사회·과학은 세부 과목)별로 정교사와 정원외 기간제 교사 수를 따로 넣습니다. 교사 수 = 정교사 + 정원외 기간제 + 0.5 × (1학기 기간제 + 2학기 기간제)이고, 학기 평균 시수는 그 학기 교사 수(학기 기간제는 그 학기에 1명)로 나눕니다. 기간제 수는 정수(0.5를 넣으면 오류 안내). 진로전담·수석교사는 있으면 1 이상(평균에서 제외).\n"
           "· [기존 자료 불러오기]: 작년 작업 파일(.sisu)이나 예전 시수 계산 엑셀에서 학급 수·교사 수를 가져옵니다(엑셀은 머리글에 '교사'가 있는 표를 찾아 '국어과'·'일사'·'물리' 같은 이름을 담당으로 맞춤. 같은 표에 '기간제' 열이 있으면 함께 가져옴).\n"
           "· 보건·영양·상담·사서·교장·교감·특수학급(도움반) 등 시수로 정원을 계산하지 않는 교원은 넣지 않습니다.",
        2: "· [편제표 읽기]: 전학년 시트 고르기 → 열 확인(학급 수도 보임) → 읽기. 학교 정보와 이미 넣은 값은 그대로 둡니다.\n"
           "· 진로(창체): 학년·학기마다 '진로(창체 학점)' 행을 자동으로 넣습니다(★). 학점·사용 여부는 ① 학교 정보의 '학교 기준'에서 정합니다. ④에서 교과에 나눕니다.\n"
           "· 학급당 학점 칩: 학교 지정 + 선택군 이수 학점 + 진로(창체) 자동 행 학점을 학년·학기별로 보여 줍니다(참고용, 기준과 비교하지 않음).\n"
           "· 학년·교과로 걸러 보며 학점·반수 산출·담당·포함을 고칩니다. '과목별' 보기는 편제표 모양입니다.",
        3: "학년·학기 탭마다 분반 기준 인원과 선택과목 인원을 넣습니다.\n\n· 탭 위 '분반 기준 인원'은 그 학년·학기에만 적용됩니다.\n"
           "· [엑셀 양식 내려받기] → 선택 인원·분반 수(시트 맨 위 분반 기준 인원도) 채우기 → [엑셀 양식 읽기]\n"
           "· 분반기준 반수 = 선택 인원 ÷ 분반 기준 인원(올림). 분반 수를 비우면 분반기준 반수로 계산합니다.\n"
           "· 선택 인원을 모르면(사전 시뮬레이션 등) 비워 두고 분반 수만 넣어도 됩니다 — 그 과목은 분반 수가 그대로 기준 반수가 됩니다.\n"
           "· 탭 위 비교 줄: 지금 반 수를 '1인 선택과목 수 × 학급 수'(이동수업으로 반을 늘리지 않을 때의 반 수)와 비교하고, 둘이 같아지는 분반 기준 인원을 보여 줍니다(선택군별로도). [○명 적용]을 누르면 그 인원으로 바꿉니다. 1인 선택과목 수는 편제표의 선택군 이수 학점 ÷ 과목 학점입니다.",
        4: "· 교양 과목(논술·진로와 직업 등)과 진로(창체 학점)는 진로전담·수석교사를 빼고 교과에 나눕니다.\n"
           "· [자동 배정]은 '추천 배정'입니다: 학점이 큰 과목부터 한 반씩, 받은 뒤의 1·2학기 평균 시수(선택 인원 기준과 실제 운영 시수 중 많은 쪽으로 계산)가 가장 작은 교과에 줍니다 — 1·2학기 평균이 이미 높은 교과는 한 학기가 가벼워도 받지 않습니다. 그다음 자동으로 준 반을 옮기거나 서로 바꿔 더 고르게 다듬습니다(가장 좋은 답을 보장하지는 않으니 확인 후 [직접 고치기]). 사회·과학은 교과 계로 비교하고 받은 반은 교과 공통 줄(사회(공통)·과학(공통))에 넣습니다(세부 과목에 보내지 않음). 기본은 모두 비우고 처음부터 다시 나누기, 직접 고친 과목만 남기고 나눌 수도 있습니다. 배정에서 뺄 교과를 고를 수 있습니다.\n"
           "· [전체 비우기]: 교양·진로 배정을 모두 비움 / [고른 과목 비우기]: 고른 줄만.\n"
           "· [직접 고치기]: 교과별 반수를 직접 정합니다.\n"
           "· 과목 시수 나누기: 한 교과 과목을 수석·진로전담·다른 교과 교사가 주당 몇 시간씩 나눠 맡을지 담당마다 적습니다(여러 명 동시에, 나머지는 원래 교과에 남음).\n"
           "· 교양·진로 [직접 고치기]에서는 진로전담·수석교사도 반을 맡게 할 수 있습니다(자동 배정에서는 빠짐).",
        5: "편제표 학년도 결과입니다(실제 운영 기준). 1학기·2학기를 따로 보여 줍니다.\n\n"
           f"· 막대: 왼쪽 = 1학기, 오른쪽 = 2학기 평균 시수. {LOW}~{HIGH}시간 범위만 그리고, 가운데 = {LOW}시간, 양끝 = {HIGH}시간(옅은 세로선 = 1시간 눈금). 하늘색 = 평균 시수, 파랑 = 그중 교양·진로 몫, {HIGH}시간이 넘으면 빨간 막대가 칸 끝까지 닿고 깜빡입니다. {LOW}시간 미만은 가운데 빈 점.\n"
           "· [교과별 세부 시수] 탭: 교과를 고르면 학년·학기별 과목 수·시수를 세부 교과(사회·과학)·공통 과목·교양·진로(창체)·나눠 받은 시수로 나눠 보고, 아래에 과목 목록을 보여 줍니다(학년으로 거르면 합계도 그 학년만). 과목 수는 서로 다른 과목 수(나눠 맡아도 1과목). 화면이 좁으면 [보기]에서 요약만·목록만을 고르세요.\n"
           "· 세부 교과(물리 등) 평균 시수 = 그 세부 과목 시수 ÷ 세부 교사 수. 통합사회·통합과학 같은 교과 공통 시수는 세부에 나누지 않고 '교과 계'에서만 계산합니다. 합계는 진로전담·수석교사 제외.",
        6: "교과별 정교사·정원외 기간제를 각각 − / + 로 바꾸며 1학기·2학기 평균 시수가 어떻게 바뀌는지 바로 봅니다.\n\n"
           "· 정교사는 증감(−/+)으로, 기간제·1학기 기간제·2학기 기간제는 그 안의 인원 그대로 넣습니다(처음 값 = ① 학교 정보). 조정 후 인원 = 정교사 + 정교사 증감 + 기간제 + 0.5 × 학기 기간제. 칸에 마우스를 올리면 정교사·기간제 수가 보입니다.\n"
           "· 학기마다 교과 시수 · 교양 시수(합계)와 평균(교과 ÷ 조정 후 인원)을 보여 주고, 두 학기 평균은 교과만 · 교양 포함 두 가지입니다. 칸 제목에 마우스를 올리면 설명이 나옵니다.\n"
           "· 증감을 넣으면 ④에서 '자동'으로 나눈 교양·진로를 조정 후 인원으로 다시 나눕니다(④와 같은 규칙). ④에서 직접 고친 과목·진로전담/수석 몫·비워 둔 과목은 그대로 따릅니다. ④ 화면의 '자동' 배정도 이 조정 후 인원 기준으로 함께 바뀝니다. 다른 단계에서 바꾼 내용은 이 화면으로 오면 바로 반영(F5 = 다시 계산).\n"
           "· 형광펜: 칸을 고르고 노랑·연두를 누르면 칠해집니다(지우개·모두 지우기). 이 화면에만 보이고 엑셀에는 나가지 않습니다(작업 파일에는 저장).\n"
           "· 시수: 실제 운영(이동수업 반수) 또는 분반기준.\n"
           f"· 막대는 {LOW}~{HIGH}시간 범위, {HIGH}시간이 넘으면 칸 끝까지 닿는 막대가 깜빡입니다.",
        7: "통계 위주의 엑셀 보고서를 만듭니다: 요약 · 교과별 시수(학기별) · 교과별 세부 · 정원 조정(증감 입력) · 과목별 시수 · 교양·진로 배정 · 점검 · 도움말.\n"
           "엑셀에서 정교사·기간제 수와 정원 조정 칸을 바꾸면 교사 수·평균 시수가 다시 계산됩니다(교양·진로 재배정은 프로그램에서 고친 뒤 다시 만들어야 반영).",
    }


HELP = build_help()


class NoWheelFilter(QObject):
    """마우스만 올려 휠을 굴릴 때 숫자·선택 칸 값이 바뀌지 않게 — 휠은 표(화면) 스크롤로 넘긴다"""

    def eventFilter(self, obj, ev):
        if ev.type() == QEvent.Wheel and isinstance(obj, (QAbstractSpinBox, QComboBox)):
            p = obj.parent()
            while p is not None and not isinstance(p, (QAbstractItemView, QScrollArea)):
                p = p.parent()
            if p is not None:
                target = p.viewport() if hasattr(p, "viewport") else p
                QApplication.sendEvent(target, ev)
            return True
        return False


def _arrow_png(up=False):
    """콤보·숫자 상자 화살표(검정 꺾쇠) 그림을 임시 폴더에 만들어 경로를 돌려줌"""
    try:
        import tempfile
        from PySide6.QtGui import QPixmap, QPolygonF
        from PySide6.QtCore import QPointF
        pm = QPixmap(18, 12)
        pm.fill(Qt.transparent)
        pa = QPainter(pm)
        pa.setRenderHint(QPainter.Antialiasing)
        pa.setPen(QPen(QColor(SUB if DARK else K4), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        pts = [QPointF(3, 9), QPointF(9, 3), QPointF(15, 9)] if up else [QPointF(3, 3), QPointF(9, 9), QPointF(15, 3)]
        pa.drawPolyline(QPolygonF(pts))
        pa.end()
        path = os.path.join(tempfile.gettempdir(), ("sisu_arrow_up" if up else "sisu_arrow") + ("_dark" if DARK else "") + ".png")
        pm.save(path, "PNG")
        return path.replace("\\", "/")
    except Exception:
        return ""


def configure_application(app):
    app.setStyle("Fusion")
    try:
        from PySide6.QtCore import QLibraryInfo, QTranslator
        tr = QTranslator(app)
        if tr.load("qtbase_ko", QLibraryInfo.path(QLibraryInfo.TranslationsPath)):
            app.installTranslator(tr)
            app._ko_translator = tr
    except Exception:
        pass
    app._nowheel = NoWheelFilter(app)
    app.installEventFilter(app._nowheel)
    pal = QPalette()
    for role, color in [(QPalette.Window, COL["window"]), (QPalette.WindowText, INK), (QPalette.Base, WHITE),
                        (QPalette.AlternateBase, P0), (QPalette.Text, INK), (QPalette.Button, WHITE),
                        (QPalette.ButtonText, INK), (QPalette.Highlight, P0), (QPalette.HighlightedText, INK),
                        (QPalette.ToolTipBase, WHITE), (QPalette.ToolTipText, INK)]:
        pal.setColor(role, QColor(color))
    app.setPalette(pal)
    f = QFont()
    f.setFamilies(["맑은 고딕", "Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans CJK KR", "Noto Sans KR", "NanumGothic"])
    f.setPointSize(12)
    app.setFont(f)
    arrow = _arrow_png()
    arrow_up = _arrow_png(up=True)
    app.setStyleSheet(
        f"QMainWindow{{background:{COL['window']};}} QWidget{{color:{INK};}}"
        f"QPushButton{{padding:4px 11px;border:1px solid {STRONG};border-radius:6px;background:{WHITE};}}"
        f"QPushButton:hover{{background:{P1};}} QPushButton:pressed{{background:{P1};border-color:{TITLE};}} QPushButton:disabled{{color:{DISABLED};}}"
        f"QPushButton[primary=\"true\"]{{color:{WHITE if not DARK else P0};font-weight:normal;padding:4px 13px;border:1px solid {TITLE};border-radius:6px;background:{TITLE};}}"
        f"QPushButton[primary=\"true\"]:hover{{background:{TITLE};border-color:{INK};}} QPushButton[primary=\"true\"]:pressed{{background:{INK};}}"
        f"QLineEdit,QSpinBox,QDoubleSpinBox,QComboBox{{padding:2px 6px;min-height:26px;border:1px solid {STRONG};border-radius:6px;background:{WHITE};}}"
        f"QLineEdit:focus,QSpinBox:focus,QDoubleSpinBox:focus,QComboBox:focus{{border:2px solid {TITLE};}}"
        "QComboBox::drop-down{border:0;width:18px;subcontrol-origin:padding;subcontrol-position:center right;}"
        + (f"QComboBox::down-arrow{{image:url({arrow});width:9px;height:6px;}}" if arrow else "")
        + "QAbstractSpinBox::up-button{subcontrol-origin:border;subcontrol-position:top right;width:16px;border:0;background:transparent;}"
        + "QAbstractSpinBox::down-button{subcontrol-origin:border;subcontrol-position:bottom right;width:16px;border:0;background:transparent;}"
        + (f"QAbstractSpinBox::up-arrow{{image:url({arrow_up});width:8px;height:5px;}}"
           f"QAbstractSpinBox::down-arrow{{image:url({arrow});width:8px;height:5px;}}" if arrow else "") +
        f"QTableView{{background:{WHITE};alternate-background-color:{ALT};selection-background-color:{P1};selection-color:{INK};"
        f"gridline-color:{LINE};border:1px solid {LINE};border-radius:8px;}}"
        f"QTableCornerButton::section{{background:{P2};border:0;border-bottom:1px solid {LINE};border-right:1px solid {LINE};}}"
        f"QGroupBox{{border:1px solid {LINE};border-radius:10px;margin-top:12px;padding-top:8px;background:{WHITE};}}"
        f"QGroupBox::title{{subcontrol-origin:margin;left:10px;padding:0 4px;font-weight:normal;color:{TITLE};}}"
        f"QHeaderView::section{{background:{P2};border:0;border-bottom:1px solid {STRONG};border-right:1px solid {LINE};padding:4px;font-weight:normal;color:{INK};}}"
        f"QTabWidget::pane{{border:1px solid {LINE};border-radius:8px;background:{WHITE};top:-1px;}}"
        f"QTabBar::tab{{padding:4px 14px;background:transparent;color:{SUB};border:1px solid transparent;margin:0;}}"
        "QTabBar::tab:first{border-top-left-radius:7px;border-bottom-left-radius:7px;}"
        "QTabBar::tab:last{border-top-right-radius:7px;border-bottom-right-radius:7px;}"
        f"QTabBar::tab:selected{{background:{WHITE};color:{TITLE};font-weight:normal;border:1px solid {LINE};border-radius:7px;}}"
        f"QTabBar::tab:hover:!selected{{background:{P1};}}"
        f"QScrollBar:vertical{{background:transparent;width:10px;}} QScrollBar::handle:vertical{{background:{STRONG};border-radius:4px;min-height:24px;}}"
        "QScrollBar::add-line,QScrollBar::sub-line{height:0;width:0;}"
        f"QScrollBar:horizontal{{background:transparent;height:10px;}} QScrollBar::handle:horizontal{{background:{STRONG};border-radius:4px;min-width:24px;}}"
        f"QMenuBar{{background:{COL['window']};}} QToolTip{{background:{WHITE};border:1px solid {LINE};padding:4px;}}"
    )


def button(text_, fn=None, primary=False, tip=""):
    b = QPushButton(text_)
    if fn:
        b.clicked.connect(lambda checked=False: fn())
    if primary:
        b.setProperty("primary", True)
    if tip:
        b.setToolTip(tip)
    return b


def note(text_, color=SUB, bg=None):
    lab = QLabel(text_)
    lab.setWordWrap(True)
    st = f"color:{color};"
    if bg:
        st += f"background:{bg};padding:5px;border-radius:6px;"
    lab.setStyleSheet(st)
    return lab


def item(v, editable=False, align=Qt.AlignCenter, bg=None, fg=None, bold=False, tip="", data=None):
    it = QTableWidgetItem("" if v is None else (fmt(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v)))
    it.setTextAlignment(int(align | Qt.AlignVCenter))
    if not editable:
        it.setFlags(it.flags() & ~Qt.ItemIsEditable)
    if bg:
        it.setBackground(QColor(bg))
    elif editable:
        it.setBackground(QColor(COL["input"]))
    if fg:
        it.setForeground(QColor(fg))
    # (굵은 글씨는 쓰지 않음 — bold 인자는 호환용)
    if tip:
        it.setToolTip(tip)
    if data is not None:
        it.setData(Qt.UserRole, data)
    return it


def band_tip():
    return (f"막대: 왼쪽 1학기 · 오른쪽 2학기, 가운데 {LOW}시간 → 양끝 {HIGH}시간(눈금 1시간)\n"
            f"하늘색 = 평균 시수(사회·과학 세부 과목은 초록) · 파랑 = 그중 교양·진로 몫 · 빨강 = {HIGH}시간 넘음 · ○ = {LOW}시간 미만")


BAND_TIP = band_tip()


def head_tips(t, tips):
    """표 머리글에 마우스를 올리면 뜨는 설명"""
    for c, tx in tips.items():
        h = t.horizontalHeaderItem(c)
        if h is not None:
            h.setToolTip(tx)


def setup_table(t, headers, stretch_last=False):
    t.setColumnCount(len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.verticalHeader().setVisible(False)
    t.setAlternatingRowColors(True)
    t.setSelectionBehavior(QAbstractItemView.SelectRows)
    t.horizontalHeader().setStretchLastSection(stretch_last)
    t.setWordWrap(False)
    t.verticalHeader().setDefaultSectionSize(30)
    t.horizontalHeader().setMinimumSectionSize(36)
    return t


def fit_label(lab):
    """줄바꿈 글상자 높이를 글 길이에 맞춤(경고 띠 둘째 줄이 잘리지 않게)"""
    w = max(300, lab.width() if lab.width() > 50 else (lab.parentWidget().width() if lab.parentWidget() else 900) - 20)
    from PySide6.QtGui import QTextDocument
    doc = QTextDocument()
    doc.setDefaultFont(lab.font())
    doc.setHtml(lab.text().replace("\n", "<br>"))
    doc.setTextWidth(max(100, w - 30))                # 안쪽 여백·테두리 빼고
    lab.setMinimumHeight(int(doc.size().height()) + 18)


def fit_height(t, extra=6, max_h=None):
    h = max(t.horizontalHeader().height(), t.horizontalHeader().sizeHint().height()) + t.verticalHeader().length() + extra
    h = max(h, 60)
    if max_h:
        h = min(h, max_h)
    t.setFixedHeight(h)


def parse_cell(txt, allow_float=False):
    t = text(txt).replace(",", "")
    if t == "":
        return None
    v = num(t)
    if v is None or v < 0:                       # 인원·반수·학점은 0 이상만
        raise ValueError(t)
    if not allow_float and abs(v - round(v)) > 1e-9:
        raise ValueError(t)                      # 사람 수·반 수는 정수만
    return v if allow_float else int(round(v))


def dept_next(project, dept):
    """교과 이름 칸(P2) 옆 칸은 P1로 완충, 이름 칸이 P1이면 옆 칸은 흰색"""
    names = [d for d, _ in project.depts()]
    i = names.index(dept) if dept in names else 0
    return TAG_NEXT[i % 8]


def dept_color(project, dept, deep=False):
    names = [d for d, _ in project.depts()]
    i = names.index(dept) if dept in names else 0
    return TAG[i % 8]


def sem_color(g, s):
    return None


def change_bg(ch, base=None):
    if ch is not None and ch >= 0.05:
        return base
    if ch is not None and ch <= -0.05:
        return base
    return base


def change_text(ch):
    if ch is None:
        return ""
    return "0.0" if abs(ch) < 0.05 else f"{ch:+.1f}"


def judge(s1, s2):
    vals = [v for v in (s1, s2) if v is not None]
    if not vals:
        return "", None
    if max(vals) > HIGH:
        return f"⚠ {HIGH} 넘음", COL["bad"]
    if min(vals) < LOW:
        return f"{LOW} 미만", SUB
    return "적정", COL["ok"]


def per_bg(v):
    if v is None:
        return None
    if v > HIGH:
        return None
    if v < LOW:
        return None
    return None


# ------------------------------------------------------------
# 양쪽 막대: 왼쪽 1학기 · 오른쪽 2학기 — 14~19시간 범위, 19 넘으면 깜빡임
# ------------------------------------------------------------
BAND_ROLE = Qt.UserRole + 5


class BandDelegate(QStyledItemDelegate):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.phase = 0.0

    def paint(self, painter, option, index):
        """양쪽 막대: 가운데 = 14시간, 양끝 = 19시간. 그라데이션 없이 단색 3개로 영역만 구분.
        평균 시수 = 분홍, 그중 교양·진로 몫 = 살구, 19시간 넘음 = 오류 강조색(칸 끝까지, 깜빡임), 14시간 미만 = 가운데 빈 점"""
        d = index.data(BAND_ROLE)
        if not d:
            return super().paint(painter, option, index)
        painter.save()
        bgb = index.data(Qt.BackgroundRole)
        if bgb is not None:
            painter.fillRect(option.rect, bgb)
        painter.setRenderHint(QPainter.Antialiasing)
        r = option.rect.adjusted(4, 3, -4, -3)
        cx = r.center().x()
        half = r.width() / 2 - 2
        y, h = r.top() + 1, r.height() - 2
        ym = y + h / 2
        th = max(6.0, h * 0.58)                         # 막대 두께
        # 눈금: 15·16·17·18시간 옅은 세로선, 가운데(14) 진한 선
        painter.setPen(QPen(QColor(P2), 1))
        for k in range(1, HIGH - LOW):
            for side in (-1, 1):
                x = cx + side * half * k / (HIGH - LOW)
                painter.drawLine(int(x), int(y + 2), int(x), int(y + h - 2))
        painter.setPen(QPen(QColor(LINE), 1))
        painter.drawLine(int(cx), int(r.top()), int(cx), int(r.bottom()))
        f = painter.font()
        f.setBold(False)
        f.setPointSizeF(10.5)
        painter.setFont(f)
        for side, key, lkey in ((-1, "s1", "l1"), (1, "s2", "l2")):
            v = d.get(key)
            if v is None:
                continue
            lib = d.get(lkey) or 0

            def length(x):
                return max(0.0, min(1.0, (x - LOW) / (HIGH - LOW))) * half
            L = length(v)
            base = length(v - lib)
            hot = v > HIGH + 1e-9
            txt = ("⚠ " if hot else "") + fmt(round(v, 1))
            painter.setPen(Qt.NoPen)
            if hot:
                c = QColor(BAR_H)
                c.setAlphaF(0.8 + 0.2 * self.phase)
                painter.setBrush(c)
                painter.drawRect(QRectF(cx, ym - th / 2, side * half, th).normalized())
                painter.setPen(QColor("#FFFFFF"))
                tr = QRectF(cx + (4 if side > 0 else -half), y, half - 4, h)
                painter.drawText(tr, int((Qt.AlignLeft if side > 0 else Qt.AlignRight) | Qt.AlignVCenter), txt)
                continue
            bar_n = d.get("color") or BAR_N
            if v < LOW:
                painter.setPen(QPen(QColor(bar_n), 1.5))
                painter.setBrush(Qt.NoBrush)
                capx = cx + side * 6
                painter.drawEllipse(QRectF(capx - 3.5, ym - 3.5, 7, 7))
                endx = capx + side * 4
            else:
                if base > 0:
                    painter.setBrush(QColor(bar_n))
                    painter.drawRect(QRectF(cx, ym - th / 2, side * base, th).normalized())
                if L > base:
                    painter.setBrush(QColor(BAR_L))
                    painter.drawRect(QRectF(cx + side * base, ym - th / 2, side * (L - base), th).normalized())
                endx = cx + side * L
            painter.setPen(QColor(INK))
            tw = 36
            room = half - abs(endx - cx)
            if room >= tw + 4:          # 막대 끝 바깥에 숫자
                tr = QRectF(endx - 4 - tw, y, tw, h) if side < 0 else QRectF(endx + 4, y, tw, h)
                al = Qt.AlignRight if side < 0 else Qt.AlignLeft
            else:                       # 자리가 없으면 막대 안쪽 끝에
                tr = QRectF(endx + 2, y, tw, h) if side < 0 else QRectF(endx - 2 - tw, y, tw, h)
                al = Qt.AlignLeft if side < 0 else Qt.AlignRight
            painter.drawText(tr, int(al | Qt.AlignVCenter), txt)
        painter.restore()


def band_data(per, lib_per, basis):
    if not per:
        return None
    return {"s1": per[basis][0], "s2": per[basis][1],
            "l1": (lib_per or {}).get(basis, [0, 0])[0], "l2": (lib_per or {}).get(basis, [0, 0])[1]}


BAR_DETAIL = "#4D7C64"      # 사회·과학 세부 과목(물리·화학 등) 막대 — 교과 계와 구분


def band_item(per, lib_per, basis, color=None):
    it = item("")
    d = band_data(per, lib_per, basis)
    if d:
        if color:
            d["color"] = color
        it.setData(BAND_ROLE, d)
        it.setToolTip(f"1학기 {fmt(round(d['s1'], 1))} (교양·진로 {fmt(round(d['l1'], 1))}) · 2학기 {fmt(round(d['s2'], 1))} (교양·진로 {fmt(round(d['l2'], 1))})")
    return it


class Blinker:
    """19 넘는 칸·경고 띠 깜빡임"""

    def __init__(self, page, table, banner, band_col=None):
        self.table, self.banner, self.delegate = table, banner, BandDelegate(table)
        table.setItemDelegateForColumn(table.columnCount() - 1 if band_col is None else band_col, self.delegate)
        self.timer = QTimer(page)
        self.timer.setInterval(120)
        self.t = 0
        self.timer.timeout.connect(self.tick)
        self.timer.start()
        self.hot = False

    def tick(self):
        if not self.hot or not self.table.isVisible():
            return
        import math as _m
        self.t += 1
        self.delegate.phase = 0.5 + 0.5 * _m.sin(self.t / 2.0)
        self.table.viewport().update()
        if self.banner is not None:
            self.banner.setStyleSheet(f"background:{HOT_BG};color:{WARN};border:1px solid rgba(0,0,0,{0.25 + 0.75 * self.delegate.phase:.2f});"
                                      f"border-left:2px solid {LINE};border-radius:8px;padding:6px 10px;font-weight:normal;")


def band_legend():
    def sw(c, t):
        return f"<span style='background-color:{c};font-size:10pt'>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>&nbsp;{t}"
    lab = QLabel(f"{sw(BAR_N, '평균 시수')} &nbsp;&nbsp; {sw(BAR_L, '그중 교양·진로 몫')} &nbsp;&nbsp; {sw(BAR_H, f'{HIGH}시간 넘음')} &nbsp;&nbsp; "
                 f"<span style='color:{BAR_N}'>○</span> {LOW}시간 미만 &nbsp;&nbsp; "
                 f"<span style='color:{SUB}'>왼쪽 1학기 · 오른쪽 2학기 · 가운데 {LOW}시간 → 끝 {HIGH}시간(눈금 1시간)</span>")
    lab.setStyleSheet(f"color:{SUB};")
    return lab


# ============================================================
# 공통
# ============================================================
class QuotePanel(QWidget):
    """왼쪽 아래 여백의 문구 — 옅은 파랑 카드, 진한 분홍 따옴표, 점 표시, 부드럽게 나타남. 누르면 다음 문구."""

    def __init__(self):
        super().__init__()
        self.items = [FEATURED] + [(q,) for q in QUOTES if q != " ".join(FEATURED)]
        self.i = -1
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("누르면 다음 문구")
        v = QVBoxLayout(self)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("quote")
        self.setStyleSheet(f"QWidget#quote{{background:{WHITE};border:1px solid {LINE};border-radius:12px;}}")
        v.setContentsMargins(12, 10, 10, 10)
        v.setSpacing(2)
        line = QFrame()
        line.setFixedSize(40, 1)
        line.setStyleSheet(f"background:{LINE};")
        v.addWidget(line)
        mark = QLabel("“")
        mark.setStyleSheet(f"font-size:26pt;font-weight:normal;color:{TITLE};margin:0;padding:0;background:transparent;")
        mark.setFixedHeight(38)
        v.addWidget(mark)
        self.text = QLabel()
        self.text.setWordWrap(True)
        self.text.setTextFormat(Qt.RichText)
        self.text.setStyleSheet("background:transparent;")
        self.text.setMinimumHeight(118)
        self.text.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        v.addWidget(self.text)
        self.dots = QLabel()
        self.dots.setTextFormat(Qt.RichText)
        self.dots.setStyleSheet("background:transparent;")
        v.addWidget(self.dots)
        self.fx = QGraphicsOpacityEffect(self.text)
        self.text.setGraphicsEffect(self.fx)
        self.anim = QPropertyAnimation(self.fx, b"opacity", self)
        self.anim.setDuration(600)
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        self.show_item(0, animate=False)

    def show_item(self, i, animate=True):
        self.i = i % len(self.items)
        lines = self.items[self.i]
        if len(lines) > 1:     # 편제표 문구: 첫 줄 굵게
            body = f"{lines[0]}<br>{lines[1]}"
        else:
            body = lines[0]
        self.text.setText(f"<div style='font-size:12pt;font-weight:normal;color:{INK};line-height:150%'>{body}</div>")
        dot = [(TITLE, 10) if k == self.i else (STRONG, 9) for k in range(len(self.items))]
        self.dots.setText("&nbsp;".join(f"<span style='color:{c};font-size:{z}pt'>●</span>" for c, z in dot))
        self.anim.stop()
        if animate and self.isVisible():
            self.anim.start()
        else:
            self.fx.setOpacity(1.0)

    def next(self):
        self.show_item(self.i + 1)

    def mousePressEvent(self, e):
        self.next()


class NavBar(QWidget):
    currentRowChanged = Signal(int)
    reselected = Signal(int)        # 지금 단계를 다시 누름 → 화면 새로 고침

    def __init__(self, steps):
        super().__init__()
        self.setObjectName("nav")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(f"QWidget#nav{{background:{SIDEBAR};}}")      # 사이드바
        v = QVBoxLayout(self)
        v.setContentsMargins(2, 4, 4, 4)
        v.setSpacing(4)
        self.btns = []
        for i, s in enumerate(steps):
            b = QPushButton(s)
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda checked=False, i=i: self.setCurrentRow(i))
            v.addWidget(b)
            self.btns.append(b)
        v.addStretch(1)
        self.quote = QuotePanel()
        v.addWidget(self.quote)
        self._cur = -1

    def _style(self):
        for i, b in enumerate(self.btns):
            on = i == self._cur
            b.setChecked(on)
            b.setStyleSheet(
                "QPushButton{text-align:left;padding:7px 10px;border:0;border-radius:7px;font-size:12.5pt;"
                + (f"background:{P1};border-left:3px solid {TITLE};padding-left:8px;" if on else "background:transparent;")
                + f"color:{INK};font-weight:normal;}}"
                f"QPushButton:hover{{background:{P1};}} QPushButton:pressed{{background:{rgrad(P2, P1, P1)};}}")

    def resizeEvent(self, e):
        """세로가 모자라면(노트북·125% 배율) 문구 카드를 숨겨 단계 버튼과 겹치지 않게"""
        need = sum(b.sizeHint().height() + 4 for b in self.btns) + self.quote.sizeHint().height() + 24
        self.quote.setVisible(self.height() >= need)
        super().resizeEvent(e)

    def currentRow(self):
        return self._cur

    def setCurrentRow(self, i):
        if i == self._cur:
            self._style()
            self.reselected.emit(i)
            return
        self._cur = i
        self._style()
        self.currentRowChanged.emit(i)


class Page(QWidget):
    def __init__(self, app, idx):
        super().__init__()
        self.app = app
        self.idx = idx
        self.v = QVBoxLayout(self)
        self.v.setContentsMargins(6, 2, 4, 2)
        self.v.setSpacing(6)

    @property
    def project(self):
        return self.app.project

    def refresh(self):
        pass

    def add_guide(self, steps, next_step=None):
        fr = QFrame()
        fr.setObjectName("guide")
        fr.setStyleSheet(f"QFrame#guide{{background:{WHITE};border:1px solid {LINE};border-radius:10px;}}")
        h = QHBoxLayout(fr)
        h.setContentsMargins(10, 3, 6, 3)
        lab = QLabel(f"<span style='font-size:14pt;font-weight:normal;color:{TITLE}'>{STEPS[self.idx]}</span>&nbsp;&nbsp;&nbsp;<span style='color:{SUB}'>" +
                     "&nbsp;&nbsp;·&nbsp;&nbsp;".join(f"{i} {t}" for i, t in zip("①②③④⑤⑥", steps)) + "</span>")
        lab.setWordWrap(True)
        h.addWidget(lab, 1)
        if next_step is not None:
            h.addWidget(button(f"다음: {STEPS[next_step]} ▶", lambda: self.app.go(next_step), primary=True))
        self.v.insertWidget(0, fr)


class ClassBar(QGroupBox):
    """학년별 학급 수(편제표 학년도 한 해만)"""
    KEYS = [("classes_now", "학급 수")]

    def __init__(self, app, keys=None, title="학급 수", project=None, compact=True):
        super().__init__(title)
        self.app = app
        self._project = project
        self.keys = [k for k in self.KEYS if keys is None or k[0] in keys]
        g = QGridLayout(self)
        g.setContentsMargins(8, 2, 8, 4)
        g.setHorizontalSpacing(6)
        g.setVerticalSpacing(0)
        self.spins = {}
        if compact:                      # 한 줄: 1학년 [ ] 2학년 [ ] 3학년 [ ]  설명(좁은 화면에서도 표 높이를 덜 차지)
            for j, (key, lab) in enumerate(self.keys):
                for gr in (1, 2, 3):
                    sp = self._spin(key)
                    sp.setToolTip(f"{gr}학년 {lab}")
                    sp.setFixedWidth(56)
                    sp.setAlignment(Qt.AlignCenter)
                    sub = QLabel(f"{gr}학년")
                    sub.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                    g.addWidget(sub, j, (gr - 1) * 2)
                    g.addWidget(sp, j, (gr - 1) * 2 + 1)
                    self.spins[(key, gr)] = sp
            self.extra = QLabel()
            self.extra.setWordWrap(True)
            self.extra.setStyleSheet(f"color:{SUB};")
            g.addWidget(self.extra, 0, 6, max(1, len(self.keys)), 1)
            g.setColumnStretch(6, 1)
            g.setHorizontalSpacing(10)
        else:
            for j, t in enumerate(["", "1학년", "2학년", "3학년"]):
                lab = QLabel(f"{t}")
                lab.setAlignment(Qt.AlignCenter)
                g.addWidget(lab, 0, j)
            for i, (key, lab) in enumerate(self.keys):
                g.addWidget(QLabel(lab), 1 + i, 0)
                for gr in (1, 2, 3):
                    sp = self._spin(key)
                    sp.setFixedWidth(64)
                    g.addWidget(sp, 1 + i, gr)
                    self.spins[(key, gr)] = sp
            self.extra = QLabel()
            self.extra.setWordWrap(True)
            self.extra.setStyleSheet(f"color:{SUB};")
            g.addWidget(self.extra, 1 + len(self.keys), 0, 1, 5)
            g.setColumnStretch(4, 1)
        self._filling = False

    def _spin(self, key):
        sp = QSpinBox()
        sp.setRange(0, 60)
        sp.setFocusPolicy(Qt.StrongFocus)
        sp.valueChanged.connect(lambda *_a, k=key: self.changed(k))
        return sp

    @property
    def project(self):
        return self._project or self.app.project

    def refresh(self):
        p = self.project
        self._filling = True
        for (key, gr), sp in self.spins.items():
            sp.setValue(int(round(float(p.settings[key].get(str(gr), 0) or 0))))
        self._filling = False
        self.update_extra()

    def update_extra(self):
        p = self.project
        txt = f"전체 학급 {p.cls_total()}개"
        tip = ""
        if p.rows:
            cc = class_credit_check(p)
            per = sorted({fmt(x["total"]) for x in cc})
            base1 = fmt(sum(p.cls_now(x["grade"]) * x["total"] for x in cc if x["sem"] == 1))
            txt += (f"  ·  학급당 주당 학점 {per[0]}" if len(per) == 1 else "  ·  학급당 주당 학점(학기마다 다름)") + f"  ·  기준 시수 {base1}시간(1학기)"
            tip = ("학급당 주당 학점(편제표 + 진로, 참고): " + " / ".join(f"{x['grade']}-{x['sem']} {fmt(x['total'])}" for x in cc)
                   + f"\n기준 시수 = 학급 수 × 학급당 학점 = {base1}시간(1학기)")
        self.extra.setText(txt)
        self.extra.setToolTip(tip)

    def changed(self, key):
        if self._filling:
            return
        p = self.project
        for (k, gr), sp in self.spins.items():
            if k == key:
                p.settings[key][str(gr)] = int(sp.value())
        self.update_extra()
        if self._project is None:
            self.app.changed()


# ============================================================
# 대화상자
# ============================================================
class SheetPickDialog(QDialog):
    def __init__(self, parent, path):
        super().__init__(parent)
        self.setWindowTitle("1/2 — 전학년 시트 고르기")
        self.resize(min(1000, parent.width() - 40), min(560, parent.height() - 60))
        self.path = path
        v = QVBoxLayout(self)
        v.addWidget(note(f"{os.path.basename(path)} — 1·2·3학년 전체 교육과정 편성표가 있는 '전학년' 시트를 고르세요(예시·작성요령이 아닌, 우리 학교 편성 시트)."))
        h = QHBoxLayout()
        self.list = QListWidget()
        self.list.setMaximumWidth(230)
        self.names = sheet_names(path)
        self.list.addItems(self.names)
        h.addWidget(self.list)
        self.preview = QTableWidget()
        self.preview.verticalHeader().setDefaultSectionSize(26)
        h.addWidget(self.preview, 1)
        v.addLayout(h, 1)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("다음: 열 확인 ▶")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)
        self.list.currentRowChanged.connect(self.show_preview)
        g = guess_all_grade_sheet(self.names)
        self.list.setCurrentRow(self.names.index(g) if g in self.names else 0)

    def show_preview(self, i):
        if i < 0:
            return
        try:
            wb = openpyxl.load_workbook(self.path, read_only=True, data_only=True)
            rows = list(wb[self.names[i]].iter_rows(max_row=40, max_col=15, values_only=True))
            wb.close()
        except Exception as exc:
            rows = [(f"미리보기 실패: {exc}",)]
        self.preview.clear()
        self.preview.setRowCount(len(rows))
        self.preview.setColumnCount(max([len(r) for r in rows] + [1]))
        for r, row in enumerate(rows):
            for c, val in enumerate(row):
                self.preview.setItem(r, c, item(one_line(val)))
        self.preview.resizeColumnsToContents()
        for c in range(self.preview.columnCount()):
            self.preview.setColumnWidth(c, min(self.preview.columnWidth(c), 150))

    def sheet(self):
        return self.names[self.list.currentRow()]


ROLE_COLORS = {"block": P2, "area": P1, "type": P0, "name": P2, "base": P0, "oper": P1,
               "g1s1": P1, "g1s2": P2, "g2s1": P1, "g2s2": P2, "g3s1": P1, "g3s2": P2,
               "open1": P1, "open2": P1}


class LayoutDialog(QDialog):
    """편제표 열의 뜻을 확인·수정하고 학급 수를 함께 본다."""

    def __init__(self, parent, project, path, sheet, layout=None):
        super().__init__(parent)
        self.project = project
        self.setWindowTitle(f"2/2 — 열 확인 · 학급 수 ({sheet})")
        self.resize(min(1300, parent.width() - 20), min(720, parent.height() - 30))
        auto, self.grid, err = detect_layout(path, sheet)
        self.lay = dict(layout or auto or {"header": 3, "start": 5})
        v = QVBoxLayout(self)
        v.addWidget(note(("자동으로 찾은 열입니다. 왼쪽 미리보기에서 색칠된 열(머리글에 역할 표시)이 맞는지 확인하고, 틀리면 오른쪽에서 열을 바꾸세요. " if auto else
                          f"<span style='color:{COL['bad']}'>머리글을 자동으로 찾지 못했습니다 — 오른쪽에서 열을 직접 지정하세요.</span> ") +
                         "학급 수도 여기서 확인·수정합니다.", bg=P0))
        sp = QSplitter(Qt.Horizontal)
        self.preview = QTableWidget()
        self.preview.verticalHeader().setDefaultSectionSize(26)
        sp.addWidget(self.preview)
        right = QWidget()
        rv = QVBoxLayout(right)
        rv.setContentsMargins(4, 0, 0, 0)
        self.cls = ClassBar(parent, ("classes_now",), "① 학급 수(편제표 학년도)", project=project, compact=False)
        self.cls.setStyleSheet(f"QGroupBox{{background:{WHITE};}}")
        self.cls.refresh()
        rv.addWidget(self.cls)
        rv.addWidget(QLabel("② 열 확인 — 각 역할이 어느 열인지"))
        form = QGridLayout()
        form.setVerticalSpacing(2)
        self.header = QSpinBox()
        self.header.setRange(1, 200)
        self.header.setValue(int(self.lay.get("header") or 3))
        self.start = QSpinBox()
        self.start.setRange(1, 300)
        self.start.setValue(int(self.lay.get("start") or 5))
        form.addWidget(QLabel("머리글 행"), 0, 0)
        form.addWidget(self.header, 0, 1)
        form.addWidget(QLabel("자료 시작 행"), 1, 0)
        form.addWidget(self.start, 1, 1)
        ncol = max([len(r) for r in self.grid] + [1])
        hr = max(0, int(self.lay.get("header") or 1) - 1)
        self.combos = {}
        for i, (key, lab, need) in enumerate(LAYOUT_ROLES):
            l = QLabel(lab + (" *" if need else ""))
            l.setStyleSheet(f"background:{ROLE_COLORS[key]};border-radius:4px;padding:1px 4px;")
            form.addWidget(l, 2 + i, 0)
            cb = QComboBox()
            cb.addItem("(없음)", 0)
            for c in range(1, ncol + 1):
                head = " / ".join(t for t in (self._cell(hr, c - 1), self._cell(hr + 1, c - 1)) if t)
                cb.addItem(f"{col_letter(c)}열  {head[:16]}", c)
            cb.setCurrentIndex(max(0, cb.findData(int(self.lay.get(key) or 0))))
            cb.setMinimumWidth(170)
            cb.setFocusPolicy(Qt.StrongFocus)
            cb.currentIndexChanged.connect(self.paint)
            form.addWidget(cb, 2 + i, 1)
            self.combos[key] = cb
        form.setColumnStretch(1, 1)
        rv.addLayout(form)
        rv.addWidget(QLabel("* 꼭 필요한 열"))
        self.msg = QLabel()
        self.msg.setWordWrap(True)
        rv.addWidget(self.msg)
        rv.addStretch(1)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(right)
        scroll.setMinimumWidth(420)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        sp.addWidget(scroll)
        sp.setSizes([820, 460])
        v.addWidget(sp, 1)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("이대로 읽기")
        bb.accepted.connect(self.try_accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)
        self.header.valueChanged.connect(self.paint)
        self.start.valueChanged.connect(self.paint)
        self.fill_preview()
        self.paint()
        if err:
            self.msg.setText(f"<span style='color:{COL['bad']}'>{err}</span><br>" + self.msg.text())

    def _cell(self, r, c):
        return self.grid[r][c] if 0 <= r < len(self.grid) and 0 <= c < len(self.grid[r]) else ""

    def fill_preview(self):
        g = self.grid
        self.preview.setRowCount(len(g))
        ncol = max([len(r) for r in g] + [1])
        self.preview.setColumnCount(ncol)
        for r, row in enumerate(g):
            for c, val in enumerate(row):
                self.preview.setItem(r, c, item(val))
        self.preview.resizeColumnsToContents()
        for c in range(ncol):
            self.preview.setColumnWidth(c, min(max(self.preview.columnWidth(c), 40), 130))

    def layout_value(self):
        lay = {"header": self.header.value(), "start": self.start.value()}
        for k, cb in self.combos.items():
            if cb.currentData():
                lay[k] = cb.currentData()
        return lay

    def paint(self, *_):
        lay = self.layout_value()
        by_col = {v: k for k, v in lay.items() if k not in ("header", "start")}
        for r in range(self.preview.rowCount()):
            for c in range(self.preview.columnCount()):
                it = self.preview.item(r, c)
                if it is None:
                    it = item("")
                    self.preview.setItem(r, c, it)
                role = by_col.get(c + 1)
                if r + 1 == lay["header"]:
                    it.setBackground(QColor(P2))
                elif r + 1 < lay["start"]:
                    it.setBackground(QColor(P0))
                else:
                    it.setBackground(QColor(ROLE_COLORS[role]) if role else QColor("white"))
        for c in range(self.preview.columnCount()):
            role = by_col.get(c + 1)
            self.preview.setHorizontalHeaderItem(c, QTableWidgetItem(f"{col_letter(c + 1)}\n{ROLE_LABEL[role]}" if role else col_letter(c + 1)))
        probs = layout_problems(lay)
        self.msg.setText("<br>".join(f"<span style='color:{COL['bad']}'>⚠ {p}</span>" for p in probs) if probs else
                         f"<span style='color:{COL['ok']}'>✔ 열 지정 완료 — 머리글 {lay['header']}행, 자료 {lay['start']}행부터</span>")

    def try_accept(self):
        probs = layout_problems(self.layout_value())
        if probs:
            QMessageBox.warning(self, "열 확인", "\n".join(probs))
            return
        self.accept()


class SchoolInfoDialog(QDialog):
    """기존 자료에서 찾은 학교 정보 미리 보기"""

    def __init__(self, parent, project, info):
        super().__init__(parent)
        self.setWindowTitle("기존 자료 불러오기 — 확인")
        self.resize(640, 560)
        v = QVBoxLayout(self)
        v.addWidget(note(f"{info['source']}에서 찾은 값입니다. 체크한 항목만 가져옵니다.", bg=P0))
        st = info.get("settings", {})
        self.c_set = QCheckBox("학교 이름·학년도·학급 수·분반 기준 등 설정")
        self.c_set.setChecked(bool(st))
        self.c_set.setEnabled(bool(st))
        v.addWidget(self.c_set)
        if st:
            cn = st.get("classes_now") or {}
            v.addWidget(note(f"학교 {st.get('school_name') or '-'} · {st.get('year')}학년도 · 학급 수 " + " / ".join(f"{g}학년 {cn.get(str(g), '-')}" for g in (1, 2, 3)), INK))
        self.c_t = QCheckBox(f"교사 수 {len(info.get('teachers', {}))}개 담당")
        self.c_t.setChecked(bool(info.get("teachers")))
        v.addWidget(self.c_t)
        t = setup_table(QTableWidget(), ["담당", "지금(합계)", "가져올 교사 수\n(합계)", "그중\n정원외 기간제"], True)
        rows = sorted(info.get("teachers", {}).items(), key=lambda kv: [b["name"] for b in project.buckets].index(kv[0]) if project.bucket(kv[0]) else 99)
        t.setRowCount(len(rows))
        for i, (n, val) in enumerate(rows):
            t.setItem(i, 0, item(n, align=Qt.AlignLeft))
            t.setItem(i, 1, item(project.teachers.get(n, 0)))
            t.setItem(i, 2, item(val, bold=True, bg=COL["input"]))
            t.setItem(i, 3, item(info.get("temps", {}).get(n, 0)))
        t.resizeColumnsToContents()
        v.addWidget(t, 1)
        if info.get("notes"):
            v.addWidget(note("<br>".join("· " + x for x in info["notes"]), COL["warn"]))
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("가져오기")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)

    def filtered(self, info):
        out = dict(info)
        if not self.c_set.isChecked():
            out["settings"] = {}
            out["buckets"] = []
        if not self.c_t.isChecked():
            out["teachers"] = {}
            out["temps"] = {}
        return out


class MoveImportDialog(QDialog):
    """(보조) 만두 반편성·이동수업 결과 파일에서 가져오기"""

    def __init__(self, parent, project, path):
        super().__init__(parent)
        self.project = project
        self.setWindowTitle("이동수업 결과 파일에서 가져오기")
        self.resize(820, 540)
        self.data = read_move_result(path)
        v = QVBoxLayout(self)
        v.addWidget(note(f"{os.path.basename(path)} — 신청 인원 → 선택 인원, 개설 강좌 수 → 실제 운영 반수"))
        if self.data.get("warn"):
            v.addWidget(note("<br>".join("⚠ " + x for x in self.data["warn"][:8]), COL["bad"]))
        f = QHBoxLayout()
        f.addWidget(QLabel("학년"))
        self.grade = QComboBox()
        self.grade.addItems(["1", "2", "3"])
        g = self.data.get("grade")
        self.grade.setCurrentText(str(g if g in (1, 2, 3) else 2))
        f.addWidget(self.grade)
        f.addWidget(QLabel("학기"))
        self.sem = QComboBox()
        sems = [s for s in self.data["sems"] if s]
        if self.data["kind"] == "mban":
            self.sem.addItems(["파일 안 모든 학기"])
            self.sem.setEnabled(False)
        else:
            self.sem.addItems(["1", "2"])
            if sems:
                self.sem.setCurrentText(str(sems[0]))
        f.addWidget(self.sem)
        self.set_actual = QCheckBox("개설 강좌 수를 실제 운영 반수로")
        self.set_actual.setChecked(True)
        f.addWidget(self.set_actual)
        f.addStretch()
        v.addLayout(f)
        self.table = setup_table(QTableWidget(), ["불러온 과목", "신청 인원", "개설 강좌", "학기", "맞춘 과목(편제표)"], True)
        v.addWidget(self.table, 1)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)
        self.grade.currentIndexChanged.connect(self.fill)
        self.sem.currentIndexChanged.connect(self.fill)
        self.fill()

    def _sem_items(self):
        if self.data["kind"] == "mban":
            return sorted((s, d) for s, d in self.data["sems"].items() if s)
        return [(int(self.sem.currentText()), list(self.data["sems"].values())[0])]

    def fill(self):
        g = int(self.grade.currentText())
        self.combos = []
        rows = []
        for s, d in self._sem_items():
            pairs, miss = match_move_result(self.project, g, s, d)
            rows += [(s, nm, n, sec, r["id"]) for r, nm, n, sec in pairs] + [(s, nm, n, sec, None) for nm, n, sec in miss]
        self.table.setRowCount(len(rows))
        for i, (s, nm, n, sec, rid) in enumerate(rows):
            self.table.setItem(i, 0, item(nm, align=Qt.AlignLeft))
            self.table.setItem(i, 1, item(n))
            self.table.setItem(i, 2, item(sec))
            self.table.setItem(i, 3, item(f"{s}학기", bg=sem_color(g, s)))
            cb = QComboBox()
            cb.addItem("넣지 않음", None)
            for r in self.project.rows:
                if r["grade"] == g and r["sem"] == s:
                    cb.addItem(f"{r['name']} ({r['dept']})", r["id"])
            if rid is not None:
                cb.setCurrentIndex(cb.findData(rid))
            self.table.setCellWidget(i, 4, cb)
            self.combos.append((cb, nm, n, sec))
        self.table.resizeColumnsToContents()

    def pairs(self):
        return [(self.project.row_by_id(cb.currentData()), nm, n, sec) for cb, nm, n, sec in self.combos if cb.currentData() is not None]


class AllocDialog(QDialog):
    """교양·진로 과목을 교과별 반수로 직접 나누기 — 직접 고칠 때는 진로전담·수석교사도 넣을 수 있음(자동 배정에서는 빠짐)"""

    def __init__(self, parent, project, row):
        super().__init__(parent)
        self.project = project
        self.row = row
        self.c = row_calc(project, row)
        _unit, cur = alloc_of(project, row["id"])
        self.setWindowTitle("교양·진로 배정 — 직접 고치기")
        v = QVBoxLayout(self)
        v.addWidget(note(f"{row['grade']}학년 {row['sem']}학기 {row['name']} · {fmt(row['credits'])}학점 × {fmt(self.c['actual'])}반 = 주당 {fmt(self.c['h_actual'])}시간<br>"
                         "교과(교사)마다 맡을 반 수를 적으세요. 직접 고칠 때는 진로전담·수석교사도 넣을 수 있습니다(자동 배정에서는 빠짐).", bg=P0))
        grid = QGridLayout()
        grid.setVerticalSpacing(3)
        self.spins = {}
        targets = [b for b in project.buckets if b["kind"] in ("normal", "common", "special")]
        for i, b in enumerate(targets):
            sp = QSpinBox()
            sp.setRange(0, 60)
            sp.setFixedWidth(60)
            sp.setFocusPolicy(Qt.StrongFocus)
            sp.setValue(int(round(float(cur.get(b["name"], 0)))))
            sp.valueChanged.connect(self.update_sum)
            tn = float(project.teachers.get(b["name"], 0) or 0)
            lab = QLabel(b["name"] + (f" ({fmt(tn)}명)" if b["kind"] == "normal" else ""))
            lab.setStyleSheet(f"background:{dept_color(project, b['dept'])};border-radius:4px;padding:1px 5px;")
            grid.addWidget(lab, i // 4, (i % 4) * 2)
            grid.addWidget(sp, i // 4, (i % 4) * 2 + 1)
            self.spins[b["name"]] = sp
        v.addLayout(grid)
        self.sum_label = QLabel()
        v.addWidget(self.sum_label)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)
        self.update_sum()

    def update_sum(self, *_):
        tot = sum(sp.value() for sp in self.spins.values())
        left = self.c["actual"] - tot
        color = COL["ok"] if left == 0 else COL["bad"]
        self.sum_label.setText(f"나눈 반 {tot} / {fmt(self.c['actual'])}반 → <b style='color:{color}'>"
                               + ("딱 맞음" if left == 0 else (f"{fmt(left)}반 남음" if left > 0 else f"{fmt(-left)}반 많음(비율로 줄여 계산)")) + "")

    def result(self):
        return {"unit": "반", "parts": {k: sp.value() for k, sp in self.spins.items() if sp.value()}, "auto": False}


class AutoAssignDialog(QDialog):
    def __init__(self, parent, project):
        super().__init__(parent)
        self.setWindowTitle("교양·진로 자동 배정")
        v = QVBoxLayout(self)
        v.addWidget(note("나누는 방법: 학점이 큰 과목부터, 한 반씩 받은 뒤의 '1·2학기 평균 시수'(학기마다 교과 시수 ÷ 그 학기 교사 수, "
                         "이미 받은 교양 포함, 두 학기 평균)가 가장 작은 교과에 줍니다. 1·2학기 평균이 이미 높은 교과는 "
                         "한 학기가 가볍더라도 다른 교과가 그 수준까지 찬 뒤에만 받습니다. 그 학기 부담은 보조로만 봅니다(아래 무게). "
                         "한 반씩 나눈 뒤에는 자동으로 준 반을 다른 교과로 옮기거나 서로 바꿔 전체가 더 고르게 되면 바꿉니다(추천 배정 — 확인 후 직접 고칠 수 있음). "
                         "사회·과학은 세부 과목이 아니라 교과 계(세부 + 공통 시수 ÷ 교과 전체 교사 수)로 비교하고, 받은 반은 교과 공통 줄(사회(공통)·과학(공통))에 넣습니다. "
                         "비교하는 시수는 교과·학기마다 선택 인원 기준(선택 인원 ÷ 분반 기준 인원, 인원이 없으면 입력한 분반 수)과 실제 운영 시수 중 많은 쪽입니다. "
                         "진로전담·수석교사와 교사 0명 교과는 넣지 않습니다. 배정에서 뺄 교과는 체크를 끄세요.<br>"
                         "※ ③에서 선택 인원이나 분반 수를 넣기 전에는 선택과목 반수가 0이라 교과 시수가 적게 잡힙니다. 넣은 뒤 다시 자동 배정하세요.", bg=P0))
        grid = QGridLayout()
        self.checks = {}
        elig = auto_assign_units(project)
        for i, u in enumerate(elig):
            cb = QCheckBox(f"{u['label']} ({fmt(u['T'])}명)")
            cb.setChecked(u["key"] not in getattr(project, "auto_excl", []))
            if len(u["members"]) > 1:
                cb.setToolTip(f"{u['key']}는 교과 계(세부 + 교과 공통 시수 ÷ 교과 전체 교사 수)로 비교하고, 받은 반은 "
                              f"{u['target'] or '세부 과목'}에 넣습니다(세부 과목 평균에는 넣지 않음).")
            grid.addWidget(cb, i // 3, i % 3)
            self.checks[u["key"]] = cb
        v.addLayout(grid)
        if not elig:
            v.addWidget(note("교사 수가 들어간 교과가 없습니다. ① 학교 정보에서 교사 수를 먼저 넣으세요.", COL["bad"]))
        bh = QHBoxLayout()
        bh.addWidget(QLabel("그 학기 부담도 볼 무게(보조)"))
        self.bal = QDoubleSpinBox()
        self.bal.setDecimals(2)
        self.bal.setRange(0, 1)
        self.bal.setSingleStep(0.05)
        self.bal.setValue(float(getattr(project, "sem_w", SEM_W)))
        self.bal.setToolTip("주 기준은 늘 1·2학기 평균 시수입니다.\n"
                            "0 = 1·2학기 평균만 보고 나눔 · 0.1 = 기본(평균이 비슷하면 그 학기가 가벼운 교과에) · 1 = 학기 부담을 평균과 같은 무게로\n"
                            "무게를 크게 하면 1·2학기 평균이 높은 교과도 가벼운 학기에 교양을 받을 수 있습니다.")
        bh.addWidget(self.bal)
        bh.addWidget(QLabel("(0 = 1·2학기 평균만 · 0.1 기본)"))
        bh.addStretch()
        v.addLayout(bh)
        self.fresh = QRadioButton("모두 비우고 처음부터 다시 나누기(직접 고친 배정·진로전담/수석 몫도 지움)")
        self.keep = QRadioButton("직접 고친 과목은 그대로 두고 나머지만 다시 나누기")
        self.fresh.setChecked(True)
        g_ = QButtonGroup(self)
        g_.addButton(self.fresh)
        g_.addButton(self.keep)
        v.addWidget(self.fresh)
        v.addWidget(self.keep)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("자동 배정")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)

    def eligible(self):
        return [n for n, cb in self.checks.items() if cb.isChecked()]


class SplitDialog(QDialog):
    """과목 시수 나누기 — 한 교과 과목의 주당 시수를 여러 교사(수석·진로전담·다른 교과)가 시간 단위로 나눠 맡기.
    담당마다 시간을 적고, 나머지는 원래 교과에 남는다."""

    def __init__(self, parent, project, rid=None):
        super().__init__(parent)
        self.project = project
        self.setWindowTitle("과목 시수 나누기 — 여러 교사가 시간 단위로 나눠 맡기")
        self.resize(960, 580)
        v = QVBoxLayout(self)
        top = QHBoxLayout()
        top.addWidget(QLabel("교과로 거르기"))
        self.dept = QComboBox()
        self.dept.addItem("(모든 교과)")
        self.dept.addItems([b["name"] for b in project.buckets if b["kind"] in ("normal", "common")])
        top.addWidget(self.dept)
        top.addWidget(QLabel("과목"))
        self.subj = QComboBox()
        self.subj.setMinimumWidth(380)
        top.addWidget(self.subj, 1)
        v.addLayout(top)
        self.head = QLabel()
        self.head.setWordWrap(True)
        v.addWidget(self.head)
        v.addWidget(note("맡을 교사(담당)마다 주당 몇 시간을 맡는지 적으세요. 수석·진로전담교사와 다른 교과 교사를 함께 넣을 수 있습니다. "
                         "적은 시간을 뺀 나머지는 원래 교과에 남습니다. 1학기·2학기 과목은 학기마다 따로 나눕니다.", bg=P0))
        box = QWidget()
        self.grid = QGridLayout(box)
        self.grid.setVerticalSpacing(3)
        self.grid.setHorizontalSpacing(8)
        sc = QScrollArea()
        sc.setWidgetResizable(True)
        sc.setWidget(box)
        v.addWidget(sc, 1)
        self.spins = {}
        order = [b for b in project.buckets if b["kind"] == "special"] + [b for b in project.buckets if b["kind"] == "normal"]
        for i, b in enumerate(order):
            n = b["name"]
            tn = float(project.teachers.get(n, 0) or 0)
            lab = QLabel(n + (" · 평균 제외" if b["kind"] == "special" else "") + f" ({fmt(tn)}명)")
            if b["kind"] == "special":
                lab.setStyleSheet(f"background:{COL['special']};border-radius:4px;padding:1px 5px;")
            if not tn:
                lab.setToolTip("교사 수가 0명입니다 — ① 학교 정보에서 넣어야 이 담당의 평균 시수가 나옵니다.")
            sp = QDoubleSpinBox()
            sp.setDecimals(1)
            sp.setRange(0, 300)
            sp.setSingleStep(1)
            sp.setSuffix(" 시간")
            sp.setFixedWidth(96)
            sp.setFocusPolicy(Qt.StrongFocus)
            sp.valueChanged.connect(self.update_sum)
            row_i = i
            self.grid.addWidget(lab, row_i // 3, (row_i % 3) * 2)
            self.grid.addWidget(sp, row_i // 3, (row_i % 3) * 2 + 1)
            self.spins[n] = sp
        self.sum_label = QLabel()
        self.sum_label.setWordWrap(True)
        v.addWidget(self.sum_label)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("저장")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)
        self._loading = False
        self.dept.currentIndexChanged.connect(self.fill)
        self.subj.currentIndexChanged.connect(self.load_row)
        if rid is not None:
            r = project.row_by_id(rid)
            if r is not None:
                self.dept.setCurrentText(r["dept"])
        self.fill(select=rid)

    def fill(self, *_, select=None):
        d = self.dept.currentText()
        keep = select if select is not None else self.subj.currentData()
        self.subj.blockSignals(True)
        self.subj.clear()
        for r in self.project.rows:
            if r["include"] and not is_liberal_row(r) and (d == "(모든 교과)" or r["dept"] == d):
                c = row_calc(self.project, r)
                self.subj.addItem(f"{r['grade']}학년 {r['sem']}학기 · {r['name']} ({r['dept']}, 주당 {fmt(c['h_actual'])}시간)", r["id"])
        i = self.subj.findData(keep) if keep is not None else -1
        self.subj.setCurrentIndex(i if i >= 0 else 0)
        self.subj.blockSignals(False)
        self.load_row()

    def row(self):
        rid = self.subj.currentData()
        return self.project.row_by_id(rid) if rid is not None else None

    def load_row(self, *_):
        r = self.row()
        self._loading = True
        unit, parts = alloc_of(self.project, r["id"]) if r else ("시간", {})
        if r is not None and unit == "반":
            parts = {k: v * float(r["credits"] or 0) for k, v in parts.items()}
        for n, sp in self.spins.items():
            sp.setValue(float(parts.get(n, 0) or 0))
            sp.setEnabled(r is not None and n != r["dept"])
        self._loading = False
        if r is None:
            self.head.setText("나눌 과목이 없습니다. ②에서 편제표를 읽으세요.")
        else:
            c = row_calc(self.project, r)
            self.head.setText(f"{r['grade']}학년 {r['sem']}학기 {r['name']} — {fmt(r['credits'])}학점 × {fmt(c['actual'])}반 = 주당 {fmt(c['h_actual'])}시간 "
                              f"(원래 교과: {r['dept']})" + ("  ※ 지금 0시간 — ③에서 선택 인원이나 분반 수를 넣으세요." if c["h_actual"] <= 0 else ""))
        self.update_sum()

    def update_sum(self, *_):
        r = self.row()
        if r is None:
            self.sum_label.setText("")
            return
        c = row_calc(self.project, r)
        tot = sum(sp.value() for sp in self.spins.values())
        left = c["h_actual"] - tot
        given = " · ".join(f"{n} {fmt(sp.value())}" for n, sp in self.spins.items() if sp.value())
        msg = f"나눠 맡은 시간 {fmt(tot)}" + (f" ({given})" if given else "") + f"  →  {r['dept']}에 남는 시간 {fmt(max(0.0, left))}"
        if left < -1e-9:
            msg += f"  ⚠ 과목 시수보다 {fmt(-left)}시간 많음(비율로 줄여 계산)"
        self.sum_label.setText(msg)

    def result(self):
        return {"unit": "시간", "parts": {n: sp.value() for n, sp in self.spins.items() if sp.value() > 1e-9}, "auto": False}


# (이전 판 이름 호환)
TakeDialog = SplitDialog


class NewYearDialog(QDialog):
    def __init__(self, parent, project):
        super().__init__(parent)
        self.setWindowTitle("새 학년도 작업 만들기")
        v = QVBoxLayout(self)
        y0 = int(project.settings.get("year") or datetime.now().year)
        v.addWidget(note(f"지금 작업({y0}학년도)은 바꾸지 않고, 학교 정보만 가져온 새 작업을 엽니다. "
                         "학생 집단이 바뀌므로 선택 인원·분반 수·교양·진로 배정·정원 조정 증감은 가져오지 않습니다.", bg=P0))
        h = QHBoxLayout()
        h.addWidget(QLabel("새 학년도"))
        self.year = QSpinBox()
        self.year.setRange(2000, 2100)
        self.year.setValue(y0 + 1)
        h.addWidget(self.year)
        h.addStretch()
        v.addLayout(h)
        v.addWidget(QLabel("가져올 항목"))
        self.checks = {}
        for k, lab, dflt in NEW_YEAR_ITEMS:
            cb = QCheckBox(lab)
            cb.setChecked(dflt)
            v.addWidget(cb)
            self.checks[k] = cb
        v.addWidget(note("늘 가져옴: 학교 이름, 담당 이름·교과 묶음·구분(평균 제외 등). 가져오지 않음: 편제표 과목, 선택 인원·분반 수, "
                         "교양·진로 배정, 정원 조정, 형광펜.", SUB))
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("새 작업 만들기")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        v.addWidget(bb)

    def keep(self):
        return {k for k, cb in self.checks.items() if cb.isChecked()}


class BucketDialog(QDialog):
    def __init__(self, parent, project):
        super().__init__(parent)
        self.setWindowTitle("담당 추가")
        f = QFormLayout(self)
        self.name = QLineEdit()
        self.name.setPlaceholderText("예: 독일어, 사회(일반사회)")
        self.dept = QComboBox()
        self.dept.setEditable(True)
        self.dept.addItems([d for d, _ in project.depts()])
        self.dept.setCurrentText("")
        self.kind = QComboBox()
        for k in ("normal", "common", "special"):
            self.kind.addItem(KIND_LABEL[k], k)
        f.addRow("담당 이름", self.name)
        f.addRow("교과(묶음)", self.dept)
        f.addRow("구분", self.kind)
        f.addRow(note("교과가 같은 담당은 소계로 묶입니다. '평균 제외'는 진로전담·수석교사처럼 전체 평균에서 빼는 교원입니다.", SUB))
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        f.addRow(bb)


# ============================================================
# 시작
# ============================================================
class HomePage(Page):
    def __init__(self, app, idx):
        super().__init__(app, idx)
        t = QLabel(APP_NAME)
        t.setStyleSheet(f"font-size:20pt;font-weight:normal;color:{TITLE};")
        self.v.addWidget(t)
        bar = QFrame()
        bar.setFixedSize(64, 1)
        bar.setStyleSheet(f"background:{LINE};")
        self.v.addWidget(bar)
        self.v.addWidget(note("학교 정보(학급 수·교사 수) → 교육과정 편성표 → 선택과목 인원 순으로 넣으면 교과별 시수와 평균 시수를 학기별로 계산하고, "
                              "교사 정원을 늘리고 줄일 때 어떻게 달라지는지 바로 보여 줍니다.", INK))
        row = QHBoxLayout()
        row.addWidget(button("새 작업 시작", app.new_project, primary=True))
        row.addWidget(button("작업 파일 열기(.sisu)", app.open_project))
        row.addStretch()
        self.v.addLayout(row)
        box = QGroupBox("최근 작업 파일(두 번 누르면 열기)")
        bl = QVBoxLayout(box)
        self.recent = QListWidget()
        self.recent.setMaximumHeight(110)
        self.recent.itemDoubleClicked.connect(lambda it: app.open_project(it.data(Qt.UserRole)))
        bl.addWidget(self.recent)
        self.v.addWidget(box)
        flow = QGroupBox("작업 순서")
        fl = QGridLayout(flow)
        lines = [
            "학교·학년도·학급 수(한 해)·교사 수 — 기존 자료(작업 파일·예전 시수 엑셀)에서 불러오기",
            "편제표 읽기(시트·열 확인) → 학년별·교과별로 과목 확인, 진로(창체 학점) 자동",
            "학기별 분반 기준 인원·선택과목 인원 — 엑셀 양식 내려받아 채우고 다시 읽기",
            "교양·진로 자동 배정(진로전담·수석 제외) + 직접 고치기, 수석·진로전담 수업 시간",
            "교과별 1학기·2학기 평균 시수(교과 + 교양), 양쪽 막대(14~19), 전체 시수 vs 학급 수 × 학급당 학점",
            "교과별 교사 수 −/+ 로 학기별 평균 시수 변화 바로 보기",
            "통계 위주 엑셀 보고서",
        ]
        for i, line in enumerate(lines):
            chip = QLabel(STEPS[i + 1])
            chip.setStyleSheet(f"color:{INK};font-weight:normal;padding:2px 8px 2px 0;")
            fl.addWidget(chip, i, 0)
            fl.addWidget(QLabel(line), i, 1)
        fl.setColumnStretch(1, 1)
        self.v.addWidget(flow)
        self.v.addWidget(note("시수로 정원을 계산하지 않는 교원(보건·영양·상담·사서·교장·교감·특수학급 등)은 넣지 않습니다. "
                              "교원 정원 배정 기준은 시·도교육청·학년도마다 다르므로 이 프로그램은 기준을 제시하지 않고 학교 안 시수 비교 자료만 만듭니다.",
                              SUB, WHITE))
        self.v.addStretch(1)
        self.v.addWidget(note(f"{PROGRAM} · 학교 업무 보조용 · 자료는 이 컴퓨터에만 저장됩니다.", INK))

    def refresh(self):
        self.recent.clear()
        for path in self.app.recent_files():
            ok = os.path.exists(path)
            when = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M") if ok else "파일 없음"
            it = QListWidgetItem(f"{os.path.basename(path)}  ·  {when}  ·  {os.path.dirname(path)}")
            it.setData(Qt.UserRole, path)
            if not ok:
                it.setForeground(QColor(DISABLED))
            self.recent.addItem(it)


# ============================================================
# ① 학교 정보
# ============================================================
class CriteriaBox(QGroupBox):
    """학교 기준(비교용 참고값 — 법정 기준 아님): 작업 파일에 저장, 화면·엑셀이 같이 씀"""

    def __init__(self, app):
        super().__init__("학교 기준(비교용 참고값 — 학교마다 정함, 작업 파일에 저장)")
        self.app = app
        outer = QVBoxLayout(self)
        outer.setContentsMargins(8, 2, 8, 4)
        outer.setSpacing(2)
        top = QHBoxLayout()                      # 접힌 상태: 한 줄 요약 + [바꾸기] — 좁은 화면에서도 교사 수 표가 보이게
        self.summary = QLabel()
        self.summary.setStyleSheet(f"color:{SUB};")
        top.addWidget(self.summary, 1)
        self.toggle = button("바꾸기 ▾", self.flip, tip="판정 범위·학급당 비교 시수·진로(창체) 학점을 바꿉니다")
        top.addWidget(self.toggle)
        outer.addLayout(top)
        self.body = QWidget()
        g = QGridLayout(self.body)
        g.setContentsMargins(0, 0, 0, 0)
        g.setHorizontalSpacing(6)
        outer.addWidget(self.body)
        self.body.hide()

        def spin(lo, hi, w=56, dec=None):
            if dec is None:
                sp = QSpinBox()
            else:
                sp = QDoubleSpinBox()
                sp.setDecimals(dec)
                sp.setSingleStep(1)
            sp.setKeyboardTracking(False)        # '16'을 치는 도중의 '1'로 검사·되돌리지 않게 — 입력을 마치면(엔터·Tab·화살표) 반영
            sp.setRange(lo, hi)
            sp.setFixedWidth(w)
            sp.setAlignment(Qt.AlignCenter)
            sp.setFocusPolicy(Qt.StrongFocus)
            sp.valueChanged.connect(self.changed)
            return sp
        g.addWidget(QLabel("평균 시수 판정"), 0, 0)
        self.low, self.high = spin(0, 39), spin(1, 40)
        self.low.setToolTip("이보다 적으면 '미만'으로 표시")
        self.high.setToolTip("이보다 많으면 경고(⚠)로 표시")
        g.addWidget(self.low, 0, 1)
        g.addWidget(QLabel("~"), 0, 2)
        g.addWidget(self.high, 0, 3)
        g.addWidget(QLabel("시간"), 0, 4)
        lab_pc = QLabel("  학급당 비교")
        lab_pc.setToolTip("학급당 비교 시수 — 학교 전체 시수와 견줄 '학급 수 × 이 값'")
        g.addWidget(lab_pc, 0, 5, 1, 2, Qt.AlignRight | Qt.AlignVCenter)
        self.per = spin(1, 80)
        self.per.setToolTip("학교 전체 시수와 견줄 '학급 수 × 이 값'(기본 30 = 교과 29 + 진로 1)")
        g.addWidget(self.per, 0, 7)
        self.use = QCheckBox("진로 자동 행")
        self.use.setToolTip("진로(창체) 자동 행 — 창체 진로 시간을 학점으로 교과 교사에게 나누는 학교만 켭니다. 끄면 자동 진로 행과 그 배정을 뺍니다.")
        self.use.toggled.connect(self.changed)
        g.addWidget(self.use, 1, 0)
        self.car = {}
        for i, (gr, se) in enumerate(GS):
            lab = QLabel(f"{gr}-{se}")
            lab.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            g.addWidget(lab, 1, 1 + 2 * i)
            sp = spin(0, 10, 56, dec=1)            # 작업 파일이 허용하는 소수 학점(예: 0.5)도 그대로 보이고 지켜짐
            sp.setToolTip(f"{gr}학년 {se}학기 진로(창체) 학점(0이면 그 학기에는 행을 넣지 않음)")
            g.addWidget(sp, 1, 2 + 2 * i)
            self.car[f"{gr}-{se}"] = sp
        g.addWidget(QLabel("학점"), 1, 1 + 2 * len(GS))
        g.setColumnStretch(14, 1)
        self._filling = False

    def flip(self):
        on = not self.body.isVisible()
        self.body.setVisible(on)
        self.toggle.setText("접기 ▴" if on else "바꾸기 ▾")

    def refresh(self):
        c = criteria(self.app.project)
        self._filling = True
        self.low.setValue(int(c["low"]))
        self.high.setValue(int(c["high"]))
        self.per.setValue(int(c["per_class"]))
        self.use.setChecked(bool(c.get("career_use", True)))
        for k, sp in self.car.items():
            sp.setValue(float((c.get("career") or {}).get(k, CAREER_CREDITS) or 0))
            sp.setEnabled(self.use.isChecked())
        self._filling = False
        car_txt = "진로(창체) 자동 행 " + career_text(self.app.project)
        self.summary.setText(f"평균 시수 판정 {c['low']}~{c['high']}시간 · 학급당 비교 시수 {c['per_class']} · {car_txt}")

    def changed(self, *_):
        if self._filling:
            return
        lo, hi = self.low.value(), self.high.value()
        if lo >= hi:
            self.app.status(f"판정 범위는 아래 값이 위 값보다 작아야 합니다({lo} ≥ {hi}) — 바꾸지 않았습니다.")
            self.refresh()
            return
        p = self.app.project
        c = criteria(p)
        c.update({"low": lo, "high": hi, "per_class": self.per.value(), "career_use": self.use.isChecked(),
                  "career": {k: (int(sp.value()) if float(sp.value()).is_integer() else round(sp.value(), 1)) for k, sp in self.car.items()}})
        p.settings["criteria"] = c
        for sp in self.car.values():
            sp.setEnabled(self.use.isChecked())
        if p.rows:
            sync_career_rows(p)          # 진로 행 학점·사용 여부 반영
        apply_criteria(p)
        self.app.changed()
        self.refresh()                   # 이 상자의 한 줄 요약
        sp_ = self.app.pages[1] if len(self.app.pages) > 1 else None
        if sp_ is not None and hasattr(sp_, "classbar"):
            sp_.classbar.update_extra()  # 위 학급 수 상자의 학급당 학점·기준 시수 안내도 바로


class SchoolPage(Page):
    def __init__(self, app, idx):
        super().__init__(app, idx)
        top = QHBoxLayout()
        top.addWidget(QLabel("학교"))
        self.school = QLineEdit()
        self.school.setMinimumWidth(150)
        self.school.setMaximumWidth(240)
        self.school.editingFinished.connect(self.save_basic)
        top.addWidget(self.school)
        top.addWidget(QLabel("학년도(편제표)"))
        self.year = QSpinBox()
        self.year.setRange(2000, 2100)
        self.year.setFixedWidth(84)
        self.year.setFocusPolicy(Qt.StrongFocus)
        self.year.valueChanged.connect(self.save_basic)
        top.addWidget(self.year)
        top.addSpacing(12)
        top.addWidget(button("기존 자료 불러오기…", self.import_old, primary=True,
                             tip="작업 파일(.sisu)이나 예전 시수 계산 엑셀에서 학급 수·교사 수 등을 가져옵니다."))
        top.addWidget(button("파일 열기", lambda: app.open_project(), tip="작업 파일(.sisu)을 통째로 엽니다"))
        top.addWidget(button("새 학년도…", lambda: app.new_year(),
                             tip="새 학년도 작업 만들기 — 전년도 작업은 그대로 두고 학교 정보만 가져온 새 작업을 엽니다(학생 수·반수·배정은 새로 입력)"))
        top.addStretch()
        self.v.addLayout(top)
        self.classbar = ClassBar(app, title="학급 수(편제표 학년도 한 해만 — 분반 기준 인원은 ③ 이동수업에서)")
        self.v.addWidget(self.classbar)
        self.criteria = CriteriaBox(app)
        self.v.addWidget(self.criteria)
        h = QHBoxLayout()
        lab_t = QLabel("교사 수 = 정교사 + 기간제 + 0.5 × 학기 기간제")
        lab_t.setToolTip("교과(사회·과학은 세부 과목)별로 옅은 파랑 칸에 넣으면 합계가 모든 계산에 쓰입니다.\n"
                         "한 학기만 근무하는 기간제는 '1학기·2학기 기간제' 칸에 1명으로. 진로전담·수석교사는 있으면 1 이상(평균에서 제외).")
        lab_t.setWordWrap(True)
        h.addWidget(lab_t, 1)
        h.addWidget(button("담당 추가…", self.add_bucket))
        h.addWidget(button("선택 담당 삭제", self.del_bucket))
        h.addWidget(button("▲", lambda: self.move_bucket(-1)))
        h.addWidget(button("▼", lambda: self.move_bucket(1)))
        self.v.addLayout(h)
        self.tt = setup_table(QTableWidget(), ["교과", "담당", "구분", "정교사", "정원외\n기간제", "1학기\n기간제", "2학기\n기간제", "교사 수\n(합계)", "맡는 과목(편제표를 읽은 뒤 보임)"], True)
        head_tips(self.tt, {3: "정교사 수", 4: "정원외 기간제(1년 근무) 수 — 사람 수(정수)",
                            5: "1학기만 근무하는 기간제 수 — 교사 수에는 0.5명, 1학기 계산에는 1명",
                            6: "2학기만 근무하는 기간제 수 — 교사 수에는 0.5명, 2학기 계산에는 1명",
                            7: "교사 수 = 정교사 + 기간제 + 0.5 × (1학기 기간제 + 2학기 기간제)"})
        self.tt.itemChanged.connect(self.t_edited)
        self.v.addWidget(self.tt, 1)
        self.sum = QLabel()
        self.sum.setTextFormat(Qt.RichText)
        self.sum.setStyleSheet(f"background:{P0};border-radius:6px;padding:5px 8px;color:{INK};")
        self.v.addWidget(self.sum)
        self._filling = False

    def refresh(self):
        p = self.project
        self._filling = True
        self.school.setText(p.settings.get("school_name", ""))
        self.year.setValue(int(p.settings.get("year") or 2027))
        self._filling = False
        self.classbar.refresh()
        self.criteria.refresh()
        rows = [b for b in p.buckets if b["kind"] != "pending"]
        rows.sort(key=lambda b: 1 if b["kind"] == "special" else 0)
        n_main = sum(1 for b in rows if b["kind"] != "special")
        subj = defaultdict(list)
        for r in p.rows:
            if r["include"] and r["name"] not in subj[r["dept"]]:
                subj[r["dept"]].append(r["name"])
        self._filling = True
        self.tt.setRowCount(len(rows) + 2)
        for i, b in enumerate(rows):
            if i >= n_main:
                i += 1                     # 합계(진로전담·수석 제외) 줄 다음에 평균 제외 교원
            n = b["name"]
            bg = COL["special"] if b["kind"] == "special" else (COL["gray"] if b["kind"] == "common" else dept_next(p, b["dept"]))
            self.tt.setItem(i, 0, item(b["dept"], bg=dept_color(p, b["dept"], True) if b["kind"] != "special" else COL["special"], data=n, bold=True))
            self.tt.setItem(i, 1, item(n, align=Qt.AlignLeft, bg=bg))
            self.tt.setItem(i, 2, item(KIND_LABEL[b["kind"]], bg=bg))
            if b["kind"] == "common":
                for c in (3, 4, 5, 6, 7):
                    self.tt.setItem(i, c, item("—", bg=bg, tip="통합사회·통합과학 등 교과 공통 시수 — 교과 계에서만 계산"))
            else:
                t1, t2 = p.temp_s(n)
                bad_r = abs(p.regular(n) - round(p.regular(n))) > 1e-9
                bad_t = abs(p.temp(n) - round(p.temp(n))) > 1e-9
                self.tt.setItem(i, 3, item(p.regular(n), True, tip="정교사 수", fg=WARN if bad_r else None))
                self.tt.setItem(i, 4, item(p.temp(n), True, fg=WARN if bad_t else None,
                                           tip="⚠ 기간제 수가 정수가 아닙니다 — 한 학기 기간제는 1학기·2학기 기간제 칸에 1명으로 넣으세요" if bad_t else "정원외 기간제(1년 근무) 수"))
                self.tt.setItem(i, 5, item(t1 if t1 else "", True, tip="1학기만 근무하는 기간제 수"))
                self.tt.setItem(i, 6, item(t2 if t2 else "", True, tip="2학기만 근무하는 기간제 수"))
                tm = p.sem_teachers(n)
                self.tt.setItem(i, 7, item(float(p.teachers.get(n, 0) or 0),
                                           tip="교사 수 = 정교사 + 기간제 + 0.5 × 학기 기간제 (계산에 쓰는 값)" + (f"\n학기별: 1학기 {fmt(tm[0])}명 · 2학기 {fmt(tm[1])}명" if (t1 or t2) else "")))
            lst = subj.get(n, [])
            self.tt.setItem(i, 8, item(", ".join(lst[:9]) + (f" 외 {len(lst) - 9}" if len(lst) > 9 else ""), align=Qt.AlignLeft, tip="\n".join(lst), fg=SUB))
        # 합계 줄: 진로전담·수석 제외 / 포함
        normal = [b["name"] for b in p.buckets if b["kind"] == "normal"]
        spec = [b["name"] for b in p.buckets if b["kind"] == "special"]

        def sums(names):
            return (sum(p.regular(n) for n in names), sum(p.temp(n) for n in names), sum(p.temp_s(n)[0] for n in names),
                    sum(p.temp_s(n)[1] for n in names), sum(float(p.teachers.get(n, 0) or 0) for n in names))
        bf = QFont()
        bf.setBold(True)
        for r_, label, names in ((n_main, "합계 — 진로전담·수석 제외", normal), (len(rows) + 1, "전체 — 진로전담·수석 포함", normal + spec)):
            vals = sums(names)
            cells = [item("합계" if r_ == n_main else "전체", bg=COL["total"]), item(label, align=Qt.AlignLeft, bg=COL["total"]), item("", bg=COL["total"])] + \
                    [item(v if (v or c in (0, 4)) else "", bg=COL["total"], tip="교사 수 = 정교사 + 기간제 + 0.5 × 학기 기간제" if c == 4 else "")
                     for c, v in enumerate(vals)] + [item("", bg=COL["total"])]
            for c, it in enumerate(cells):
                if c in (1, 7) or (c == 0):
                    it.setFont(bf)
                if r_ == n_main and c == 1:
                    it.setForeground(QColor(TITLE))
                self.tt.setItem(r_, c, it)
        self._filling = False
        self.tt.resizeColumnsToContents()
        _l, tot, specials = summary(p)
        sp = " · ".join(f"{s['name']} {fmt(s['teachers'])}명" for s in specials)
        normal = [b["name"] for b in p.buckets if b["kind"] == "normal"]
        reg = sum(p.regular(n) for n in normal)
        tmp = sum(p.temp(n) for n in normal)
        s1 = sum(p.temp_s(n)[0] for n in normal)
        s2 = sum(p.temp_s(n)[1] for n in normal)
        frac = [n for n in normal + [x["name"] for x in p.buckets if x["kind"] == "special"]
                if abs(p.temp(n) - round(p.temp(n))) > 1e-9 or abs(p.regular(n) - round(p.regular(n))) > 1e-9]
        self.sum.setText(f"교사 수 합계({EXCL}) <b>{fmt(tot['teachers'])}명</b> = 정교사 {fmt(reg)}명 + 정원외 기간제 {fmt(tmp)}명"
                         + (f" + 학기 기간제(1학기 {fmt(s1)} · 2학기 {fmt(s2)}) × 0.5" if (s1 or s2) else "")
                         + f"  ·  평균 제외: {sp}  ·  학급 {p.cls_total()}개"
                         + (f"<br><span style='color:{WARN}'>⚠ 정교사·기간제 수가 정수가 아닌 교과: {', '.join(frac)} — "
                            "한 학기만 근무하는 기간제는 '1학기 기간제'·'2학기 기간제' 칸에 1명으로 넣으세요.</span>" if frac else ""))

    def save_basic(self, *_):
        if self._filling:
            return
        old_year = self.project.settings.get("year")
        self.project.settings["school_name"] = self.school.text().strip()
        self.project.settings["year"] = self.year.value()
        self.app.changed()
        if old_year != self.year.value() and any(r.get("students") is not None or r.get("actual") is not None for r in self.project.rows):
            self.app.status("⚠ 학년도 숫자만 바꾸면 선택 인원·분반 수·정원 조정이 그대로 남습니다. 새 학년도라면 [새 학년도 작업 만들기]를 쓰세요.")

    def t_edited(self, it):
        if self._filling or it.column() not in (3, 4, 5, 6):
            return
        n = self.tt.item(it.row(), 0).data(Qt.UserRole)
        try:
            v = parse_cell(it.text(), True) or 0
        except ValueError:
            QMessageBox.warning(self, "입력", "숫자를 넣으세요.")
            self.refresh()
            return
        if it.column() in (4, 5, 6) and abs(v - round(v)) > 1e-9:
            QMessageBox.warning(self, "기간제 수 오류",
                                f"기간제 수는 사람 수(정수)로 넣으세요. ({fmt(v)}명은 넣을 수 없습니다)\n\n"
                                "한 학기만 근무하는 기간제는 '1학기 기간제' 또는 '2학기 기간제' 칸에 1명으로 넣으면 "
                                "교사 수에 0.5명으로 셉니다.")
            self.refresh()
            return
        if it.column() == 3:
            self.project.set_staff(n, regular=v)
        elif it.column() == 4:
            self.project.set_staff(n, temp=v)
        elif it.column() == 5:
            self.project.set_staff(n, s1=v)
        else:
            self.project.set_staff(n, s2=v)
        self.app.changed()
        self.refresh()

    def import_old(self):
        path, _ = QFileDialog.getOpenFileName(self, "기존 자료(작업 파일·시수 엑셀)", self.app.last_dir(),
                                              f"작업 파일·엑셀 (*{PROJECT_EXT} *.xlsx *.xlsm);;모든 파일 (*.*)")
        if not path:
            return
        try:
            info = read_school_info(self.project, path)
        except Exception as exc:
            QMessageBox.warning(self, "기존 자료", f"읽지 못했습니다: {exc}")
            return
        d = SchoolInfoDialog(self, self.project, info)
        if d.exec() != QDialog.Accepted:
            return
        try:
            apply_school_info(self.project, d.filtered(info))
        except ValueError as exc:
            QMessageBox.warning(self, "기존 자료 적용 중단", str(exc) + "\n현재 입력은 변경하지 않았습니다.")
            return
        self.app.set_last_dir(path)
        self.app.changed()
        self.refresh()
        self.app.cheer(f"기존 자료를 가져왔습니다. {random.choice(SUCCESS)}")

    def selected_bucket(self):
        r = self.tt.currentRow()
        return self.tt.item(r, 0).data(Qt.UserRole) if r >= 0 and self.tt.item(r, 0) else None

    def add_bucket(self):
        d = BucketDialog(self, self.project)
        if d.exec() != QDialog.Accepted:
            return
        name = d.name.text().strip()
        kind = d.kind.currentData()
        why = bucket_name_problem(self.project, name, kind)
        if why:
            QMessageBox.warning(self, "담당 추가", why)
            return
        dept = d.dept.currentText().strip() or name
        b = {"name": name, "dept": dept, "kind": kind}
        bs = self.project.buckets
        last = max([i for i, x in enumerate(bs) if x["dept"] == dept] + [-1])
        if kind == "special":
            bs.append(b)
        elif last >= 0:
            bs.insert(last + 1, b)
        else:
            bs.insert(next((i for i, x in enumerate(bs) if x["kind"] in ("pending", "special")), len(bs)), b)
        self.app.changed()
        self.refresh()

    def del_bucket(self):
        n = self.selected_bucket()
        if not n:
            return
        used = [r for r in self.project.rows if r["dept"] == n]
        in_alloc = [k for k in self.project.alloc if alloc_of(self.project, k)[1].get(n)]
        if used or in_alloc:
            QMessageBox.warning(self, "삭제", f"'{n}'을 담당으로 쓰는 과목 {len(used)}개·배정 {len(in_alloc)}개가 있어 지울 수 없습니다.")
            return
        external = [x for x in self.project.external_staff if x['bucket']==n]
        if external and QMessageBox.question(self, '담당 삭제 확인',
                f"'{n}'의 겸임·강사 {len(external)}개 항목도 삭제됩니다. 계속할까요?",
                QMessageBox.Yes|QMessageBox.No, QMessageBox.No) != QMessageBox.Yes:
            return
        self.project.remove_bucket(n)
        self.app.changed()
        self.refresh()

    def move_bucket(self, d):
        n = self.selected_bucket()
        bs = self.project.buckets
        i = next((k for k, b in enumerate(bs) if b["name"] == n), None)
        if i is None or not (0 <= i + d < len(bs)):
            return
        bs[i], bs[i + d] = bs[i + d], bs[i]
        self.app.changed()
        self.refresh()
        for r in range(self.tt.rowCount()):
            if self.tt.item(r, 0).data(Qt.UserRole) == n:
                self.tt.selectRow(r)


# ============================================================
# ② 편제표·과목
# ============================================================
class CurriculumPage(Page):
    HEAD = ["ID", "학년", "학기", "편성 구분", "교과(군)", "과목", "학점", "반수 산출", "담당", "포함", "확인 메모"]

    def __init__(self, app, idx):
        super().__init__(app, idx)
        top = QHBoxLayout()
        top.addWidget(button("편제표 읽기…", app.read_curriculum, primary=True, tip="시트 고르기 → 열 확인 → 읽기(학교 정보·입력값은 유지)"))
        top.addWidget(button("열 확인·다시 읽기…", app.recheck_layout))
        self.src = QLabel()
        top.addWidget(self.src, 1)
        top.addWidget(button("행 추가", self.add_row))
        top.addWidget(button("행 삭제", self.del_rows))
        self.v.addLayout(top)
        self.cls = QLabel()
        self.cls.setStyleSheet(f"color:{SUB};")
        self.v.addWidget(self.cls)
        f = QHBoxLayout()
        self.r_grade = QRadioButton("학년·학기별")
        self.r_subj = QRadioButton("과목별(편제표 모양)")
        self.r_grade.setChecked(True)
        bg = QButtonGroup(self)
        bg.addButton(self.r_grade)
        bg.addButton(self.r_subj)
        self.r_grade.toggled.connect(self.refresh)
        f.addWidget(QLabel("보기"))
        f.addWidget(self.r_grade)
        f.addWidget(self.r_subj)
        f.addSpacing(8)
        f.addWidget(QLabel("학년"))
        self.fg = QComboBox()
        self.fg.addItems(["전체", "1", "2", "3"])
        self.fg.currentIndexChanged.connect(self.refresh)
        f.addWidget(self.fg)
        f.addWidget(QLabel("교과"))
        self.fd = QComboBox()
        self.fd.setMinimumWidth(110)
        self.fd.currentIndexChanged.connect(self.refresh)
        f.addWidget(self.fd)
        self.only_check = QCheckBox("확인 메모만")
        self.only_check.toggled.connect(self.refresh)
        f.addWidget(self.only_check)
        f.addWidget(QLabel(" 선택 행 담당:"))
        self.bulk_dept = QComboBox()
        f.addWidget(self.bulk_dept)
        f.addWidget(button("적용", self.apply_bulk_dept))
        f.addStretch()
        self.count = QLabel()
        f.addWidget(self.count)
        self.v.addLayout(f)
        self.chip_box = QWidget()
        self.chips = QHBoxLayout(self.chip_box)
        self.chips.setContentsMargins(0, 0, 0, 0)
        self.chips.setSpacing(4)
        self.v.addWidget(self.chip_box)
        self.table = setup_table(QTableWidget(), self.HEAD, True)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.table.itemChanged.connect(self.edited)
        self.v.addWidget(self.table, 1)
        self._filling = False

    def refresh(self):
        if self._filling:
            return
        p = self.project
        self.src.setText(f"  편제표: {os.path.basename(p.source.get('path', '') or '') or '(아직 없음)'} · 시트 {p.source.get('sheet', '')}")
        self.cls.setText("학급 수 " + " · ".join(f"{g}학년 {p.cls_now(g)}" for g in (1, 2, 3)) + " — 바꾸려면 ① 학교 정보")
        self._filling = True
        keep = self.fd.currentText()
        self.fd.clear()
        self.fd.addItems(["전체"] + [d for d, _ in p.depts()])
        self.fd.setCurrentText(keep if keep else "전체")
        self.bulk_dept.clear()
        self.bulk_dept.addItems(p.bucket_names())
        self._filling = False
        self.fill_chips()
        if self.r_grade.isChecked():
            self.fill_grade()
        else:
            self.fill_subject()
        n_sel = sum(1 for r in p.rows if r["mode"] == "선택인원")
        self.count.setText(f"{len(p.rows)}행 · 선택 {n_sel} · 제외 {sum(1 for r in p.rows if not r['include'])}")

    def visible(self, r):
        p = self.project
        g, d = self.fg.currentText(), self.fd.currentText()
        if g != "전체" and str(r["grade"]) != g:
            return False
        if d and d != "전체":
            b = p.bucket(r["dept"])
            if not b or b["dept"] != d:
                return False
        if self.only_check.isChecked() and not r.get("note"):
            return False
        return True

    def fill_chips(self):
        while self.chips.count():
            w = self.chips.takeAt(0).widget()
            if w:
                w.deleteLater()
        if not self.project.rows:
            self.chips.addWidget(note("[편제표 읽기]로 시작하세요", ACCENT[2]))
            self.chips.addStretch(1)
            return
        self.chips.addWidget(QLabel("학급당 주당 학점(참고)"))
        g = self.fg.currentText()
        for x in class_credit_check(self.project):
            if g != "전체" and str(x["grade"]) != g:
                continue
            ch = QLabel(f"{x['grade']}학년 {x['sem']}학기 {fmt(x['fixed'] + x['elective'])}+진로{fmt(x['career'])}={fmt(x['total'])}")
            ch.setToolTip(f"학교 지정 {fmt(x['fixed'])} + 선택군 이수 {fmt(x['elective'])} + 진로(창체) {fmt(x['career'])} = {fmt(x['total'])} (참고값)")
            ch.setStyleSheet(f"background:{WHITE};border:1px solid {LINE};border-radius:9px;padding:1px 6px;color:{INK};font-size:11pt;")
            self.chips.addWidget(ch)
        self.chips.addStretch(1)

    def fill_grade(self):
        p = self.project
        rows = [r for r in p.rows if self.visible(r)]
        self._filling = True
        self.table.clear()
        self.table.setColumnCount(len(self.HEAD))
        self.table.setHorizontalHeaderLabels(self.HEAD)
        self.table.setRowCount(len(rows))
        names = p.bucket_names()
        for i, r in enumerate(rows):
            car = r.get("career")
            band = COL["career"] if car else (COL["gray"] if not r["include"] else sem_color(r["grade"], r["sem"]))
            self.table.setItem(i, 0, item(r["id"], bg=band, data=r["id"]))
            self.table.setItem(i, 1, item(r["grade"], True, bg=BG))
            self.table.setItem(i, 2, item(r["sem"], True, bg=BG))
            self.table.setItem(i, 3, item(r["block"], bg=band, bold=car))
            self.table.setItem(i, 4, item(r["area"], bg=None if car else band))
            self.table.setItem(i, 5, item(("★ " if car else "") + r["name"], not car, Qt.AlignLeft, bg=COL["career"] if car else BG, bold=car))
            self.table.setItem(i, 6, item(r["credits"], not car, bg=BG, tip="진로(창체) 학점은 ① 학교 정보의 '학교 기준'에서 정함" if car else ""))
            cb = QComboBox()
            cb.addItems(MODES)
            cb.setCurrentText(r["mode"])
            cb.setFocusPolicy(Qt.StrongFocus)
            cb.setToolTip("\n".join(f"{k}: {v}" for k, v in MODE_HELP.items()))
            cb.currentTextChanged.connect(lambda t, rid=r["id"]: self.set_field(rid, "mode", t))
            self.table.setCellWidget(i, 7, cb)
            cd = QComboBox()
            cd.addItems(names)
            cd.setCurrentText(r["dept"])
            cd.setFocusPolicy(Qt.StrongFocus)
            cd.currentTextChanged.connect(lambda t, rid=r["id"]: self.set_field(rid, "dept", t))
            self.table.setCellWidget(i, 8, cd)
            inc = item("", False)
            inc.setFlags((inc.flags() | Qt.ItemIsUserCheckable) & ~Qt.ItemIsEditable)
            inc.setCheckState(Qt.Checked if r["include"] else Qt.Unchecked)
            self.table.setItem(i, 9, inc)
            self.table.setItem(i, 10, item(r.get("note", ""), align=Qt.AlignLeft, fg=COL["bad"] if car else (COL["warn"] if r.get("note") else None)))
        self._filling = False
        self.table.resizeColumnsToContents()
        self.table.setColumnWidth(5, max(self.table.columnWidth(5), 150))
        self.table.setColumnWidth(7, 118)
        self.table.setColumnWidth(8, 118)

    def fill_subject(self):
        p = self.project
        groups = OrderedDict()
        for r in p.rows:
            if self.visible(r):
                groups.setdefault((subject_key(r["name"]), r["dept"]), []).append(r)
        heads = ["교과(군)", "과목", "담당", "편성"] + [f"{gg}학년\n{s}학기" for gg in (1, 2, 3) for s in (1, 2)] + ["1학기\n시수", "2학기\n시수"]
        self._filling = True
        self.table.clear()
        self.table.setColumnCount(len(heads))
        self.table.setHorizontalHeaderLabels(heads)
        self.table.setRowCount(len(groups))
        dorder = [d for d, _ in p.depts()]

        def key(kv):
            b = p.bucket(kv[0][1])
            return (dorder.index(b["dept"]) if b and b["dept"] in dorder else 99, min(r["grade"] * 10 + r["sem"] for r in kv[1]))
        for i, ((_k, dept), rs) in enumerate(sorted(groups.items(), key=key)):
            r0 = rs[0]
            b = p.bucket(dept)
            dc = COL["career"] if r0.get("career") else dept_color(p, b["dept"] if b else dept)
            self.table.setItem(i, 0, item(r0["area"], bg=dc))
            self.table.setItem(i, 1, item(r0["name"], align=Qt.AlignLeft, bold=True))
            self.table.setItem(i, 2, item(dept))
            self.table.setItem(i, 3, item(", ".join(sorted({r["block"] for r in rs})), bg=dc))
            h = [0.0, 0.0]
            for gg in (1, 2, 3):
                for s in (1, 2):
                    cell = [r for r in rs if r["grade"] == gg and r["sem"] == s]
                    if cell:
                        c = row_calc(p, cell[0])
                        it = item(f"{fmt(cell[0]['credits'])}×{fmt(c['actual'])}", bg=sem_color(gg, s) if cell[0]["include"] else COL["gray"],
                                  tip=f"{fmt(cell[0]['credits'])}학점 × 실제 {fmt(c['actual'])}반(분반기준 {fmt(c['calc'])}) = {fmt(c['h_actual'])}시간")
                    else:
                        it = item("")
                    self.table.setItem(i, 4 + (gg - 1) * 2 + (s - 1), it)
            for r in rs:
                h[r["sem"] - 1] += row_calc(p, r)["h_actual"]
            self.table.setItem(i, 10, item(h[0], bold=True))
            self.table.setItem(i, 11, item(h[1], bold=True))
        self._filling = False
        self.table.resizeColumnsToContents()

    def rid_at(self, i):
        it = self.table.item(i, 0)
        return it.data(Qt.UserRole) if it else None

    def set_field(self, rid, key, val):
        if self._filling:
            return
        r = self.project.row_by_id(rid)
        if r is None:
            return
        old = r.get(key)
        r[key] = val
        if key == "dept":
            self.project.ensure_bucket(val)
            if val == PENDING:
                self.project.alloc.setdefault(str(rid), {"unit": "반", "parts": {}})
            elif old == PENDING:
                self.project.alloc.pop(str(rid), None)
        self.app.changed()
        self.fill_chips()

    def edited(self, it):
        if self._filling or not self.r_grade.isChecked():
            return
        r = self.project.row_by_id(self.rid_at(it.row()))
        if r is None:
            return
        c = it.column()
        try:
            if c == 1:
                v = parse_cell(it.text())
                if v not in (1, 2, 3):
                    raise ValueError
                r["grade"] = v
            elif c == 2:
                v = parse_cell(it.text())
                if v not in (1, 2):
                    raise ValueError
                r["sem"] = v
            elif c == 5:
                r["name"] = one_line(it.text())
            elif c == 6:
                r["credits"] = parse_cell(it.text(), True) or 0
            elif c == 9:
                r["include"] = it.checkState() == Qt.Checked
        except ValueError:
            QMessageBox.warning(self, "입력", "숫자를 확인하세요(학년 1~3, 학기 1~2).")
            self.refresh()
            return
        self.app.changed()
        self.fill_chips()

    def add_row(self):
        p = self.project
        g = self.fg.currentText()
        p.rows.append(new_row(id=p.next_id(), grade=int(g) if g != "전체" else 3, sem=1, block="추가", name="새 과목", credits=2,
                              mode="학급수", dept=PENDING, note="직접 추가한 행"))
        p.alloc[str(p.rows[-1]["id"])] = {"unit": "반", "parts": {}}
        self.app.changed()
        self.r_grade.setChecked(True)
        self.fd.setCurrentText("전체")
        self.refresh()
        self.table.scrollToBottom()

    def del_rows(self):
        if not self.r_grade.isChecked():
            return
        ids = {self.rid_at(i.row()) for i in self.table.selectionModel().selectedRows()}
        ids = {i for i in ids if not (self.project.row_by_id(i) or {}).get("career")}
        if not ids or QMessageBox.question(self, "삭제", f"{len(ids)}행을 삭제할까요?") != QMessageBox.Yes:
            return
        self.project.rows = [r for r in self.project.rows if r["id"] not in ids]
        for i in ids:
            self.project.alloc.pop(str(i), None)
        self.app.changed()
        self.refresh()

    def apply_bulk_dept(self):
        if not self.r_grade.isChecked():
            return
        ids = {self.rid_at(i.row()) for i in self.table.selectionModel().selectedRows()}
        d = self.bulk_dept.currentText()
        for r in self.project.rows:
            if r["id"] in ids:
                self.set_field(r["id"], "dept", d)
        self.refresh()


# ============================================================
# ③ 이동수업(학기별 선택 인원)
# ============================================================
class MovePage(Page):
    HEAD = ["ID", "선택군", "과목", "담당", "학점", "선택 인원", "분반기준\n반수", "분반 수\n(입력)", "실제\n반수", "차이", "실제\n시수"]
    HEAD_TIP = {5: "선택(신청) 인원 — 모르면 비우고 분반 수만 넣어도 됩니다",
                6: "선택 인원 ÷ 분반 기준 인원(올림)\n선택 인원이 비어 있으면 분반 수와 같음",
                7: "실제로 여는 반 수\n선택 인원 없이 이것만 넣어도 계산됩니다 · 비우면 분반기준 반수",
                8: "계산에 쓰는 반 수 = 분반 수(넣었으면) 또는 분반기준 반수", 9: "분반 수 − 분반기준 반수(이동수업으로 늘어난 반)",
                10: "주당 시수 = 학점 × 실제 반수"}
    EDIT = {5: "students", 7: "actual"}

    def __init__(self, app, idx):
        super().__init__(app, idx)
        top = QHBoxLayout()
        top.addWidget(button("엑셀 양식 내려받기", self.download, primary=True, tip="②에서 읽은 선택과목으로 학년·학기별 시트 양식을 만듭니다."))
        top.addWidget(button("엑셀 양식 읽기", self.upload, primary=True))
        top.addWidget(button("이동수업 결과 파일에서…", self.import_mandu, tip="(보조) 만두 반편성·이동수업의 결과 파일(.xlsx·.mban)"))
        top.addStretch()
        self.v.addLayout(top)
        self.tabs = QTabWidget()
        self.tabs.currentChanged.connect(lambda *_: self.fill_sum())
        self.v.addWidget(self.tabs, 1)
        self.sum = QLabel()
        self.sum.setWordWrap(True)
        self.sum.setStyleSheet(f"background:{P0};border-radius:6px;padding:5px 8px;color:{INK};")
        self.v.addWidget(self.sum)
        self.cmp = setup_table(QTableWidget(), ["학년", "학기", "분반 기준\n인원", "선택과목 수", "선택 인원 합", "1인 선택\n과목 수", "기준 반수\n(과목×학급)",
                                                "분반기준 반수", "실제 운영 반수", "분반기준\n−기준", "실제\n−기준", "같아지는\n분반 기준 인원", "차이(반)\n실제−분반기준",
                                                "분반기준 시수", "실제 시수", "차이(시수)"])
        head_tips(self.cmp, {3: "개설한 선택과목 개수(계산 제외 과목 빼고)",
                             5: "학생 1명이 이 학기에 듣는 선택과목 수 = 선택군 이수 학점 ÷ 과목 학점(편제표)",
                             6: "1인 선택과목 수 × 그 학년 학급 수 — 이동수업으로 반을 늘리지 않을 때의 반 수",
                             9: "분반기준 반수 − 기준 반수(+면 기준보다 반이 많음)", 10: "실제 운영 반수 − 기준 반수",
                             11: "분반기준 반수 합이 기준 반수와 같아지는 분반 기준 인원(없으면 기준 이하가 되는 가장 작은 인원)"})
        self.v.addWidget(self.cmp)
        self.tables = {}
        self.bases = {}
        self._filling = False

    def combos(self):
        return sorted({(r["grade"], r["sem"]) for r in self.project.rows if r["mode"] in ("선택인원", "직접")})

    def refresh(self):
        p = self.project
        keep = self.tabs.currentIndex()
        self.tabs.blockSignals(True)
        self.tabs.clear()
        self.tables = {}
        self.divs = {}
        self.bases = {}
        for g, s in self.combos():
            t = setup_table(QTableWidget(), self.HEAD)
            head_tips(t, self.HEAD_TIP)
            t.itemChanged.connect(lambda it, t=t: self.edited(t, it))
            self.tables[(g, s)] = t
            n = sum(1 for r in p.rows if r["grade"] == g and r["sem"] == s and r["mode"] in ("선택인원", "직접"))
            page = QWidget()
            pv = QVBoxLayout(page)
            pv.setContentsMargins(2, 4, 2, 2)
            ph = QHBoxLayout()
            ph.addWidget(QLabel(f"{g}학년 {s}학기 분반 기준 인원"))
            dsp = QSpinBox()
            dsp.setRange(1, 60)
            dsp.setFixedWidth(64)
            dsp.setFocusPolicy(Qt.StrongFocus)
            dsp.setValue(int(round(p.divisor(g, s))))
            dsp.setToolTip("이 학년·학기 선택과목의 분반기준 반수 = 선택 인원 ÷ 이 인원(올림)")
            dsp.valueChanged.connect(lambda v, g=g, s=s: self.div_changed(g, s, v))
            ph.addWidget(dsp)
            ph.addWidget(QLabel("명  — 이 학년·학기에만 적용 · 선택 인원을 모르면 분반 수만 넣어도 됩니다"))
            ph.addStretch()
            pv.addLayout(ph)
            pb = QHBoxLayout()
            blab = QLabel()
            blab.setTextFormat(Qt.RichText)
            blab.setWordWrap(True)
            blab.setStyleSheet(f"background:{WHITE};border:1px solid {LINE};border-radius:8px;padding:4px 8px;")
            pb.addWidget(blab, 1)
            bbtn = button("같아지는 인원 적용", lambda g=g, s=s: self.apply_even(g, s))
            pb.addWidget(bbtn, 0, Qt.AlignTop)
            pv.addLayout(pb)
            self.bases[(g, s)] = (blab, bbtn)
            pv.addWidget(t, 1)
            self.divs[(g, s)] = dsp
            i = self.tabs.addTab(page, f"{g}학년 {s}학기 ({n})")
            self.tabs.tabBar().setTabTextColor(i, QColor(ACCENT[((g - 1) * 2 + s - 1) % 8]))
        self.tabs.setCurrentIndex(max(0, min(keep, self.tabs.count() - 1)))
        self.tabs.blockSignals(False)
        self.fill()

    def fill(self):
        for (g, s), t in self.tables.items():
            rows = [r for r in self.project.rows if r["grade"] == g and r["sem"] == s and r["mode"] in ("선택인원", "직접")]
            self._filling = True
            t.setRowCount(len(rows))
            for i, r in enumerate(rows):
                self._fill_row(t, i, r, g, s)
            self._filling = False
            t.resizeColumnsToContents()
            t.setColumnWidth(2, max(150, t.columnWidth(2)))
        self.fill_sum()
        self.fill_cmp()
        self.fill_base()

    def _fill_row(self, t, i, r, g, s):
        c = row_calc(self.project, r)
        band = sem_color(g, s) if r["include"] else COL["gray"]
        el = r["mode"] == "선택인원"
        for j, v in enumerate([r["id"], r["block"], r["name"], r["dept"], r["credits"]]):
            t.setItem(i, j, item(v, align=Qt.AlignLeft if j in (1, 2) else Qt.AlignCenter, bg=band, data=r["id"] if j == 0 else None,
                                 tip="계산 제외 과목(②에서 포함 해제)" if not r["include"] else ""))
        t.setItem(i, 5, item(r.get("students"), el, bold=True, tip="선택 인원 — 모르면 비워 두고 분반 수만 넣어도 됩니다" if el else ""))
        if c.get("by_sec"):
            t.setItem(i, 6, item(c["calc"], fg=SUB, tip="선택 인원이 없어 분반 수를 그대로 기준 반수로 씀"))
        else:
            t.setItem(i, 6, item(c["calc"]))
        t.setItem(i, 7, item(r.get("actual"), True, tip="실제로 여는 반 수 · 선택 인원 없이 이것만 넣어도 계산 · 비우면 분반기준 반수"))
        t.setItem(i, 8, item(c["actual"], bold=True))
        t.setItem(i, 9, item(c["diff"] if c["diff"] else "", fg=COL["bad"] if c["diff"] > 0 else None, bold=True))
        t.setItem(i, 10, item(c["h_actual"]))

    def edited(self, t, it):
        if self._filling or it.column() not in self.EDIT:
            return
        rid = t.item(it.row(), 0).data(Qt.UserRole)
        r = self.project.row_by_id(rid)
        txt = it.text().strip()
        if txt.startswith("(") and txt.endswith(")"):
            txt = ""
        try:
            v = parse_cell(txt)
        except ValueError:
            QMessageBox.warning(self, "입력", "숫자만 넣으세요(비우면 자동).")
            v = r.get(self.EDIT[it.column()])
        r[self.EDIT[it.column()]] = v
        self.app.changed()
        self._filling = True
        self._fill_row(t, it.row(), r, r["grade"], r["sem"])
        self._filling = False
        self.fill_sum()
        self.fill_cmp()
        self.fill_base()

    def div_changed(self, g, s, v):
        if self._filling:
            return
        self.project.set_divisor(g, s, v)
        self.app.changed()
        t = self.tables.get((g, s))
        if t is not None:
            rows = [r for r in self.project.rows if r["grade"] == g and r["sem"] == s and r["mode"] in ("선택인원", "직접")]
            self._filling = True
            for i, r in enumerate(rows):
                self._fill_row(t, i, r, g, s)
            self._filling = False
        self.fill_sum()
        self.fill_cmp()
        self.fill_base()

    def fill_base(self):
        """탭마다 이동수업 반 수 비교: 지금 반 수 vs 1인 선택과목 수 × 학급 수, 같아지는 분반 기준 인원"""
        eb = {(x["grade"], x["sem"]): x for x in elective_base(self.project)}

        def signed(v):
            d = v
            return "±0" if abs(d) < 1e-9 else (f"<span style='color:{COL['bad']}'>{d:+g}</span>" if d > 0 else f"<span style='color:{GOOD}'>{d:+g}</span>")
        for key, (lab, btn) in self.bases.items():
            x = eb.get(key)
            if x is None or x["base"] is None:
                lab.setText("이동수업 반 수 비교 — 편제표에 선택군 이수 학점이 없어 '1인 선택과목 수'를 알 수 없습니다. "
                            "② [편제표 읽기]로 다시 읽으면 계산됩니다.")
                btn.setEnabled(False)
                btn.setText("같아지는 인원 적용")
                continue
            head = (f"이동수업 반 수 — 1인 선택과목 <b>{fmt(x['k'])}과목 × {x['classes']}학급 = 기준 {fmt(x['base'])}반</b>"
                    f" · 지금 분반기준 {x['calc']}반({signed(x['calc'] - x['base'])}) · 실제 {x['actual']}반({signed(x['actual'] - x['base'])})"
                    f" · 같아지는 분반 기준 인원 <b style='color:{TITLE}'>{eq_text(x['eq'], x['le'])}</b>"
                    f" <span style='color:{SUB}'>(지금 {fmt(x['divisor'])}명)</span>")
            bl = []
            for b in x["blocks"]:
                bl.append(f"{b['block']} {fmt(b['k'])}과목×{x['classes']}={fmt(b['base'])}반 → 분반기준 {b['calc']}·실제 {b['actual']}"
                          f" · 같아지는 {eq_text(b['eq'], b['le'])}"
                          + (f" <span style='color:{WARN}'>(학점이 다른 과목이 섞여 과목 수가 정수가 아님 — {fmt(b['credits'])}학점 ÷ {fmt(b['subj_credit'])}학점)</span>" if b["odd"] else ""))
            note_ = ""
            if x["others"]:
                note_ = f"<br><span style='color:{SUB}'>선택군 밖 선택과목 {len(x['others'])}개({', '.join(r['name'] for r in x['others'][:4])})는 비교에서 뺐습니다.</span>"
            lab.setText(head + f"<br><span style='color:{SUB}'>" + "  |  ".join(bl) + "</span>" + note_)
            lab.setToolTip("기준 반수 = 학생 1명이 이 학기에 듣는 선택과목 수(선택군 이수 학점 ÷ 과목 학점) × 학급 수\n"
                           "= 이동수업으로 반을 늘리지 않고 학급 수만큼만 열 때의 반 수입니다.\n"
                           "같아지는 인원 = 분반기준 반수(선택 인원 ÷ 분반 기준 인원, 올림) 합이 기준 반수와 같아지는 분반 기준 인원.\n"
                           "정확히 같아지는 인원이 없으면 기준 이하가 되는 가장 작은 인원을 알려 줍니다.\n"
                           "선택 인원 없이 분반 수만 넣은 과목은 그 분반 수 그대로, 계산 제외 과목(경남온 등)은 넣지 않습니다.")
            le = x["le"]
            btn.setEnabled(le is not None and abs(le - x["divisor"]) > 1e-9)
            btn.setText(f"{le}명 적용" if le is not None else "같아지는 인원 없음")
            btn.setToolTip(f"이 학년·학기 분반 기준 인원을 {le}명으로 바꿉니다 — 분반기준 반수가 기준 {fmt(x['base'])}반"
                           + (" 과 같아집니다" if x["eq"] else " 이하가 됩니다") if le is not None else "")

    def apply_even(self, g, s):
        x = next((x for x in elective_base(self.project) if (x["grade"], x["sem"]) == (g, s)), None)
        if x is None or x["le"] is None or (g, s) not in self.divs:
            return
        self.divs[(g, s)].setValue(int(x["le"]))          # div_changed가 저장·다시 계산
        self.app.status(f"{g}학년 {s}학기 분반 기준 인원을 {x['le']}명으로 바꿨습니다(기준 반수 {fmt(x['base'])}반에 맞춤).")

    def fill_sum(self):
        keys = list(self.tables)
        i = self.tabs.currentIndex()
        if i < 0 or i >= len(keys):
            self.sum.setText("선택과목이 없습니다. ②에서 편제표를 읽으세요.")
            return
        g, s = keys[i]
        p = self.project
        rs = [r for r in p.rows if r["grade"] == g and r["sem"] == s and r["mode"] == "선택인원" and r["include"]]
        cs = [row_calc(p, r) for r in rs]
        blocks = defaultdict(int)
        for r in rs:
            blocks[r["block"]] += r.get("students") or 0
        bl = " · ".join(f"{b} 인원 합 {n}" for b, n in blocks.items())
        miss = sum(1 for r in rs if r.get("students") is None and r.get("actual") is None)
        only = sum(1 for c in cs if c.get("by_sec"))
        self.sum.setText(f"{g}학년 {s}학기 선택과목 {len(rs)}개 · 분반 기준 {fmt(p.divisor(g, s))}명 · 분반기준 {sum(c['calc'] for c in cs)}반 → 실제 {sum(c['actual'] for c in cs)}반 "
                         f"(차이 {sum(c['diff'] for c in cs):+d}) · 실제 시수 {fmt(sum(c['h_actual'] for c in cs))}시간  ·  {bl}"
                         + (f"  ·  분반 수만 넣은 과목 {only}개" if only else "")
                         + (f"  ·  <span style='color:{COL['bad']}'>선택 인원·분반 수가 모두 빈 과목 {miss}개(0반)</span>" if miss else " "))

    def fill_cmp(self):
        rows = move_compare(self.project)
        eb = {(x["grade"], x["sem"]): x for x in elective_base(self.project)}
        self.cmp.setRowCount(len(rows))
        for i, m in enumerate(rows):
            x = eb.get((m["grade"], m["sem"]))
            has = x is not None and x["base"] is not None
            vals = [m["grade"], m["sem"], self.project.divisor(m["grade"], m["sem"]), m["count"], m["students"],
                    x["k"] if has else "", x["base"] if has else "", m["calc"], m["actual"],
                    (x["calc"] - x["base"]) if has else "", (x["actual"] - x["base"]) if has else "",
                    eq_text(x["eq"], x["le"]) if has else "", m["actual"] - m["calc"],
                    m["h_calc"], m["h_actual"], m["h_actual"] - m["h_calc"]]
            for j, v in enumerate(vals):
                num_ = isinstance(v, (int, float))
                txt = (f"{v:+g}" if num_ and abs(v) > 1e-9 else ("±0" if num_ else v)) if j in (9, 10) else v
                self.cmp.setItem(i, j, item(txt, fg=COL["bad"] if j in (9, 10, 12, 15) and num_ and v > 0 else None, bold=j in (6, 8, 11, 14),
                                            bg=sem_color(m["grade"], m["sem"]) if j < 2 else None))
        self.cmp.resizeColumnsToContents()
        fit_height(self.cmp, max_h=140)

    def download(self):
        if not self.project.rows:
            QMessageBox.information(self, "양식", "먼저 편제표를 읽으세요.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "선택과목 입력 양식 저장",
                                              os.path.join(self.app.last_dir(), f"선택과목_입력양식_{self.project.settings.get('year', '')}.xlsx"), "Excel (*.xlsx)")
        if not path:
            return
        try:
            export_input_template(self.project, path)
        except PermissionError:
            QMessageBox.warning(self, "양식", "파일이 열려 있어 저장하지 못했습니다.")
            return
        self.app.set_last_dir(path)
        self.app.cheer(f"양식을 만들었습니다: {os.path.basename(path)} — 옅은 파랑 칸을 채운 뒤 [엑셀 양식 읽기]")
        QDesktopServices.openUrl(QUrl.fromLocalFile(path))

    def upload(self):
        path, _ = QFileDialog.getOpenFileName(self, "채운 양식 읽기", self.app.last_dir(), "Excel (*.xlsx)")
        if not path:
            return
        try:
            n, warn = read_input_template(self.project, path)
        except Exception as exc:
            QMessageBox.warning(self, "양식", f"읽지 못했습니다: {exc}")
            return
        self.app.set_last_dir(path)
        self.app.changed()
        self.fill()
        QMessageBox.information(self, "양식", f"{n}과목의 선택 인원·실제 반수를 넣었습니다. {random.choice(SUCCESS)}" + ("\n\n" + "\n".join(warn[:15]) if warn else ""))

    def import_mandu(self):
        paths, _ = QFileDialog.getOpenFileNames(self, "이동수업 결과 파일", self.app.last_dir(), "이동수업 결과 (*.xlsx *.mban)")
        total = 0
        for path in paths:
            try:
                dlg = MoveImportDialog(self, self.project, path)
            except Exception as exc:
                QMessageBox.warning(self, "불러오기", f"{os.path.basename(path)}: {exc}")
                continue
            if dlg.exec() == QDialog.Accepted:
                pairs = dlg.pairs()
                apply_move_pairs(pairs, dlg.set_actual.isChecked())
                total += len(pairs)
        if total:
            self.app.changed()
            self.fill()
            self.app.cheer(f"{total}과목의 선택 인원을 넣었습니다.")


def _plan_edit(fn):
    """④에서 고칠 때는 그 안의 배정 사전을 직접 고침"""
    def w(self, *a, **k):
        self._editing = True
        try:
            return fn(self, *a, **k)
        finally:
            self._editing = False
    w.__name__ = fn.__name__
    return w


# ============================================================
# ④ 교양·진로 배정 · 수석/진로전담 수업
# ============================================================
class LiberalPage(Page):
    """④ — 위에서 고른 안의 교양·진로 배정을 보고 고친다(현재면 기본 배정)"""
    _editing = False

    @property
    def project(self):
        return self.app.plan(edit=self._editing)

    def __init__(self, app, idx):
        super().__init__(app, idx)
        self.plan_lab = QLabel()
        self.plan_lab.setStyleSheet(f"color:{TITLE};")
        self.v.addWidget(self.plan_lab)
        h = QHBoxLayout()
        h.addWidget(button("자동 배정(진로·수석 제외)…", self.auto, primary=True))
        h.addWidget(button("직접 고치기…", self.edit, tip="고른 과목의 교과별 반수를 직접 정합니다(줄을 두 번 눌러도 됨)"))
        h.addWidget(button("고른 과목 비우기", self.clear_one, tip="표에서 고른 과목의 배정만 비웁니다"))
        h.addWidget(button("전체 비우기", self.clear_all, tip="교양·진로 배정을 모두 비웁니다(과목 시수 나누기는 그대로)"))
        h.addStretch()
        self.v.addLayout(h)
        self.at = setup_table(QTableWidget(), ["ID", "학년", "학기", "과목", "반수", "주당\n시수", "맡은 교과(반수)", "방법", "아직 안 정한\n시수"], False)
        self.at.itemDoubleClicked.connect(lambda it: self.edit())
        # 오른쪽: 교과별로 어느 과목에서 몇 시간 받는지 요약(나눠 보기)
        self.recv = setup_table(QTableWidget(), ["교과", "1학기", "2학기", "받은 과목(주당 시간)"], True)
        head_tips(self.recv, {1: "1학기에 교양·진로 배정으로 받은 주당 시간 합", 2: "2학기에 받은 주당 시간 합",
                              3: "과목(학년-학기) 시간 — 사회·과학은 교과 공통 줄(사회(공통)·과학(공통))로 받음"})
        split = QSplitter(Qt.Horizontal)
        split.addWidget(self.at)
        rbox = QWidget()
        rl = QVBoxLayout(rbox)
        rl.setContentsMargins(0, 0, 0, 0)
        rl.setSpacing(2)
        rt = QLabel("교과별로 받은 교양·진로 시수")
        rt.setStyleSheet(f"color:{TITLE};")
        rl.addWidget(rt)
        rl.addWidget(self.recv, 1)
        split.addWidget(rbox)
        split.setStretchFactor(0, 3)
        split.setStretchFactor(1, 2)
        self.v.addWidget(split, 3)
        self.libsum = QLabel()
        self.libsum.setWordWrap(True)
        self.libsum.setStyleSheet(f"background:{COL['lib']};border-radius:6px;padding:5px;")
        self.v.addWidget(self.libsum)
        g = QGroupBox("과목 시수 나누기 — 한 과목을 수석·진로전담·다른 교과 교사가 시간 단위로 나눠 맡기(나머지는 원래 교과에 남음)")
        gv = QVBoxLayout(g)
        hb = QHBoxLayout()
        hb.addWidget(button("＋ 과목 시수 나누기…", self.take, primary=True))
        hb.addWidget(button("고른 과목 고치기…", self.edit_take, tip="표에서 줄을 두 번 눌러도 됩니다"))
        hb.addWidget(button("고른 과목 나누기 지우기", self.del_take))
        hb.addStretch()
        self.splab = QLabel()
        hb.addWidget(self.splab)
        gv.addLayout(hb)
        self.st = setup_table(QTableWidget(), ["학년", "학기", "과목", "원래 교과", "과목 시수", "나눠 맡은 교사(주당 시간)", "원래 교과에\n남는 시간"], True)
        self.st.itemDoubleClicked.connect(lambda it: self.edit_take())
        gv.addWidget(self.st)
        self.v.addWidget(g, 2)

    def refresh(self):
        p = self.project
        sc0 = self.app.project.scenarios[0] if self.app.project.scenarios else None
        if sc0 and sc_has_delta(sc0):
            self.plan_lab.setText("자동 배정은 ⑥ 정원 조정 후 교사 수 기준입니다(⑥에서 증감을 바꾸면 '자동' 과목이 바로 다시 나뉨).")
            self.plan_lab.show()
        else:
            self.plan_lab.hide()
        libs = [r for r in p.rows if is_liberal_row(r) and r["include"]]
        # 처음 한 번만(교양·진로 배정 기록이 아예 없을 때) 자동 배정 — [전체 비우기]로 비운 뒤에는 다시 채우지 않음
        if libs and all(str(r["id"]) not in p.alloc for r in libs) and auto_assign_eligible(p):
            n = auto_assign(p)
            if n:
                self.app.changed()
                self.app.cheer(f"교양·진로 {n}과목을 자동으로 배정했습니다(진로전담·수석 제외). 필요하면 [직접 고치기]로 고칩니다.")
        libs.sort(key=lambda r: (0 if r.get("career") else 1, r["grade"], r["sem"]))
        self.at.setRowCount(len(libs))
        for i, r in enumerate(libs):
            c = row_calc(p, r)
            unit, parts = alloc_of(p, r["id"])
            a = p.alloc.get(str(r["id"])) or {}
            left = c["h_actual"] - sum(alloc_taken(p, r, c)["actual"].values())
            band = COL["career"] if r.get("career") else P1
            self.at.setItem(i, 0, item(r["id"], data=r["id"]))
            self.at.setItem(i, 1, item(r["grade"]))
            self.at.setItem(i, 2, item(r["sem"]))
            self.at.setItem(i, 3, item(("★ " if r.get("career") else "") + r["name"], align=Qt.AlignLeft, bg=band, bold=True))
            self.at.setItem(i, 4, item(c["actual"]))
            self.at.setItem(i, 5, item(c["h_actual"]))
            self.at.setItem(i, 6, item(" · ".join(f"{k} {fmt(v)}" for k, v in parts.items()) or "(아직 없음)", align=Qt.AlignLeft, fg=None if parts else COL["bad"]))
            self.at.setItem(i, 7, item(("자동" if a.get("auto") else "직접") if parts else "-", bg=P0 if a.get("auto") else (P0 if parts else None)))
            bad = left > 1e-9
            self.at.setItem(i, 8, item(left if bad else "0 ✔", fg=COL["bad"] if bad else COL["ok"], bg=P0 if bad else None, bold=True))
        self.at.resizeColumnsToContents()
        self.at.setColumnWidth(6, max(self.at.columnWidth(6), 320))
        _agg, libh = aggregate_full(p)
        got = [(b["name"], libh[b["name"]]["actual"]) for b in p.buckets if sum(libh.get(b["name"], {"actual": [0, 0]})["actual"]) > 1e-9]
        self.libsum.setText("교과별로 받은 교양·진로 시수(1학기/2학기)  " + "  ·  ".join(f"{n} {fmt(v[0])}/{fmt(v[1])}" for n, v in got) if got else
                            "교양·진로 배정이 아직 없습니다.")
        self.libsum.hide()                    # 오른쪽 요약 표로 대신 보여 줌
        self.fill_recv(p)
        rows = []
        for r in p.rows:
            if is_liberal_row(r):
                continue
            unit, parts = alloc_of(p, r["id"])
            if not parts:
                continue
            c = row_calc(p, r)
            taken = alloc_taken(p, r, c)["actual"]
            rows.append((r, c, taken))
        self.st.setRowCount(len(rows))
        for i, (r, c, taken) in enumerate(rows):
            who = " · ".join(f"{k} {fmt(round(v, 1))}" for k, v in taken.items())
            vals = [r["grade"], r["sem"], r["name"], r["dept"], c["h_actual"], who, round(c["h_actual"] - sum(taken.values()), 1)]
            for j, v in enumerate(vals):
                self.st.setItem(i, j, item(v, data=r["id"] if j == 0 else None, align=Qt.AlignLeft if j in (2, 5) else Qt.AlignCenter))
        self.st.resizeColumnsToContents()
        sp = []
        agg = aggregate(p)
        for b in p.buckets:
            if b["kind"] == "special":
                tn = float(p.teachers.get(b["name"], 0) or 0)
                sp.append(f"{b['name']} {fmt(tn)}명 · {fmt(agg[b['name']]['actual'][0])}/{fmt(agg[b['name']]['actual'][1])}시간")
        self.splab.setText("  |  ".join(sp))

    def fill_recv(self, p):
        """교과(받는 쪽)별 1학기·2학기 시간 합과 과목별 내역"""
        by = {}
        for r in sorted([x for x in p.rows if is_liberal_row(x) and x["include"]], key=lambda x: (x["grade"], x["sem"], x["id"])):
            taken = alloc_taken(p, r)["actual"]
            for b, h in taken.items():
                if h <= 1e-9:
                    continue
                d = by.setdefault(b, {"s": [0.0, 0.0], "lst": []})
                d["s"][0 if r["sem"] == 1 else 1] += h
                d["lst"].append(f"{r['name']} {r['grade']}-{r['sem']} {fmt(round(h, 1))}")
        order = [b["name"] for b in p.buckets]
        names = sorted(by, key=lambda n: order.index(n) if n in order else 999)
        self.recv.setRowCount(len(names) + 1)
        for i, n in enumerate(names):
            d = by[n]
            self.recv.setItem(i, 0, item(n, align=Qt.AlignLeft, bg=COL["special"] if p.bucket(n) and p.bucket(n)["kind"] == "special" else None))
            self.recv.setItem(i, 1, item(round(d["s"][0], 1) if d["s"][0] else ""))
            self.recv.setItem(i, 2, item(round(d["s"][1], 1) if d["s"][1] else ""))
            self.recv.setItem(i, 3, item(" · ".join(d["lst"]), align=Qt.AlignLeft, tip="\n".join(d["lst"])))
        t1 = sum(d["s"][0] for d in by.values())
        t2 = sum(d["s"][1] for d in by.values())
        k = len(names)
        for c, v in enumerate(["합계", round(t1, 1), round(t2, 1), ""]):
            it = item(v, align=Qt.AlignLeft if c == 0 else Qt.AlignCenter, bg=COL["total"])
            self.recv.setItem(k, c, it)
        self.recv.resizeColumnsToContents()
        self.recv.setColumnWidth(0, min(self.recv.columnWidth(0), 120))

    def current_rid(self):
        r = self.at.currentRow()
        return self.at.item(r, 0).data(Qt.UserRole) if r >= 0 and self.at.item(r, 0) else None

    def auto(self):
        d = AutoAssignDialog(self, self.project)
        if d.exec() != QDialog.Accepted:
            return
        p = self.project
        p.auto_excl = [k for k, cb in d.checks.items() if not cb.isChecked()]     # ⑥에서 다시 나눌 때도 같은 교과를 뺌
        self.app.project.sem_w = p.sem_w = d.bal.value()                           # 그 학기 부담 보조 무게(⑥ 재배정도 같게)
        self.app.project.auto_excl = p.auto_excl
        if d.fresh.isChecked():
            clear_liberal(p)
        n = auto_assign(p, d.eligible(), keep_manual=d.keep.isChecked(), keep_special=d.keep.isChecked())
        self.app.changed()
        self.refresh()
        self.app.cheer(f"{n}과목을 {'모두 비우고 다시' if d.fresh.isChecked() else '자동'} 배정했습니다. {random.choice(SUCCESS)}")

    def clear_all(self):
        if QMessageBox.question(self, "전체 비우기", "교양·진로 배정을 모두 비울까요?\n(과목 시수 나누기는 그대로 둡니다. 비운 뒤 [자동 배정]으로 다시 나눌 수 있습니다.)") != QMessageBox.Yes:
            return
        n = clear_liberal(self.project)
        self.app.changed()
        self.refresh()
        self.app.cheer(f"{n}과목의 배정을 비웠습니다.")

    def edit(self):
        rid = self.current_rid()
        if rid is None:
            QMessageBox.information(self, "직접 고치기", "표에서 과목 줄을 고르세요.")
            return
        d = AllocDialog(self, self.project, self.project.row_by_id(rid))
        if d.exec() == QDialog.Accepted:
            self.project.alloc[str(rid)] = d.result()
            self.app.changed()
            self.refresh()

    def clear_one(self):
        rid = self.current_rid()
        if rid is not None:
            self.project.alloc[str(rid)] = {"unit": "반", "parts": {}, "auto": False}
            self.app.changed()
            self.refresh()
        else:
            QMessageBox.information(self, "비우기", "표에서 비울 과목 줄을 고르세요. 모두 비우려면 [전체 비우기].")

    def take(self, rid=None):
        p = self.project
        if not [r for r in p.rows if r["include"] and not is_liberal_row(r)]:
            QMessageBox.information(self, "과목 시수 나누기", "먼저 ②에서 편제표를 읽으세요.")
            return
        d = SplitDialog(self, p, rid)
        if d.exec() != QDialog.Accepted or d.row() is None:
            return
        res = d.result()
        rid = d.row()["id"]
        if res["parts"]:
            p.alloc[str(rid)] = res
        else:
            p.alloc.pop(str(rid), None)
        self.app.changed()
        self.refresh()

    def picked_take(self):
        r = self.st.currentRow()
        return self.st.item(r, 0).data(Qt.UserRole) if r >= 0 and self.st.item(r, 0) else None

    def edit_take(self):
        rid = self.picked_take()
        if rid is None:
            QMessageBox.information(self, "과목 시수 나누기", "아래 표에서 고칠 과목 줄을 고르세요.")
            return
        self.take(rid)

    def del_take(self):
        rid = self.picked_take()
        if rid is None:
            return
        self.project.alloc.pop(str(rid), None)
        self.app.changed()
        self.refresh()


# ============================================================
# ⑤ 현재 시수
# ============================================================
def summary_table_rows(project, teachers=None):
    """(줄 종류, 교과, 보이는 교과, 담당, 교사 수, 시수, 1인, 교양·진로 시수, 1인 교양·진로)"""
    lines, tot, specials = summary(project, teachers)
    out = []
    for ln in lines:
        kind = ln["kind"]
        if kind == "normal":
            kind = "detail" if ln["level"] == "detail" else "simple"
        out.append((kind, ln["dept"], ln["dept"] if ln["level"] == "dept" else "", ln["name"], ln.get("teachers"), ln["hours"],
                    ln.get("per"), ln.get("lib"), ln.get("lib_per")))
    out.append(("total", "", "전체", "(진로전담·수석교사 제외)", tot["teachers"], {k: tot[k] for k in BASES}, tot["per"], tot["lib"], tot["lib_per"]))
    for sp in specials:
        out.append(("special", "", "평균 제외", sp["name"], sp["teachers"], sp["hours"], sp["per"], sp["lib"], sp["lib_per"]))
    al = tot["all"]
    out.append(("total_all", "", "전체", "(진로전담·수석교사 포함)", al["teachers"], {k: al[k] for k in BASES}, al["per"], al["lib"], al["lib_per"]))
    return out


def row_bg(project, kind, dept):
    if kind == "subtotal":
        return BG
    if kind in ("total", "total_all"):
        return COL["total"]
    if kind == "special":
        return COL["special"]
    if kind in ("common", "pending"):
        return COL["gray"]
    return None


def hot_list(rows, basis):
    out = []
    for r in rows:
        kind, name, per = r[0], r[3], r[6]
        if per and kind in ("simple", "detail", "subtotal"):
            for i, s in enumerate(("1학기", "2학기")):
                if per[basis][i] > HIGH + 1e-9:
                    out.append(f"{name if kind != 'subtotal' else r[1]} {s} {fmt(round(per[basis][i], 1))}")
    return out


for _n in ("auto", "clear_all", "edit", "clear_one", "take", "edit_take", "del_take"):
    setattr(LiberalPage, _n, _plan_edit(getattr(LiberalPage, _n)))


class ScoreBoard(QFrame):
    """우상단 전광판: 진로전담·수석교사를 뺀 전체 평균 시수(1학기·2학기·전체)"""
    CAPS = ("1학기", "2학기", "평균", "교사 수")

    def __init__(self, title=f"평균 시수 ({EXCL})"):
        super().__init__()
        self.setObjectName("board")
        # 다른 상자와 같은 규칙: 바탕 P0 옆 한 단계(P1), 1px 선, 글씨는 제목·보조·경고 색
        self.setStyleSheet(f"QFrame#board{{background:{P1};border:1px solid {LINE};border-radius:10px;}}"
                           "QFrame#board QLabel{background:transparent;border:0;}")
        self.setToolTip("진로전담·수석교사를 뺀 전체 시수 ÷ 그 교사 수(교사 수 = 정교사 + 정원외 기간제, 증감 포함). 19시간을 넘으면 경고 색")
        v = QVBoxLayout(self)
        v.setContentsMargins(12, 3, 12, 3)
        v.setSpacing(0)
        self.title = QLabel(title)
        self.title.setTextFormat(Qt.RichText)
        self.title.setStyleSheet(f"color:{SUB};font-size:11pt;")
        v.addWidget(self.title)
        h = QHBoxLayout()
        h.setSpacing(10)
        self.nums, self.subs = [], []
        for cap in self.CAPS:
            c = QVBoxLayout()
            c.setSpacing(0)
            lc = QLabel(cap)
            lc.setStyleSheet(f"color:{SUB};font-size:11pt;")
            ln = QLabel("—")
            ln.setMinimumWidth(78)                 # 큰 숫자(예: 19.1)가 잘리지 않게
            ln.setStyleSheet(f"color:{TITLE};font-size:22pt;")
            ls = QLabel("")
            ls.setStyleSheet(f"color:{SUB};font-size:10pt;")
            for w_ in (lc, ln, ls):
                w_.setAlignment(Qt.AlignCenter)
                c.addWidget(w_)
            h.addLayout(c)
            self.nums.append(ln)
            self.subs.append(ls)
        v.addLayout(h)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Maximum)      # 숫자가 잘리지 않게 내용 폭 그대로

    def set(self, vals, prev=None, tn=None, tn_prev=None):
        """vals = (1학기, 2학기, 전체 평균); prev가 있으면 작은 글씨로 '지금 값 (차이)'. tn = 교사 수(증감 포함)"""
        self.nums[3].setText("—" if tn is None else f"{fmt(round(tn, 1))}")
        self.nums[3].setStyleSheet(f"color:{TITLE};font-size:22pt;")
        if tn_prev is not None and tn is not None:
            d = tn - tn_prev
            self.subs[3].setText(f"지금 {fmt(round(tn_prev, 1))}  ({'0' if abs(d) < 1e-9 else f'{d:+g}'})")
        else:
            self.subs[3].setText("")
        for i in range(3):
            v = vals[i] if vals else None
            self.nums[i].setText("—" if v is None else f"{v:.1f}")
            hot = v is not None and v > HIGH + 1e-9
            self.nums[i].setStyleSheet(f"color:{WARN if hot else TITLE};font-size:22pt;")
            if prev and v is not None and prev[i] is not None:
                d = v - prev[i]
                self.subs[i].setText(f"지금 {prev[i]:.1f}  ({'0.0' if abs(d) < 0.05 else f'{d:+.1f}'})")
            else:
                self.subs[i].setText("")
        for w_ in self.subs:
            w_.setVisible(bool(prev))


def board_vals(per, basis):
    if not per:
        return None
    a, b = per[basis]
    return (a, b, (a + b) / 2)


KIND_BG = {"공통": COL["gray"], "교양": COL["lib"], "진로(창체)": COL["career"], "나눠 받음": P0, "미배정": HOT_BG}


class DeptDetail(QWidget):
    """⑤ 현재 시수 — 교과별 세부 시수 탭: 교과를 고르면 학년·학기별 과목 수·시수 요약과 과목 목록을 보여 준다"""
    SUM_HEAD = ["구분", "1학기\n계", "2학기\n계", "두 학기\n평균"] + [f"{g}학년\n{s_}학기" for g, s_ in GS]
    G0 = 4          # 학년·학기 칸이 시작하는 열
    LIST_HEAD = ["교과", "구분", "담당(세부)", "학년", "학기", "과목", "학점", "반수", "주당\n시수", "비고"]

    def __init__(self, page):
        super().__init__()
        self.page = page
        v = QVBoxLayout(self)
        v.setContentsMargins(4, 4, 4, 4)
        h = QHBoxLayout()
        h.addWidget(QLabel("교과"))
        self.dept = QComboBox()
        self.dept.setMinimumWidth(150)
        self.dept.setFocusPolicy(Qt.StrongFocus)
        self.dept.currentIndexChanged.connect(self.fill)
        h.addWidget(self.dept)
        h.addWidget(QLabel("학년"))
        self.grade = QComboBox()
        self.grade.addItems(["전체", "1", "2", "3"])
        self.grade.setFocusPolicy(Qt.StrongFocus)
        self.grade.currentIndexChanged.connect(self.fill)
        h.addWidget(self.grade)
        h.addWidget(QLabel("보기"))
        self.view = QComboBox()
        self.view.addItems(["요약과 목록", "요약만", "목록만"])
        self.view.setFocusPolicy(Qt.StrongFocus)
        self.view.setToolTip("화면이 좁으면 요약만·목록만으로 크게 봅니다")
        self.view.currentIndexChanged.connect(self.apply_view)
        h.addWidget(self.view)
        self.info = QLabel()
        self.info.setTextFormat(Qt.RichText)
        self.info.setWordWrap(True)
        h.addWidget(self.info, 1)
        v.addLayout(h)
        self.info.setToolTip("실제 운영 반수 기준 · 칸 = 과목 수·주당 시수. 공통 과목(통합사회·통합과학 등)은 교과 계에서만 계산하므로 따로 줄을 둡니다.\n"
                             "교양·진로(창체)는 ④에서 이 교과에 배정된 몫입니다. 반수 0·계산 제외 과목은 넣지 않습니다.")
        sp = QSplitter(Qt.Vertical)
        self.sum = setup_table(QTableWidget(), self.SUM_HEAD)
        self.sum_tips = {0: "교과 과목(사회·과학은 세부 교과별) · 공통 과목 · 나눠 받음 · 교양 · 진로(창체) · 계\n"
                            "과목 수 = 서로 다른 과목 수(한 과목을 여러 담당이 나눠 맡아도 1과목)",
                         3: "(1학기 계 + 2학기 계) ÷ 2 — 교사 1명당 평균이 아니라 교과 전체 시수"}
        head_tips(self.sum, self.sum_tips)
        self.list = setup_table(QTableWidget(), self.LIST_HEAD, True)
        self.list.setSortingEnabled(False)
        self.sum.setMinimumHeight(110)
        self.list.setMinimumHeight(150)         # 노트북 화면(1366×768)에서도 과목 목록이 보이게
        sp.addWidget(self.sum)
        sp.addWidget(self.list)
        sp.setStretchFactor(0, 0)
        sp.setStretchFactor(1, 1)
        sp.setChildrenCollapsible(False)
        self.split = sp
        self._user_split = False
        sp.splitterMoved.connect(lambda *_: setattr(self, "_user_split", True))   # 사용자가 옮긴 위치는 다시 그릴 때도 유지
        v.addWidget(sp, 1)
        self._data = []
        self._filling = False

    def apply_view(self, *_):
        i = self.view.currentIndex()
        self.sum.setVisible(i in (0, 1))
        self.list.setVisible(i in (0, 2))
        self.sum.setMaximumHeight(16777215 if i == 1 else max(110, getattr(self, "_need", 110)))

    def refresh(self):
        p = self.page.project
        self._data = dept_detail(p)
        self._per = {}
        lines, tot, specials = summary(p)
        for ln in lines:                 # 평균은 내부 키로 — 교과 '사회'와 평균 제외 담당 '사회'가 섞이지 않게
            if ln["level"] == "dept":
                self._per[("dept", ln["dept"])] = ln.get("per")
        for sp_ in specials:
            self._per[("special", sp_["name"])] = sp_.get("per")
        keep = self.dept.currentText()
        self._filling = True
        self.dept.clear()
        self.dept.addItem("전체 교과(요약)", -1)
        for i, d in enumerate(self._data):
            self.dept.addItem(d["dept"] + (" (평균 제외)" if d["special"] else ""), i)
        i = self.dept.findText(keep)
        self.dept.setCurrentIndex(i if i >= 0 else (1 if self.dept.count() > 1 else 0))
        self._filling = False
        self.fill()

    def fill(self, *_):
        if self._filling:
            return
        sel = self.dept.currentData()
        d = self._data[sel] if isinstance(sel, int) and 0 <= sel < len(self._data) else None
        dsel = d["dept"] if d else None
        gsel = self.grade.currentText()
        cols = [i for i, (g, _s) in enumerate(GS) if gsel == "전체" or str(g) == gsel]
        for i in range(len(GS)):
            self.sum.setColumnHidden(self.G0 + i, i not in cols)
        scope = "전 학년" if gsel == "전체" else f"{gsel}학년"
        for c_, t_ in ((1, "1학기 계"), (2, "2학기 계"), (3, "두 학기\n평균")):
            self.sum.setHorizontalHeaderItem(c_, QTableWidgetItem(f"{t_}\n({scope})" if c_ < 3 else f"{t_}({scope})"))
        head_tips(self.sum, {**self.sum_tips, 1: f"{scope} 1학기 주당 시수 합", 2: f"{scope} 2학기 주당 시수 합"})

        def ssum(ln, sem):          # 고른 학년만의 학기 합
            return sum(ln["cells"][gs][1] for i, gs in enumerate(GS) if i in cols and gs[1] == sem)
        if dsel is None:                 # 전체: 교과마다 계 한 줄
            rows = [(d["dept"] + (" (평균 제외)" if d["special"] else ""), "계" if not d["special"] else "특별", d["lines"][-1]) for d in self._data]
            items = [{**x, "dept": d["dept"]} for d in self._data for x in d["items"]]
            self.info.setText("교과를 고르면 세부 교과·공통 과목·교양·진로(창체)를 나눠 봅니다. "
                              f"<span style='color:{SUB}'>(실제 운영 반수 기준 · 칸 = 과목 수·주당 시수 · 합계는 {scope})</span>")
        else:
            rows = [(ln["label"], ln["kind"], ln) for ln in d["lines"]]
            items = [{**x, "dept": d["dept"]} for x in d["items"]]
            per = self._per.get(d["key"])
            last = d["lines"][-1]
            whole = (f"교사 {fmt(d['teachers'])}명" + (f" · 1인 평균 {fmt(round(per['actual'][0], 1))} / {fmt(round(per['actual'][1], 1))}시간" if per else ""))
            if gsel == "전체":
                self.info.setText(f"<b style='color:{TITLE}'>{dsel}</b> 주당 시수 1학기 {fmt(round(last['s1'], 1))} · 2학기 {fmt(round(last['s2'], 1))} · {whole}")
            else:
                self.info.setText(f"<b style='color:{TITLE}'>{dsel}</b> {gsel}학년 주당 시수 1학기 {fmt(round(ssum(last, 1), 1))} · 2학기 {fmt(round(ssum(last, 2), 1))}"
                                  f" <span style='color:{SUB}'>| 전 학년 {fmt(round(last['s1'], 1))} / {fmt(round(last['s2'], 1))}시간 · {whole}</span>")
        if gsel != "전체":
            items = [x for x in items if str(x["grade"]) == gsel]
        self.sum.setRowCount(len(rows))
        for r_, (lab, kind, ln) in enumerate(rows):
            tot_row = kind in ("계", "특별")
            bg = COL["total"] if tot_row else KIND_BG.get(kind)
            self.sum.setItem(r_, 0, item(lab, align=Qt.AlignLeft, bg=bg))
            for i, gs in enumerate(GS):
                n_, h_ = ln["cells"][gs]
                self.sum.setItem(r_, self.G0 + i, item(f"{n_}과목·{fmt(round(h_, 1))}시간" if n_ else "", bg=bg,
                                                       tip=f"{gs[0]}학년 {gs[1]}학기: {n_}과목, 주당 {fmt(round(h_, 1))}시간" if n_ else ""))
            a1, a2 = ssum(ln, 1), ssum(ln, 2)
            self.sum.setItem(r_, 1, item(round(a1, 1) if a1 else "", bg=bg))
            self.sum.setItem(r_, 2, item(round(a2, 1) if a2 else "", bg=bg))
            self.sum.setItem(r_, 3, item(round((a1 + a2) / 2, 1) if (a1 or a2) else "", bg=bg))
        self.sum.resizeColumnsToContents()
        self.sum.setColumnWidth(0, max(150, min(self.sum.columnWidth(0), 230)))
        self._need = self.sum.horizontalHeader().sizeHint().height() + self.sum.verticalHeader().length() + 6
        self.apply_view()
        if not self._user_split and self.view.currentIndex() == 0:     # 처음엔 요약을 내용만큼, 남는 높이는 목록에
            total = sum(self.split.sizes()) or 500
            top = min(self._need, max(110, total - 160))
            self.split.setSizes([top, max(160, total - top)])
        self.list.setRowCount(len(items))
        for r_, x in enumerate(items):
            bg = KIND_BG.get(x["kind"])
            vals = [x["dept"], x["kind"], x["bucket"], x["grade"], x["sem"], x["name"], x["credits"],
                    "" if x["sections"] is None else x["sections"], round(x["hours"], 1), x["note"] or (x["block"] if x["block"] not in ("학교지정", CAREER_BLOCK) else "")]
            for c_, val in enumerate(vals):
                self.list.setItem(r_, c_, item(val, align=Qt.AlignLeft if c_ in (2, 5, 9) else Qt.AlignCenter,
                                               bg=bg if c_ <= 2 else None, fg=WARN if x["kind"] == "미배정" and c_ == 1 else None))
        self.list.resizeColumnsToContents()
        self.list.setColumnWidth(5, max(150, self.list.columnWidth(5)))


class ResultPage(Page):
    HEAD = ["교과", "담당", "인원", "1학기\n교과", "1학기\n교양", "2학기\n교과", "2학기\n교양",
            "1학기\n평균", "2학기\n평균", "두 학기\n평균", "학교\n평균차", "분반\n기준", "판정", f"◀ 1학기 · {LOW}~{HIGH} · 2학기 ▶"]
    HEAD_TIP = {2: "교사 수 = 정교사 + 정원외 기간제",
                3: "1학기 교과 시수(교양 배정 몫 제외)\n사회·과학 '교과 계'에는 교과 공통(통합사회·통합과학) 시수 포함 — 공통 시수는 세부 과목에 나누지 않음",
                4: "1학기에 교양(논술 등)·진로 배정으로 받은 시수",
                5: "2학기 교과 시수(교양 배정 몫 제외)\n사회·과학 '교과 계'에는 교과 공통 시수 포함",
                6: "2학기에 교양·진로 배정으로 받은 시수",
                7: "1학기 평균 시수 = (1학기 교과 + 1학기 교양) ÷ 인원",
                8: "2학기 평균 시수 = (2학기 교과 + 2학기 교양) ÷ 인원",
                9: "1학기 평균과 2학기 평균의 평균",
                10: "이 줄의 두 학기 평균 − 학교 전체 평균(진로전담·수석 제외)\n+면 학교 평균보다 많음",
                11: "분반기준(참고): 이동수업으로 반을 늘리지 않고 '선택 인원 ÷ 분반 기준 인원'으로만 반을 만들었을 때의 평균",
                12: f"적정 = {LOW}~{HIGH}시간 · ⚠ {HIGH} 넘음 · {LOW} 미만",
                13: BAND_TIP}

    def __init__(self, app, idx):
        super().__init__(app, idx)
        self.banner = QLabel()
        self.banner.setWordWrap(True)
        self.banner.setTextFormat(Qt.RichText)
        top = QHBoxLayout()
        top.addWidget(self.banner, 1, Qt.AlignTop)
        self.board = ScoreBoard()
        top.addWidget(self.board, 0, Qt.AlignTop | Qt.AlignRight)
        self.v.addLayout(top)
        self.tabs = QTabWidget()
        w0 = QWidget()
        l0 = QVBoxLayout(w0)
        l0.setContentsMargins(2, 2, 2, 2)
        self.table = setup_table(QTableWidget(), self.HEAD, True)
        head_tips(self.table, self.HEAD_TIP)
        l0.addWidget(self.table, 1)
        self.tabs.addTab(w0, "교과별 평균 시수(학기별)")
        self.detail = DeptDetail(self)
        self.tabs.addTab(self.detail, "교과별 세부 시수")
        self.tabs.currentChanged.connect(lambda *_: self._compact())
        w = QWidget()
        wl = QVBoxLayout(w)
        wl.setContentsMargins(4, 4, 4, 4)
        self.school = QLabel()
        self.school.setWordWrap(True)
        self.school.setTextFormat(Qt.RichText)
        self.school.setStyleSheet(f"background:{WHITE};border:1px solid {LINE};border-radius:8px;padding:8px 10px;font-size:12.5pt;")
        wl.addWidget(self.school)
        self.cmp3 = setup_table(QTableWidget(), ["", "① 편제표로 계산한\n학교 전체 시수", "② 교사들이 맡은\n시수 합(겸임·강사 포함)", "①−②\n교과 안 정한 교양·진로",
                                                 f"③ 학급 수 × {STD_PER_CLASS}\n(학교 기준)", "①−③\n차이"])
        wl.addWidget(self.cmp3)
        wl.addWidget(note("아래는 학년·학기별 — 기준 시수 = 학급 수 × 학급당 학점(편제표의 학교 지정 + 선택군 이수 학점 + 진로(창체) 자동 행 학점). 총시수가 많은 만큼은 선택과목 분반(이동수업) 등으로 늘어난 시수, "
                          "적은 만큼은 제외 과목(경남온·공동 등)입니다."))
        self.base = setup_table(QTableWidget(), ["학년", "학기", "학급 수", "학급당\n학점", "기준 시수\n(학급×학급당)", "분반기준\n총시수", "실제\n총시수",
                                                 "차이\n(분반기준−기준)", "차이\n(실제−기준)"])
        self.base.setMinimumHeight(170)          # 머리글 + 최소 3줄
        wl.addWidget(self.base, 1)
        sc_ = QScrollArea()                       # 좁은 화면(125% 등)에서는 겹치지 않고 아래로 스크롤
        sc_.setWidgetResizable(True)
        sc_.setFrameShape(QFrame.NoFrame)
        sc_.setWidget(w)
        self.compare_tab = sc_
        self.tabs.addTab(sc_, "학교 전체 비교(평균·전체 시수)")
        self.cmp = setup_table(QTableWidget(), ["학년", "학기", "선택과목 수", "선택 인원 합", "분반기준 반수", "실제 운영 반수", "차이(반)",
                                                "분반기준 시수", "실제 시수", "차이(시수)"])
        self.tabs.addTab(self.cmp, "이동수업 반수")
        self.warn = QTextBrowser()
        self.tabs.addTab(self.warn, "확인할 점")
        self.v.addWidget(self.tabs, 1)
        self.total = QLabel()
        self.total.setTextFormat(Qt.RichText)
        self.total.setWordWrap(True)
        self.total.setStyleSheet(f"background:{COL['total']};border-radius:6px;padding:5px;font-size:13pt;")
        self.v.addWidget(self.total)
        self.blink = Blinker(self, self.table, self.banner)

    def refresh(self):
        p = self.project
        # 학교 기준이 바뀌었을 수 있으니 기준값이 들어간 머리글·설명을 다시 씀
        self.table.setHorizontalHeaderItem(13, QTableWidgetItem(f"◀ 1학기 · {LOW}~{HIGH} · 2학기 ▶"))
        head_tips(self.table, {12: f"적정 = {LOW}~{HIGH}시간 · ⚠ {HIGH} 넘음 · {LOW} 미만", 13: BAND_TIP})
        self.cmp3.setHorizontalHeaderItem(4, QTableWidgetItem(f"③ 학급 수 × {STD_PER_CLASS}\n(학교 기준)"))
        rows = summary_table_rows(p)
        _l0, tot0, _s0 = summary(p)
        school_avg = avg2(tot0["per"]["actual"]) if tot0["per"] else None
        self.board.set(board_vals(tot0["per"], "actual"), tn=tot0["teachers"])
        self.board.title.setText(f"평균 시수 ({EXCL})")
        self.table.setRowCount(len(rows))
        for i, (kind, dept, d_show, name, tn, hours, per, lib, lper) in enumerate(rows):
            bg = row_bg(p, kind, dept)
            bold = kind in ("subtotal", "total")
            lab = dept_color(p, dept) if kind in ("simple", "detail", "subtotal") else bg
            self.table.setItem(i, 0, item(d_show, bg=lab, bold=True))
            self.table.setItem(i, 1, item(name if kind != "subtotal" else "(교과 계)", align=Qt.AlignLeft, bg=(dept_next(p, dept) or bg) if kind in ("simple", "detail", "subtotal") else bg, bold=bold))
            self.table.setItem(i, 2, item(tn if kind not in ("common", "pending") else "—", bg=bg, bold=bold))
            for s_ in (0, 1):
                own_h = hours["actual"][s_]
                own_l = (lib or {}).get("actual", [0, 0])[s_]
                h_, l_ = own_h, own_l
                if kind == "common":
                    tip = "통합사회·통합과학 등 교과 공통 과목 시수 — 세부 교과에 나누지 않고 '교과 계'에서만 계산"
                elif kind == "subtotal":
                    tip = "교과 계 = 세부 과목 시수 + 교과 공통 시수(통합사회·통합과학 등)"
                else:
                    tip = "교과 시수(교양 배정 몫 제외)"
                self.table.setItem(i, 3 + 2 * s_, item(round(h_ - l_, 1), bg=bg, bold=bold, tip=tip))
                self.table.setItem(i, 4 + 2 * s_, item(round(l_, 1) if l_ else "", bg=bg,
                                                       tip=tip if kind == "common" else "교양(논술 등) 배정으로 받은 시수"))
            if per:
                s1, s2 = per["actual"]
                for j, v, s_ in ((7, s1, 0), (8, s2, 1), (9, avg2(per["actual"]), None)):
                    tip = "(1학기 교과 + 1학기 교양) ÷ 교사 수" if s_ == 0 else ("(2학기 교과 + 2학기 교양) ÷ 교사 수" if s_ == 1 else "1학기와 2학기의 평균")
                    self.table.setItem(i, j, item(round(v, 1), bg=per_bg(v) or bg, bold=True, tip=tip))
                dv = avg2(per["actual"]) - school_avg if school_avg is not None else None
                self.table.setItem(i, 10, item("" if dv is None or kind == "total" else change_text(dv), bg=change_bg(dv, bg) if kind != "total" else bg,
                                               tip=f"이 줄의 두 학기 평균 − 학교 전체 평균({fmt(round(school_avg or 0, 1))}시간, 진로전담·수석 제외). +면 학교 평균보다 많음"))
                self.table.setItem(i, 11, item(round(avg2(per["calc"]), 1), bg=bg, fg=SUB,
                                               tip="이동수업으로 반을 늘리지 않고 선택 인원 ÷ 분반 기준 인원으로만 반을 만들었을 때의 평균(참고)"))
                jt, jc = judge(s1, s2)
                self.table.setItem(i, 12, item(jt, fg=jc, bg=bg, bold=True))
            else:
                for j in range(7, 13):
                    self.table.setItem(i, j, item("", bg=bg))
            self.table.setItem(i, 13, band_item(per, lper, "actual", BAR_DETAIL if kind == "detail" else None) if kind not in ("common", "pending") else item(""))
        self.table.resizeColumnsToContents()
        for c in range(3, 12):
            self.table.setColumnWidth(c, min(self.table.columnWidth(c), 64))
        self.table.setColumnWidth(1, min(self.table.columnWidth(1), 116))
        self.table.setColumnWidth(13, max(180, self.table.columnWidth(13)))
        hot = hot_list(rows, "actual")
        self.blink.hot = bool(hot)
        if hot:
            self.banner.setText(f"⚠ {HIGH}시간 넘는 교과(학기) {len(hot)}건: " + " · ".join(hot[:8]) + (f" 외 {len(hot) - 8}건" if len(hot) > 8 else "") + "  — 정원 조정(⑥)에서 바꿔 보세요.")
            self.banner.show()
        else:
            self.banner.setText(f"{HIGH}시간 넘는 교과가 없습니다. 잘 맞습니다.")
            self.banner.setStyleSheet(f"background:{P0};color:{SUB};border:1px solid {P0};border-radius:8px;padding:6px;font-weight:normal;")
        fit_label(self.banner)
        _l, tot, _s = summary(p)
        rows_b, tb = baseline_compare(p)
        av = {k: (tb[1][k] + tb[2][k]) / 2 for k in tb[1]}
        sc3 = school_compare(p)
        if tot["per"]:
            al = tot["all"]
            alp = al["per"]["actual"] if al["per"] else [0, 0]
            self.total.setText(f"학교 전체 평균 — {EXCL} {fmt(tot['teachers'])}명: 1학기 {fmt(round(tot['per']['actual'][0], 1))} · 2학기 {fmt(round(tot['per']['actual'][1], 1))} · "
                               f"평균 {fmt(round(avg2(tot['per']['actual']), 1))}시간  |  진로전담·수석 포함 {fmt(al['teachers'])}명: 1학기 {fmt(round(alp[0], 1))} · "
                               f"2학기 {fmt(round(alp[1], 1))} · 평균 {fmt(round(avg2(alp), 1))}시간  |  "
                               f"전체 시수 1학기 {fmt(round(sc3[1]['total'], 1))} · 2학기 {fmt(round(sc3[2]['total'], 1))} vs 학급 수 × {STD_PER_CLASS} = {fmt(sc3['avg']['base30'])} "
                               f"(차이 {sc3[1]['total'] - sc3[1]['base30']:+g} · {sc3[2]['total'] - sc3[2]['base30']:+g})")
        else:
            self.total.setText("① 학교 정보에서 교사 수를 넣으면 평균 시수가 나옵니다.")
        a_ = sc3["avg"]
        if a_["avg"] is not None:
            self.school.setText(f"<span style='font-size:14pt'>학교 전체 평균({EXCL}, {fmt(a_['teachers'])}명) — "
                                f"1학기 <b>{fmt(round(sc3[1]['avg'], 1))}</b> · 2학기 <b>{fmt(round(sc3[2]['avg'], 1))}</b> · 두 학기 평균 <b>{fmt(round(a_['avg'], 1))}</b>시간</span><br>"
                                "교과별 '학교 평균과 차이'는 이 평균과 비교한 값입니다(+면 학교 평균보다 많음).")
        else:
            self.school.setText("① 학교 정보에서 교사 수를 넣으면 학교 전체 평균이 나옵니다.")
        self.cmp3.setRowCount(3)
        for i, (key, lab) in enumerate(((1, "1학기"), (2, "2학기"), ("avg", "두 학기 평균"))):
            t = sc3[key]
            vals = [lab, round(t["total"], 1), round(t["teacher"], 1), round(t["pending"], 1), round(t["base30"], 1), t["total"] - t["base30"]]
            for j, v in enumerate(vals):
                fg = None
                if j == 5:
                    fg = COL["bad"] if v > 1e-9 else (SUB if v < -1e-9 else None)
                    v = f"{v:+.1f}" if abs(v) > 1e-9 else "0"
                self.cmp3.setItem(i, j, item(v, bg=COL["total"] if key == "avg" else None, fg=fg,
                                             tip={1: "모든 과목의 실제 운영 시수 합(학점 × 반수)", 2: "교과·교과 공통·진로전담·수석이 맡은 시수 합",
                                                  3: "④에서 아직 교과를 정하지 않은 교양·진로 시수", 4: f"3개 학년 학급 수 {p.cls_total()} × {STD_PER_CLASS}"}.get(j, "")))
        self.cmp3.resizeColumnsToContents()
        fit_height(self.cmp3, max_h=170)
        data = []
        for x in rows_b:
            data.append((x["grade"], x["sem"], x["classes"], x["per_class"], x["base"], x["calc"], x["actual"], x["calc"] - x["base"],
                         x["actual"] - x["base"]))
        for s in (1, 2):
            t = tb[s]
            data.append((f"{s}학기 계", "", p.cls_total(), "", t["base"], t["calc"], t["actual"], t["calc"] - t["base"], t["actual"] - t["base"]))
        data.append(("학기 평균", "", p.cls_total(), "", av["base"], av["calc"], av["actual"], av["calc"] - av["base"], av["actual"] - av["base"]))
        self.base.setRowCount(len(data))
        for i, rowv in enumerate(data):
            tot_row = isinstance(rowv[0], str)
            for j, v in enumerate(rowv):
                fg = None
                if j in (7, 8) and isinstance(v, (int, float)):
                    fg = COL["bad"] if v > 1e-9 else (SUB if v < -1e-9 else None)
                    v = f"{v:+.1f}" if abs(v) > 1e-9 else "0"
                bg = COL["total"] if tot_row else (sem_color(rowv[0], rowv[1]) if j < 2 else None)
                self.base.setItem(i, j, item(v, bg=bg, fg=fg, bold=tot_row or j in (4, 6, 8)))
        self.base.resizeColumnsToContents()
        cmp = move_compare(p)
        self.cmp.setRowCount(len(cmp))
        for i, m in enumerate(cmp):
            vals = [m["grade"], m["sem"], m["count"], m["students"], m["calc"], m["actual"], m["actual"] - m["calc"], m["h_calc"], m["h_actual"], m["h_actual"] - m["h_calc"]]
            for j, v in enumerate(vals):
                self.cmp.setItem(i, j, item(v, fg=COL["bad"] if j in (6, 9) and v > 0 else None, bg=sem_color(m["grade"], m["sem"]) if j < 2 else None))
        self.cmp.resizeColumnsToContents()
        w = warnings(p)
        self.warn.setHtml("<br>".join(f"⚠ {x}" for x in w) if w else "확인할 점이 없습니다 ✔")
        self.tabs.setTabText(self.tabs.indexOf(self.warn), f"확인할 점 ({len(w)})")
        self.detail.refresh()
        self._compact()

    def _compact(self):
        """교과별 세부 시수·학교 전체 비교 탭에서는 위 경고 띠·전광판과 아래 합계 줄을 숨겨 표를 넓게(노트북·125% 배율 대비)"""
        on = self.tabs.currentWidget() in (self.detail, getattr(self, "compare_tab", None))   # 두 탭은 같은 요약을 표로 보여 줌
        for w_ in (self.board, self.banner, self.total):
            w_.setVisible(not on)


# ============================================================
# ⑥ 정원 조정
# ============================================================
class AdjustPage(Page):
    HEAD = ["교과", "담당", "현재\n정교사", "정교사\n증감", "기간제\n(명)", "조정 후\n인원",
            "1학기\n교과", "1학기\n교양", "1학기\n평균", "2학기\n교과", "2학기\n교양", "2학기\n평균",
            "평균\n(교과)", "평균\n(+교양)", "조정\n변화", "학교\n평균차", "◀ 1학기 · 2학기 ▶",
            "1학기\n기간제", "2학기\n기간제"]
    HEAD_TIP = {2: "현재 정교사 수(① 학교 정보에서 넣은 값). 기간제는 오른쪽 '기간제' 칸에 따로 셈", 3: "정교사 늘리기(+)·줄이기(−)",
                4: "이 안의 정원외 기간제(1년) 인원 — 처음에는 지금 기간제 수가 들어 있고, 늘리거나 줄여서 바꿈",
                5: "조정 후 교사 수 = 현재 정교사 + 정교사 증감 + 기간제 + 0.5 × 학기 기간제\n(마우스를 올리면 1학기·2학기 교사 수)",
                17: "1학기만 근무하는 기간제 인원 — 처음에는 ① 학교 정보 값. 교사 수에는 0.5명, 1학기 계산에는 1명으로 셈",
                18: "2학기만 근무하는 기간제 인원 — 처음에는 ① 학교 정보 값. 교사 수에는 0.5명, 2학기 계산에는 1명으로 셈",
                6: "1학기 교과 시수 합계(나누지 않은 값, 교양 배정 몫 제외)\n사회·과학 '교과 계'에는 교과 공통 시수 포함",
                7: "1학기에 교양(논술 등)·진로 배정으로 받은 시수 합계(나누지 않은 값)\n증감이 있으면 ④에서 '자동'으로 나눈 교양·진로를 조정 후 인원으로 다시 나눈 값(직접 고친 과목·진로전담/수석 몫·비워 둔 과목은 ④ 그대로)",
                8: "1학기 평균 = 1학기 교과 ÷ 조정 후 인원(교양 빼고 교과만)",
                9: "2학기 교과 시수 합계(나누지 않은 값, 교양 배정 몫 제외)\n사회·과학 '교과 계'에는 교과 공통 시수 포함",
                10: "2학기에 교양·진로 배정으로 받은 시수 합계(나누지 않은 값)\n증감이 있으면 ④에서 '자동'으로 나눈 교양·진로를 조정 후 인원으로 다시 나눈 값(직접 고친 과목·진로전담/수석 몫·비워 둔 과목은 ④ 그대로)",
                11: "2학기 평균 = 2학기 교과 ÷ 조정 후 인원(교양 빼고 교과만)",
                12: "1·2학기 평균(교과만, 교양 빼고)",
                13: "1·2학기 (교과 + 교양) ÷ 조정 후 인원의 평균",
                14: "조정으로 바뀐 두 학기 평균(교양 포함) = 조정 후 − 현재\n+면 늘어남, −면 줄어듦",
                15: "두 학기 평균(교양 포함) − 학교 전체 평균(진로전담·수석 제외)\n+면 학교 평균보다 많음",
                16: BAND_TIP}
    BAND_COL = 16
    HL = [("노랑", "#FFF59D"), ("연두", "#DDF5C8")]
    DEFAULT_MARK = (13, "#FFF59D")        # 처음 열 때: 사회·과학 교과 계의 '평균(+교양)' 칸에 노랑
    PARTS = ((3, "reg", "정교사"), (4, "tmp", "정원외 기간제"), (17, "s1", "1학기만 기간제"), (18, "s2", "2학기만 기간제"))

    def __init__(self, app, idx):
        super().__init__(app, idx)
        h = QHBoxLayout()
        h.addWidget(button("현재 값으로", self.reset_sc, tip="정교사 증감·기간제·학기 기간제를 모두 ① 학교 정보 값으로 되돌립니다"))
        self.staff = QLabel()                       # 정원 = 정교사(증감) + 기간제(증감) + 학기 기간제(교과)
        self.staff.setTextFormat(Qt.RichText)
        self.staff.setWordWrap(True)
        self.staff.setStyleSheet(f"background:{WHITE};border:1px solid {LINE};border-radius:8px;padding:5px 10px;")
        h.addWidget(self.staff, 1)
        self.r_act = QRadioButton("실제 운영")
        self.r_calc = QRadioButton("분반기준")
        self.r_act.setChecked(True)
        g2 = QButtonGroup(self)
        g2.addButton(self.r_act)
        g2.addButton(self.r_calc)
        self.r_act.toggled.connect(self.update_values)
        h.addStretch()
        top = QHBoxLayout()
        left = QVBoxLayout()
        left.addLayout(h)
        self.banner = QLabel()
        self.banner.setWordWrap(True)
        self.banner.setTextFormat(Qt.RichText)
        left.addWidget(self.banner)
        left.addStretch()
        top.addLayout(left, 1)
        self.board = ScoreBoard(f"평균 시수 ({EXCL})")
        top.addWidget(self.board, 0, Qt.AlignTop | Qt.AlignRight)
        self.v.addLayout(top)
        self.tabs = QTabWidget()
        w0 = QWidget()
        l0 = QVBoxLayout(w0)
        l0.setContentsMargins(2, 2, 2, 2)
        hl = QHBoxLayout()
        hl.addWidget(QLabel("형광펜(화면만)"))
        for nm, colr in self.HL:
            b = button(nm, lambda _=False, c=colr: self.mark(c), tip=f"고른 칸을 {nm} 형광펜으로 칠하기")
            b.setStyleSheet(f"QPushButton{{background:{HL_SHOW.get(colr, colr)};border:1px solid {LINE};border-radius:6px;padding:3px 12px;}}")
            hl.addWidget(b)
        hl.addWidget(button("지우개", lambda: self.mark(None), tip="고른 칸의 형광펜 지우기"))
        hl.addWidget(button("모두 지우기", self.clear_marks))
        hl.addStretch()
        hl.addWidget(QLabel("시수"))
        hl.addWidget(self.r_act)
        hl.addWidget(self.r_calc)
        l0.addLayout(hl)
        self.table = setup_table(QTableWidget(), self.HEAD, False)
        self.table.horizontalHeader().setSectionResizeMode(self.BAND_COL, QHeaderView.Stretch)   # 막대 칸이 남는 폭을 씀(학기 기간제 칸은 맨 오른쪽)
        self.table.installEventFilter(self)
        head_tips(self.table, self.HEAD_TIP)
        self.table.setSelectionBehavior(QAbstractItemView.SelectItems)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        l0.addWidget(self.table, 1)
        self.tabs.addTab(w0, "조정(− / +)")
        self.tabs.tabBar().hide()                    # 정원 조정은 하나뿐(여러 안 비교 없음)
        self.v.addWidget(self.tabs, 1)
        self.total = QLabel()
        self.total.setTextFormat(Qt.RichText)
        self.total.setWordWrap(True)
        self.total.setStyleSheet(f"background:{COL['total']};border-radius:6px;padding:5px;font-size:13pt;")
        self.v.addWidget(self.total)
        self.blink = Blinker(self, self.table, self.banner, self.BAND_COL)
        self.spins = {}
        self._filling = False

    def basis(self):
        return "actual" if self.r_act.isChecked() else "calc"

    def cur_sc(self):
        """정원 조정은 하나(첫 번째 안)"""
        p = self.project
        if not p.scenarios:
            p.scenarios.append({"name": "조정안", "delta": {}})
        return p.scenarios[0]

    def refresh(self):
        head_tips(self.table, {self.BAND_COL: BAND_TIP})
        self.build()

    def build(self):
        p = self.project
        rows = summary_table_rows(p)
        self._filling = True
        self.table.setRowCount(len(rows))
        self.spins = {}
        sc = self.cur_sc() or {"delta": {}}
        for i, r in enumerate(rows):
            kind, dept, d_show, name, tn = r[:5]
            bg = row_bg(p, kind, dept)
            self.fixed_cells(i, r)
            for col, part, label in self.PARTS:
                if kind in ("simple", "detail", "special"):
                    sp = QDoubleSpinBox()
                    sp.setDecimals(0 if part in self.ABS else 1)      # 기간제는 사람 수(정수) — 0.5 같은 값은 못 넣음
                    sp.setRange(0 if part in self.ABS else -self.base_of(name, "reg"), 60)   # 정교사는 지금 인원까지만 줄임
                    sp.setSingleStep(1)
                    sp.setFocusPolicy(Qt.StrongFocus)
                    if part in self.ABS:   # 기간제(1년·1학기만·2학기만)는 증감이 아니라 인원 그대로(처음 = ① 학교 정보 값)
                        b_ = self.base_of(name, part)
                        if abs(b_ - round(b_)) > 1e-9:
                            sp.setDecimals(1)
                        sp.setToolTip(f"{name} {label} 인원(지금 {fmt(b_)}명)")
                        sp.setValue(b_ + sc_delta(sc, name, part))
                    else:
                        sp.setToolTip(f"{name} {label} 증감")
                        sp.setValue(sc_delta(sc, name, part))
                    sp.setStyleSheet(self.SPIN_CSS.format(bg=P1))
                    sp.valueChanged.connect(lambda v, n=name, pt=part: self.delta_changed(n, v, pt))
                    self.table.setCellWidget(i, col, sp)
                    self.spins[(name, part)] = sp
                    sp.installEventFilter(self)
                else:
                    self.table.removeCellWidget(i, col)
                    self.table.setItem(i, col, item("", bg=bg))
        self._filling = False
        self.update_values()
        self.table.resizeColumnsToContents()
        self.table.setColumnWidth(3, 70)
        self.table.setColumnWidth(4, 70)
        for c in range(5, self.BAND_COL):
            self.table.setColumnWidth(c, min(self.table.columnWidth(c), 54))
        self.table.setColumnWidth(13, 64)
        self.table.setColumnWidth(2, min(self.table.columnWidth(2), 56))
        self.table.setColumnWidth(1, min(self.table.columnWidth(1), 116))
        self.table.setColumnWidth(0, min(self.table.columnWidth(0), 60))
        self.table.setColumnWidth(1, min(self.table.columnWidth(1), 96))
        for c in (3, 4):
            self.table.setColumnWidth(c, 56)
        for c in range(6, 13):
            self.table.setColumnWidth(c, min(self.table.columnWidth(c), 50))
        for c in (17, 18):
            self.table.setColumnWidth(c, 52)
        self.fit_band()

    BAND_MIN = 112

    def fit_band(self):
        """막대 칸: 남는 폭이 충분하면 늘려 채우고, 좁으면 최소 폭을 두고 옆으로 밀어 보기"""
        hh = self.table.horizontalHeader()
        others = sum(self.table.columnWidth(c) for c in range(self.table.columnCount()) if c != self.BAND_COL)
        avail = self.table.viewport().width() - others
        if avail >= self.BAND_MIN:
            hh.setSectionResizeMode(self.BAND_COL, QHeaderView.Stretch)
        else:
            hh.setSectionResizeMode(self.BAND_COL, QHeaderView.Interactive)
            self.table.setColumnWidth(self.BAND_COL, self.BAND_MIN)

    def eventFilter(self, obj, ev):
        if obj is getattr(self, "table", None) and ev.type() == QEvent.Resize:
            QTimer.singleShot(0, self.fit_band)
        elif ev.type() == QEvent.FocusIn and isinstance(obj, QDoubleSpinBox):
            self._last_spin = obj                 # 형광펜: 마지막으로 누른 숫자 칸
        return super().eventFilter(obj, ev)

    def staff_text(self, sc):
        """정원(진로전담·수석 제외) = 정교사(증감 교과) + 기간제(증감 교과) + 학기 기간제(교과) × 0.5"""
        p = self.project
        normal = [b["name"] for b in p.buckets if b["kind"] == "normal"]
        cnt = {n: sc_counts(p, sc, n) for n in normal}

        def chg(idx, base_fn):
            lst = []
            for n in normal:
                d = cnt[n][idx] - base_fn(n)
                if abs(d) > 1e-9:
                    lst.append(f"{n} <span style='color:{GOOD if d > 0 else WARN}'>{d:+g}</span>")
            return lst
        reg0 = sum(p.regular(n) for n in normal)
        reg1 = sum(c[0] for c in cnt.values())
        tmp0 = sum(p.temp(n) for n in normal)
        tmp1 = sum(c[1] for c in cnt.values())
        rc = chg(0, p.regular)
        tc_ = chg(1, p.temp)

        def signed(text_, d):
            return f"<span style='color:{GOOD if d > 0 else WARN}'>{text_}</span>" if abs(d) > 1e-9 else text_

        def part(label, now, new, lst):
            d = new - now
            body = f"{label} <b>{fmt(new)}</b>"
            if lst:
                body += f" <span style='color:{SUB}'>(지금 {fmt(now)}, </span>{signed(f'{d:+g}', d)}<span style='color:{SUB}'>: {' · '.join(lst)})</span>"
            return body
        txt = part("정교사", reg0, reg1, rc) + " + " + part("기간제", tmp0, tmp1, tc_)
        for i, lab in ((2, "1학기 기간제"), (3, "2학기 기간제")):
            who = [f"{n} {fmt(c[i])}" for n, c in cnt.items() if c[i] > 1e-9]
            if who:
                txt += f" + {lab} <b>{fmt(sum(c[i] for c in cnt.values()))}</b>×0.5 <span style='color:{SUB}'>({' · '.join(who)})</span>"
        total = reg1 + tmp1 + 0.5 * sum(c[2] + c[3] for c in cnt.values())
        now = sum(float(p.teachers.get(n, 0) or 0) for n in normal)
        txt = f"정원({EXCL}) <b style='color:{TITLE}'>{fmt(total)}명</b>" + (f" <span style='color:{SUB}'>(지금 {fmt(now)}, </span><span style='color:{GOOD if total > now else WARN}'>{total - now:+g}</span><span style='color:{SUB}'>)</span>" if abs(total - now) > 1e-9 else "") + " = " + txt
        sp = [b["name"] for b in p.buckets if b["kind"] == "special"]
        spc = [f"{n} {fmt(sum(sc_counts(p, sc, n)[:2]) + 0.5 * sum(sc_counts(p, sc, n)[2:]))}" for n in sp]
        if spc:
            txt += f"<br><span style='color:{SUB}'>정원 밖(평균 제외): {' · '.join(spc)}</span>"
        return txt

    def delta_changed(self, name, v, part="reg"):
        if self._filling:
            return
        sc = self.cur_sc()
        if sc is None:
            return
        key = SC_KEYS[part]
        if part in self.ABS:       # 칸에는 기간제 인원 → 저장은 지금 값(① 학교 정보)과의 차이
            if abs(v - round(v)) > 1e-9:
                QMessageBox.warning(self, "기간제 수 오류", "기간제 수는 사람 수(정수)로 넣으세요. 한 학기만 근무하는 기간제는 "
                                    "'1학기 기간제'·'2학기 기간제' 칸에 1명으로 넣으면 교사 수에 0.5명으로 셉니다.")
            v = v - self.base_of(name, part)
        if abs(v) > 1e-9:
            sc.setdefault(key, {})[name] = v
        else:
            sc.setdefault(key, {}).pop(name, None)
        self.app.changed()                   # changed()가 '자동' 교양·진로를 조정 후 인원으로 다시 나눔(④·⑤도 같이) — 한 번만
        self.update_values()

    def all_text(self, cur_rows, adj_rows, k_now, k):
        """진로전담·수석교사 포함 전체 평균(참고)"""
        kinds = [r[0] for r in cur_rows]
        if "total_all" not in kinds:
            return ""
        c, a = cur_rows[kinds.index("total_all")], adj_rows[kinds.index("total_all")]
        if not (c[6] and a[6]):
            return ""
        return f" · 진로전담·수석 포함 평균 {fmt(round(avg2(c[6][k_now]), 1))} → {fmt(round(avg2(a[6][k]), 1))}"

    def _names(self, kind, dept, name):
        if kind in ("simple", "detail", "special"):
            return [name]
        kinds_ = ("normal", "special") if kind == "total_all" else ("normal",)
        return [b["name"] for b in self.project.buckets if b["kind"] in kinds_ and (kind in ("total", "total_all") or b["dept"] == dept)]

    def reg_sum(self, kind, dept, name):
        return sum(self.project.regular(n) for n in self._names(kind, dept, name))

    def tmp_sum(self, kind, dept, name, part="tmp"):
        return sum(self.base_of(n, part) for n in self._names(kind, dept, name))

    ABS = ("tmp", "s1", "s2")      # 인원 그대로 보이는 칸(저장은 지금 값과의 차이)

    def base_of(self, name, part):
        p = self.project
        if part == "tmp":
            return p.temp(name)
        if part in ("s1", "s2"):
            return p.temp_s(name)[0 if part == "s1" else 1]
        return p.regular(name)

    def part_sum(self, sc, kind, dept, part):
        """교과 계·전체 줄의 정교사/기간제 증감 합(진로전담·수석 제외)"""
        kinds_ = ("normal", "special") if kind == "total_all" else ("normal",)
        names = [b["name"] for b in self.project.buckets if b["kind"] in kinds_ and (kind in ("total", "total_all") or b["dept"] == dept)]
        return sum(sc_delta(sc, n, part) for n in names)

    def update_values(self, *_):
        p = self.project
        sc = self.cur_sc() or {"delta": {}}
        k = self.basis()
        k_now = "actual" if self.r_act.isChecked() else "calc"
        cur_rows = summary_table_rows(p)
        adj_rows = summary_table_rows(scenario_project(p, sc))
        _ka = [r[0] for r in adj_rows]
        _ta = adj_rows[_ka.index("total")][6]
        school1 = avg2(_ta[k]) if _ta else None
        for i, (cur, adj) in enumerate(zip(cur_rows, adj_rows)):
            kind = cur[0]
            bg = row_bg(p, kind, cur[1])
            tn0, tn1 = cur[4], adj[4]
            moved = kind not in ("common", "pending") and abs((tn1 or 0) - (tn0 or 0)) > 1e-9
            if kind in ("subtotal", "total", "total_all"):
                for col, part, _l in self.PARTS:
                    d = self.part_sum(sc, kind, cur[1], part)
                    if part in self.ABS:   # 기간제 칸은 인원 합(지금 + 증감)
                        b_ = self.tmp_sum(kind, cur[1], cur[3], part)
                        self.table.setItem(i, col, item(fmt(b_ + d) if (b_ + d) or part == "tmp" else "", bg=bg, bold=True,
                                                        tip=f"{_l} 지금 {fmt(b_)}명 → {fmt(b_ + d)}명"))
                    else:
                        self.table.setItem(i, col, item(f"{d:+g}" if d else "", bg=bg, bold=True))
            if kind in ("simple", "detail", "special"):
                reg = p.regular(cur[3]) + sc_delta(sc, cur[3], "reg")
                tmp = p.temp(cur[3]) + sc_delta(sc, cur[3], "tmp")
                s1_ = p.temp_s(cur[3])[0] + sc_delta(sc, cur[3], "s1")
                s2_ = p.temp_s(cur[3])[1] + sc_delta(sc, cur[3], "s2")
                tip = f"조정 후 교사 {fmt(tn1)} = 정교사 {fmt(reg)} + 정원외 기간제 {fmt(tmp)}"
                if s1_ or s2_:
                    tsm = scenario_teachers_sem(p, sc)[cur[3]]
                    tip += (f" + 학기 기간제 0.5 × ({fmt(s1_)} + {fmt(s2_)})\n"
                            f"학기별 교사 수: 1학기 {fmt(tsm[0])}명 · 2학기 {fmt(tsm[1])}명(평균은 학기별 교사 수로 나눔)")
            else:
                tip = ""
            self.table.setItem(i, 5, item(tn1 if kind not in ("common", "pending") else "—", bg=bg, bold=moved, fg=ACCENT[6] if moved else None, tip=tip))
            p0, p1, l1 = cur[6], adj[6], adj[8]
            hrs, lib = adj[5], adj[7] or {}
            own = [None, None]
            for s_ in (0, 1):
                h_ = hrs[k][s_] if hrs else 0
                l_ = lib.get(k, [0, 0])[s_]
                c = 6 + 3 * s_
                self.table.setItem(i, c, item(round(h_ - l_, 1), bg=bg, tip=self.HEAD_TIP[c] + ("\n교과 계 = 세부 과목 + 교과 공통(통합사회·통합과학 등)" if kind == "subtotal" else "")))
                self.table.setItem(i, c + 1, item(round(l_, 1) if l_ else "", bg=bg, tip=self.HEAD_TIP[c + 1]))
                if p1:
                    own[s_] = p1[k][s_] - (l1 or {}).get(k, [0, 0])[s_]
                self.table.setItem(i, c + 2, item(round(own[s_], 1) if p1 else "", bg=bg, tip=self.HEAD_TIP[c + 2]))
            self.table.setItem(i, 12, item(round(avg2(own), 1) if p1 else "", bg=bg, tip=self.HEAD_TIP[12]))
            c1 = avg2(p1[k]) if p1 else None
            self.table.setItem(i, 13, item(round(c1, 1) if p1 else "", bg=per_bg(c1) or bg,
                                           tip=(f"1학기 {fmt(round(p1[k][0], 1))} · 2학기 {fmt(round(p1[k][1], 1))} (교양 포함 평균)" if p1 else "")))
            c0 = avg2(p0[k_now]) if p0 else None
            ch = (c1 - c0) if (c0 is not None and c1 is not None) else None
            self.table.setItem(i, 14, item(change_text(ch), bg=change_bg(ch, bg),
                                           tip=self.HEAD_TIP[14] + (f"\n지금 {fmt(round(c0, 1))} → 바꾼 뒤 {fmt(round(c1, 1))}" if ch is not None else "")))
            dv = (c1 - school1) if (c1 is not None and school1 is not None and kind != "total") else None
            self.table.setItem(i, 15, item(change_text(dv) if dv is not None else "", bg=change_bg(dv, bg) if dv is not None else bg,
                                           tip=f"{self.HEAD_TIP[15]}\n학교 평균(바꾼 뒤) {fmt(round(school1 or 0, 1))}시간"))
            self.table.setItem(i, self.BAND_COL, band_item(p1, adj[8], k, BAR_DETAIL if kind == "detail" else None) if kind not in ("common", "pending") else item(""))
        self.paint_marks(cur_rows)
        kinds = [r[0] for r in cur_rows]
        tc, ta = cur_rows[kinds.index("total")], adj_rows[kinds.index("total")]
        hot = hot_list(adj_rows, k)
        self.blink.hot = bool(hot)
        if hot:
            self.banner.setText(f"⚠ {HIGH}시간 넘는 교과(학기) {len(hot)}건: " + " · ".join(hot[:8]) + (f" 외 {len(hot) - 8}건" if len(hot) > 8 else ""))
        else:
            self.banner.setText(f"{HIGH}시간 넘는 교과가 없습니다.")
            self.banner.setStyleSheet(f"background:{P0};color:{SUB};border:1px solid {P0};border-radius:8px;padding:6px;font-weight:normal;")
        fit_label(self.banner)
        self.board.set(board_vals(ta[6], k), board_vals(tc[6], k_now), tn=ta[4], tn_prev=tc[4])
        self.staff.setText(self.staff_text(sc))
        self.board.title.setText(f"평균 시수 ({EXCL})")
        if tc[6] and ta[6]:
            dr, dt_ = self.part_sum(sc, "total", "", "reg"), self.part_sum(sc, "total", "", "tmp")
            d1_, d2_ = self.part_sum(sc, "total", "", "s1"), self.part_sum(sc, "total", "", "s2")
            self.total.setText(f"전체 교사({EXCL}) {fmt(tc[4])} → {fmt(ta[4])} ({ta[4] - tc[4]:+g}: 정교사 {dr:+g} · 기간제 {dt_:+g}"
                               + (f" · 학기 기간제 1학기 {d1_:+g}·2학기 {d2_:+g}(0.5명씩)" if (d1_ or d2_) else "") + ")"
                               + self.all_text(cur_rows, adj_rows, k_now, k)
                               + f" · 시수: {'실제 운영' if self.r_act.isChecked() else '분반기준'}"
                               + f"<br><span style='color:{SUB}'>교양·진로: ④ 배정 그대로 — ④의 '자동' 과목은 이 화면의 조정 후 교사 수로 나눔"
                                 + (f"(뺀 교과 {', '.join(p.auto_excl)})" if getattr(p, 'auto_excl', None) else "")
                                 + " · 직접 고친 과목·비워 둔 과목은 그대로</span>"
                               + (f"<br><span style='color:{WARN}'>⚠ 교사 수가 0보다 작아지는 교과: {', '.join(sc_negative(p, sc))} — 0명으로 계산합니다.</span>"
                                  if sc_negative(p, sc) else ""))
        else:
            self.total.setText("① 학교 정보에서 교사 수를 먼저 넣으세요.")


    # ---------- 형광펜 ----------
    SPIN_CSS = ("QDoubleSpinBox{{background:{bg};color:" + INK + ";min-height:0;padding:0 2px 0 4px;border:1px solid " + LINE + ";border-radius:4px;}}"
                "QDoubleSpinBox::up-button,QDoubleSpinBox::down-button{{width:14px;}}"
                "QDoubleSpinBox::up-arrow,QDoubleSpinBox::down-arrow{{width:7px;height:4px;}}")

    def fixed_cells(self, i, r):
        """앞쪽 고정 칸(교과·담당·현재 정교사) — 형광펜을 지울 때도 원래 색으로 다시 그림"""
        p = self.project
        kind, dept, d_show, name, tn = r[:5]
        bg = row_bg(p, kind, dept)
        b2 = dept_color(p, dept) if kind in ("simple", "detail", "subtotal") else bg
        self.table.setItem(i, 0, item(d_show, bg=b2, bold=True))
        self.table.setItem(i, 1, item(name if kind != "subtotal" else "(교과 계)", align=Qt.AlignLeft, bg=(dept_next(p, dept) or bg) if kind in ("simple", "detail", "subtotal") else bg, bold=kind in ("subtotal", "total"),
                                      data=self.key_of(kind, dept, name)))
        self.table.setItem(i, 2, item(self.reg_sum(kind, dept, name) if kind not in ("common", "pending") else "—", bg=bg,
                                      tip=f"정교사 {fmt(self.reg_sum(kind, dept, name))} + 기간제 {fmt(self.tmp_sum(kind, dept, name))} = 현재 교사 {fmt(tn)}" if kind not in ("common", "pending") else ""))

    @staticmethod
    def key_of(kind, dept, name):
        """형광펜 줄 이름 — 교과 계는 '사회 계'처럼 교과마다 따로"""
        return f"{dept} 계" if kind == "subtotal" else name

    def row_key(self, r):
        it = self.table.item(r, 1)
        if it is None:
            return ""
        k = it.data(Qt.UserRole)
        return k if k else it.text()

    def marks(self):
        m = self.project.marks
        if not m.get("_default_v1"):           # 처음 한 번: 사회·과학 교과 계 '평균(+교양)'에 기본 형광펜
            col, colr = self.DEFAULT_MARK
            lst = [x for x in m.get("adjust", []) if x[0] != "(교과 계)"]   # 예전 판의 이름 겹치는 표시는 버림
            have = {(x[0], x[1]) for x in lst}
            for dept, names in self.project.depts():
                if len(names) > 1 and any(self.project.bucket(n)["kind"] == "normal" for n in names) and (f"{dept} 계", col) not in have:
                    lst.append([f"{dept} 계", col, colr])
            m["adjust"] = lst
            m["_default_v1"] = True
        return m.setdefault("adjust", [])

    def mark(self, color):
        cells = {(ix.row(), ix.column()) for ix in self.table.selectedIndexes()}
        sp_last = getattr(self, "_last_spin", None)
        if not cells and sp_last is not None:      # 고른 칸이 없으면 마지막으로 누른 숫자 칸
            for r in range(self.table.rowCount()):
                for col_, _p, _l in self.PARTS:
                    if self.table.cellWidget(r, col_) is sp_last:
                        cells.add((r, col_))
        if not cells:
            QMessageBox.information(self, "형광펜", "칠할 칸을 먼저 고르세요(마우스로 끌거나 Ctrl을 누르고 여러 칸).")
            return
        keys = {(self.row_key(r), c) for r, c in cells}
        lst = [m for m in self.marks() if (m[0], m[1]) not in keys]
        if color:
            lst += [[n, c, color] for n, c in sorted(keys)]
        self.project.marks["adjust"] = lst
        self._last_spin = None
        self.app.changed()
        self.table.clearSelection()
        self.repaint_table()

    def clear_marks(self):
        self.marks()
        if self.project.marks.get("adjust"):
            self.project.marks["adjust"] = []
            self.app.changed()
            self.repaint_table()

    def repaint_table(self):
        """형광펜을 바꾼 뒤 표 전체를 다시 그림(앞쪽 칸까지 원래 색으로 되돌린 뒤 칠함)"""
        rows = summary_table_rows(self.project)
        if len(rows) != self.table.rowCount():
            self.build()
            return
        self._filling = True
        for i, r in enumerate(rows):
            self.fixed_cells(i, r)
        self._filling = False
        self.update_values()

    def paint_marks(self, rows):
        names = {self.row_key(r): r for r in range(self.table.rowCount())}
        on = {(m[0], m[1]): m[2] for m in self.marks()}
        cols = {p_: c_ for c_, p_, _l in self.PARTS}
        for (name, part), sp in self.spins.items():
            c_ = on.get((name, cols[part]))
            sp.setStyleSheet(self.SPIN_CSS.format(bg=HL_SHOW.get(c_.upper(), c_) if c_ else P1))
        for (name, col), colr in on.items():
            r = names.get(name)
            if r is None or col in cols.values() and self.table.cellWidget(r, col):
                continue
            it = self.table.item(r, col)
            if it is not None:
                it.setBackground(QColor(HL_SHOW.get(colr.upper(), colr)))

    def reset_sc(self):
        sc = self.cur_sc()
        if sc:
            for k in SC_KEYS.values():
                sc[k] = {}
            sc.pop("alloc", None)
            self.app.changed()               # changed()가 '자동' 교양·진로를 지금 인원으로 다시 나눔
            self.build()


# ============================================================
# ⑦ 엑셀 보고서
# ============================================================
class ExportPage(Page):
    def __init__(self, app, idx):
        super().__init__(app, idx)
        box = QGroupBox("엑셀 보고서 만들기")
        v = QVBoxLayout(box)
        v.addWidget(note("관리자·교과 협의회에 바로 보여 줄 수 있게 통계 위주로 만듭니다. 엑셀에서 교사 수와 정원 조정 '증감'을 바꾸면 평균 시수가 다시 계산됩니다.", INK))
        for i, line in enumerate(["요약 — 학급 수, 평균 시수(1학기·2학기·평균), 교과별 표와 그래프, 전체 시수 점검, 확인할 점",
                                  "교과별 시수 — 교과(세부)별 학기 시수, 교양·진로 배정 몫, 평균 시수(학교 기준 판정 범위를 넘으면 오류 강조색 밑줄 글씨)",
                                  "교과별 세부 — 교과마다 학년·학기별 과목 수·시수(세부 교과·공통 과목·교양·진로 따로)와 과목 목록",
                                  "정원 조정 — 교과별 정교사·기간제 증감과 학기별 평균 시수",
                                  "과목별 시수 — 학년·학기별 과목, 학점, 반수, 시수", "교양·진로 배정 — 맡은 교과, 수석·진로전담 수업",
                                  "점검 — 학급당 학점, 학급 수 × 학급당 시수 비교, 이동수업으로 늘어난 반, 1인 선택과목 수 × 학급 수와 같아지는 분반 기준 인원", "도움말 — 보는 법"]):
            lab = QLabel("·  " + line)
            lab.setStyleSheet(f"color:{SUB};padding:2px 4px;")
            v.addWidget(lab)
        h = QHBoxLayout()
        h.addWidget(button("엑셀 보고서 만들기…", self.export, primary=True))
        self.open_after = QCheckBox("만든 뒤 열기")
        self.open_after.setChecked(True)
        h.addWidget(self.open_after)
        h.addStretch()
        v.addLayout(h)
        self.v.addWidget(box)
        self.last = note("", SUB)
        self.v.addWidget(self.last)
        self.v.addStretch(1)

    def export(self):
        p = self.project
        if not p.rows:
            QMessageBox.information(self, "엑셀", "먼저 편제표를 읽으세요.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "엑셀 저장", os.path.join(self.app.last_dir(), f"교원시수_보고서_{p.settings.get('year', '')}_{now_stamp()}.xlsx"), "Excel (*.xlsx)")
        if not path:
            return
        try:
            export_excel(p, path)
        except PermissionError:
            QMessageBox.warning(self, "엑셀", "파일이 열려 있어 저장하지 못했습니다. 엑셀에서 닫고 다시 하세요.")
            return
        except Exception as exc:
            QMessageBox.critical(self, "엑셀", f"만들지 못했습니다: {exc}\n\n{traceback.format_exc()[-800:]}")
            return
        self.app.set_last_dir(path)
        self.last.setText(f"만들었습니다: {path}")
        self.app.cheer(f"보고서를 만들었습니다. {random.choice(SUCCESS)}")
        if self.open_after.isChecked():
            QDesktopServices.openUrl(QUrl.fromLocalFile(path))


# ============================================================
# 주 화면
# ============================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.project = Project()
        self.dirty = False
        self.store = QSettings(SETTINGS_ORG, SETTINGS_APP)
        outer = QWidget()
        lay = QVBoxLayout(outer)
        lay.setContentsMargins(8, 4, 8, 4)
        lay.setSpacing(4)
        self.setCentralWidget(outer)
        top = QHBoxLayout()
        top.addWidget(button("☰", lambda: self.nav.setVisible(not self.nav.isVisible()), tip="왼쪽 목록 숨기기/보이기(화면이 좁을 때)"))
        self.title = QLabel(PROGRAM)
        self.title.setStyleSheet(f"font-size:13pt;font-weight:normal;color:{TITLE};")
        top.addWidget(self.title)
        top.addStretch(1)
        hb = button("ⓘ 이 화면 설명", self.help)
        hb.setStyleSheet("")
        top.addWidget(hb)
        self.save_btn = button("저장", self.save)
        top.addWidget(self.save_btn)
        lay.addLayout(top)
        strip = QFrame()
        strip.setFixedHeight(1)
        strip.setStyleSheet(f"background:{LINE};")
        lay.addWidget(strip)
        body = QHBoxLayout()
        self.nav = NavBar(STEPS)
        self.nav.setFixedWidth(188)
        self.stack = QStackedWidget()
        body.addWidget(self.nav)
        vline = QFrame()
        vline.setFixedWidth(1)
        vline.setStyleSheet(f"background:{LINE};")
        body.addWidget(vline)
        self.split = QSplitter(Qt.Horizontal)
        self.split.addWidget(self.stack)
        self.info = QFrame()
        self.info.setObjectName("info")
        self.info.setStyleSheet(f"QFrame#info{{background:{WHITE};border:1px solid {P0};border-radius:10px;}}")
        iv = QVBoxLayout(self.info)
        ih = QHBoxLayout()
        self.info_title = QLabel("ⓘ 설명")
        self.info_title.setStyleSheet(f"font-weight:normal;font-size:13pt;color:{TITLE};border:0;")
        ih.addWidget(self.info_title, 1)
        ih.addWidget(button("닫기", self.info.hide))
        iv.addLayout(ih)
        self.info_text = QTextBrowser()
        self.info_text.setStyleSheet("border:0;background:transparent;")
        iv.addWidget(self.info_text, 1)
        self.info.setMinimumWidth(260)
        self.info.hide()
        self.split.addWidget(self.info)
        self.split.setStretchFactor(0, 1)
        body.addWidget(self.split, 1)
        lay.addLayout(body, 1)
        self.status_label = QLabel("새 작업을 시작하거나 작업 파일을 여세요.")
        self.status_label.setStyleSheet(f"color:{SUB};border-top:1px solid {LINE};padding-top:2px;")
        lay.addWidget(self.status_label)
        kinds = [HomePage, SchoolPage, CurriculumPage, MovePage, LiberalPage, ResultPage, AdjustPage, ExportPage]
        self.pages = [k(self, i) for i, k in enumerate(kinds)]
        guides = {
            1: (["학교·학급 수", "교과별 교사 수", "작년 값은 [기존 자료 불러오기]"], 2),
            2: (["[편제표 읽기] → 시트·열 확인", "학급당 학점 칩이 모두 ✔인지", "학년·교과별로 과목·담당 확인"], 3),
            3: (["[엑셀 양식 내려받기]", "선택 인원 또는 분반 수 채우기", "[엑셀 양식 읽기]"], 4),
            4: (["교양·진로 자동 배정 확인", "필요하면 직접 고치기", "과목 시수 나누기(수석·진로전담 등)"], 5),
            5: (["교과별 평균 시수·학교 평균과 차이", "판정 범위 넘는 교과 확인", "학교 전체 비교(평균·전체 시수·학급 수 × 학교 기준)"], 6),
            6: (["교과별 정교사 증감·기간제 인원 바꾸기", "학기별 변화·학교 평균과 비교", "[현재 값으로] 되돌리기"], 7),
            7: (["[엑셀 보고서 만들기]", "엑셀에서 교사 수·증감 바꿔 보기"], None),
        }
        for i, (steps, nxt) in guides.items():
            self.pages[i].add_guide(steps, nxt)
        for p in self.pages:
            if isinstance(p, (HomePage, ExportPage)):
                area = QScrollArea()
                area.setWidgetResizable(True)
                area.setFrameShape(QFrame.NoFrame)
                area.setWidget(p)
                self.stack.addWidget(area)
            else:
                self.stack.addWidget(p)
        self.nav.currentRowChanged.connect(self.nav_changed)
        self.nav.reselected.connect(lambda *_: self.refresh_current())
        self._later = QTimer(self)
        self._later.setSingleShot(True)
        self._later.setInterval(250)
        self._later.timeout.connect(self.refresh_current)
        self._cheer_timer = QTimer(self)
        self._cheer_timer.setInterval(25 * 1000)
        self._cheer_timer.timeout.connect(lambda: self.cheer())
        self._cheer_timer.start()
        self.cheer()
        self.nav.setCurrentRow(0)
        self.menus()
        self.fit_screen()
        self.update_title()

    def fit_screen(self):
        self._maximize = False
        scr = QApplication.primaryScreen()
        g = scr.availableGeometry() if scr else None
        if g is None:
            self.resize(1340, 800)
            return
        self.resize(min(1440, g.width() - 16), min(900, g.height() - 36))
        self.setMinimumSize(min(980, g.width() - 40), min(560, g.height() - 60))
        if g.width() <= 1440 or g.height() <= 820:
            self._maximize = True

    def menus(self):
        m = self.menuBar().addMenu("파일")
        for t, fn, key in (("새 작업", self.new_project, "Ctrl+N"), ("작업 파일 열기", self.open_project, "Ctrl+O"),
                           ("새 학년도 작업 만들기…", self.new_year, None),
                           ("편제표 읽기", self.read_curriculum, None), ("열 확인·다시 읽기", self.recheck_layout, None),
                           ("저장", self.save, "Ctrl+S"), ("다른 이름으로 저장", lambda: self.save(True), "Ctrl+Shift+S"),
                           ("엑셀 보고서", lambda: (self.go(7), self.pages[7].export()), "Ctrl+E"),
                           ("화면 새로 고침", lambda: (self.refresh_current(), self.status("화면을 다시 계산했습니다.")), "F5"), ("종료", self.close, None)):
            a = QAction(t, self)
            a.triggered.connect(lambda checked=False, f=fn: f())
            if key:
                a.setShortcut(QKeySequence(key))
            m.addAction(a)
        vm = self.menuBar().addMenu("보기")
        self.dark_act = QAction("다크 모드(어두운 화면)", self)
        self.dark_act.setCheckable(True)
        self.dark_act.setChecked(DARK)
        self.dark_act.triggered.connect(self.toggle_dark)
        vm.addAction(self.dark_act)
        h = self.menuBar().addMenu("도움말")
        a = QAction("이 화면 설명", self)
        a.setShortcut(QKeySequence("F1"))
        a.triggered.connect(self.help)
        h.addAction(a)
        a = QAction("프로그램 정보", self)
        a.triggered.connect(lambda: QMessageBox.information(self, "정보", f"{PROGRAM}\n빌드 {APP_BUILD} · 작업 파일 형식 {SCHEMA_VERSION}\n\n학교 교육과정 편성표로 교과별 시수와 평균 시수를 계산하는 학교 업무 보조 도구입니다. "
                                                                    "결과는 검토용이며, 교원 정원 배정은 시·도교육청 지침을 따릅니다.\n\n다수의 선의를 잊고, 소수의 악의에 흔들리지 말자."))
        h.addAction(a)

    # ---------- 공통 ----------
    def go(self, i):
        self.nav.setCurrentRow(i)

    def nav_changed(self, i):
        self.stack.setCurrentIndex(i)
        self.refresh_current()
        if self.info.isVisible():
            self.help(force=True)
        self.cheer()

    def refresh_current(self):
        apply_criteria(self.project)       # 작업마다 학교 기준(판정 범위·학급당 비교 시수)
        i = self.nav.currentRow()
        try:
            self.pages[i].refresh()
        except Exception as exc:
            self.status(f"화면을 그리다 오류: {exc}")
            traceback.print_exc()

    def refresh_later(self):
        self._later.start()

    def cheer(self, msg=None):
        """msg는 아래 상태 줄로, 문구는 왼쪽 아래 문구 패널에서 다음 것으로"""
        if msg:
            self.status(msg)
        self.nav.quote.next()

    def help(self, force=False):
        if self.info.isVisible() and not force:
            self.info.hide()
            return
        i = self.nav.currentRow()
        self.info_title.setText(f"ⓘ {STEPS[i]}")
        self.info_text.setPlainText(HELP.get(i, ""))
        self.info.show()

    def status(self, msg):
        self.status_label.setText(msg)

    def changed(self):
        try:
            reassign_auto(self.project)          # '자동' 교양·진로는 늘 ⑥ 조정 후 인원 기준으로 맞춤
        except Exception as exc:
            self.status(f"교양 자동 배정 중 오류: {exc}")
        self.dirty = True
        self.update_title()
        if self.project.rows:
            w = warnings(self.project)
            self.status(f"확인할 점 {len(w)}개 — ⑤ 현재 시수 [확인할 점] 탭" if w else "저장하지 않은 변경이 있습니다.")

    def toggle_dark(self, on):
        """다크 모드 켜기/끄기 — 설정에 저장하고 프로그램을 다시 열어 적용(작업은 저장 여부를 먼저 물음)"""
        self.store.setValue("dark_mode", bool(on))
        self.store.sync()
        r = QMessageBox.question(self, "다크 모드", f"{'다크 모드' if on else '밝은 화면'}는 프로그램을 다시 열면 적용됩니다.\n지금 다시 열까요?",
                                 QMessageBox.Yes | QMessageBox.No, QMessageBox.Yes)
        if r != QMessageBox.Yes:
            self.status("다음에 프로그램을 열 때 적용됩니다.")
            return
        if not self.confirm_discard():
            return
        path = self.project.path
        args = [os.path.abspath(sys.argv[0])] + ([path] if path and os.path.exists(path) and not self.dirty else [])
        from PySide6.QtCore import QProcess
        prog = sys.executable
        if getattr(sys, "frozen", False):
            args = args[1:]
        QProcess.startDetached(prog, args)
        self.dirty = False
        self.close()

    # ---------- 정원 조정은 하나(안 고르기 없음) ----------
    def plan(self, edit=False):
        """④ 교양 배정이 쓰는 프로젝트 — 교사 수는 ⑥ 정원 조정 후 인원(배정 사전은 같이 씀)"""
        return assign_view(self.project)

    def plan_name(self):
        return "현재"

    def sync_plans(self):
        p = self.project
        if not p.scenarios:
            p.scenarios.append({"name": "조정안", "delta": {}})
        p.active = -1

    def update_title(self):
        self.sync_plans()
        name = os.path.basename(self.project.path) if self.project.path else "새 작업"
        self.setWindowTitle(f"{PROGRAM} — {name}{' ●' if self.dirty else ''}")
        self.save_btn.setText("저장 ●" if self.dirty else "저장")

    def last_dir(self):
        return self.store.value("last_dir", os.path.expanduser("~"))

    def set_last_dir(self, path):
        self.store.setValue("last_dir", os.path.dirname(path))

    def recent_files(self):
        v = self.store.value("recent", [])
        return [x for x in (v if isinstance(v, list) else [v]) if x][:10]

    def add_recent(self, path):
        self.store.setValue("recent", ([path] + [x for x in self.recent_files() if x != path])[:10])

    def confirm_discard(self):
        if not self.dirty:
            return True
        b = QMessageBox.question(self, "저장", "저장하지 않은 변경이 있습니다. 저장할까요?", QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel)
        if b == QMessageBox.Save:
            return self.save()
        return b == QMessageBox.Discard

    # ---------- 작업 ----------
    def new_project(self):
        if not self.confirm_discard():
            return
        self.project = Project()
        self.dirty = False
        self.update_title()
        self.cheer("새 작업을 시작합니다. 학교 정보부터 입력하세요.")
        self.go(1)
        self.refresh_current()

    def new_year(self):
        """새 학년도 작업 만들기 — 전년도 파일은 그대로 두고, 학교 프로필만 가져온 새 작업을 연다"""
        d = NewYearDialog(self, self.project)
        if d.exec() != QDialog.Accepted:
            return
        if not self.confirm_discard():
            return
        old_name = os.path.basename(self.project.path) if self.project.path else "지금 작업"
        self.project = new_year_project(self.project, d.year.value(), d.keep())
        self.dirty = True
        self.update_title()
        self.go(2)
        self.refresh_current()
        QMessageBox.information(self, "새 학년도 작업",
                                f"{d.year.value()}학년도 새 작업을 만들었습니다. '{old_name}'은(는) 그대로 남아 있습니다.\n\n"
                                "다음 순서: ② [편제표 읽기]로 새 편제표 → ① 학급 수·교사 수 확인 → ③ 새 선택 인원 입력 → [저장]은 새 이름으로.\n"
                                "선택 인원·분반 수·교양 배정·정원 조정은 새 학년도 값으로 다시 넣습니다(가져오지 않음).")

    def _read_curriculum(self, path=None, sheet=None, layout=None):
        if not path:
            path, _ = QFileDialog.getOpenFileName(self, "교육과정 편성표 엑셀", self.last_dir(), "Excel (*.xlsx *.xlsm);;모든 파일 (*.*)")
            if not path:
                return None
            self.set_last_dir(path)
        if not sheet:
            try:
                d = SheetPickDialog(self, path)
            except Exception as exc:
                QMessageBox.warning(self, "편제표", f"파일을 열지 못했습니다: {exc}\n(.xls는 엑셀에서 .xlsx로 저장한 뒤 여세요)")
                return None
            if d.exec() != QDialog.Accepted:
                return None
            sheet = d.sheet()
        holder = Project()
        holder.settings = copy.deepcopy(self.project.settings)
        try:
            ld = LayoutDialog(self, holder, path, sheet, layout)
        except Exception as exc:
            QMessageBox.warning(self, "편제표", f"시트를 읽지 못했습니다: {exc}")
            return None
        if ld.exec() != QDialog.Accepted:
            return None
        p = Project()
        p.settings = copy.deepcopy(holder.settings)
        try:
            rep = load_curriculum(p, path, sheet, ld.layout_value())
        except Exception as exc:
            QMessageBox.warning(self, "편제표", f"읽지 못했습니다: {exc}")
            return None
        if not [r for r in p.rows if not r.get("career")]:
            QMessageBox.warning(self, "편제표", f"'{sheet}' 시트에서 과목을 찾지 못했습니다. 열 지정을 확인하세요.")
            return None
        # 학교 정보·이미 넣은 값은 그대로(열 확인 창에서 고친 학급 수만 반영)
        cls = {k: copy.deepcopy(holder.settings[k]) for k in ("classes_now",)}
        kept = merge_inputs(self.project, p)
        for k, v in cls.items():
            p.settings[k] = v
        p.path = self.project.path
        p._report = rep
        p._kept = kept
        return p

    def read_curriculum(self):
        had = bool(self.project.rows)
        p = self._read_curriculum()
        if p is None:
            return
        self.project = p
        self.changed()
        cc = " / ".join(f"{x['grade']}-{x['sem']} {fmt(x['total'])}" for x in class_credit_check(p) if x["total"])
        QMessageBox.information(self, "편제표", "\n".join(p._report[:10]) +
                                (f"\n\n이전에 넣은 값(선택 인원·반수·담당·배정)을 {p._kept}행에 옮겼습니다." if had else "") +
                                (f"\n②에서 직접 추가한 행 {len(p._merge_manual)}개는 그대로 남겼습니다: " + ", ".join(p._merge_manual[:6])
                                 if getattr(p, "_merge_manual", None) else "") +
                                (f"\n⚠ 짝을 찾지 못해 옮기지 못한 입력 {len(p._merge_lost)}개(이름이 같은 과목이 여럿이거나 선택군 이름이 바뀜): "
                                 + ", ".join(p._merge_lost[:6]) + " — ③에서 다시 넣으세요." if getattr(p, "_merge_lost", None) else "") +
                                f"\n진로(창체) 자동 행: {career_text(p)}(★ 표시)." +
                                (f"\n학급당 주당 학점(참고, 판정하지 않음): {cc} — 편제표와 맞는지 확인하세요." if cc else ""))
        self.go(2)
        self.refresh_current()

    def recheck_layout(self):
        src = self.project.source or {}
        path, sheet = src.get("path"), src.get("sheet")
        if not path or not os.path.exists(path):
            QMessageBox.information(self, "열 확인", "편제표 파일을 다시 고르세요.")
            path, sheet = None, None
        p = self._read_curriculum(path, sheet, src.get("layout"))
        if p is None:
            return
        self.project = p
        self.changed()
        lost = getattr(p, "_merge_lost", [])
        QMessageBox.information(self, "편제표", "\n".join(p._report[:6]) + f"\n\n이전 입력값을 {p._kept}행에 옮겼습니다."
                                + (f"\n②에서 직접 추가한 행 {len(p._merge_manual)}개는 그대로 남겼습니다." if getattr(p, "_merge_manual", None) else "")
                                + (f"\n⚠ 옮기지 못한 입력 {len(lost)}개: " + ", ".join(lost[:6]) + " — ③에서 다시 넣으세요." if lost else ""))
        self.refresh_current()

    def open_project(self, path=None):
        if not self.confirm_discard():
            return
        if not path:
            path, _ = QFileDialog.getOpenFileName(self, "작업 파일 열기", self.last_dir(), f"작업 파일 (*{PROJECT_EXT})")
        if not path:
            return
        try:
            self.project = Project.load(path)
        except Exception as exc:
            QMessageBox.warning(self, "열기", f"열지 못했습니다: {exc}")
            return
        self.dirty = False
        before = copy.deepcopy(self.project.alloc)
        try:
            reassign_auto(self.project)          # 열 때 '자동' 교양·진로를 지금 규칙·⑥ 조정 후 인원으로 맞춤
        except Exception as exc:
            self.status(f"교양 자동 배정 중 오류: {exc}")
        redone = self.project.alloc != before
        notes = getattr(self.project, "load_notes", [])
        if notes:
            QMessageBox.information(self, "작업 파일", "\n".join(notes))
        self.dirty = redone or bool(notes)
        self.add_recent(path)
        self.set_last_dir(path)
        self.update_title()
        self.cheer("작업 파일을 열었습니다." + (" '자동' 교양·진로 배정을 지금 규칙(⑥ 조정 후 인원·1·2학기 평균 기준)으로 다시 맞췄습니다 — 저장하면 반영됩니다." if redone else ""))
        self.go(5 if self.project.rows else 1)
        self.refresh_current()

    def save(self, as_new=False):
        path = self.project.path
        if as_new or not path:
            path, _ = QFileDialog.getSaveFileName(self, "작업 저장", os.path.join(self.last_dir(), f"정원시수_{self.project.settings.get('year', '')}{PROJECT_EXT}"),
                                                  f"작업 파일 (*{PROJECT_EXT})")
            if not path:
                return False
            if not path.endswith(PROJECT_EXT):
                path += PROJECT_EXT
        issues = timetable_compatibility_warnings(self.project, include_notice=False)
        # 같은 내용은 한 번 확인하면 다시 묻지 않는다. 계산기 저장은 막지 않으므로 기본 버튼은 '예'.
        if issues and (id(self.project), tuple(issues)) != getattr(self, "_acked_issues", None):
            if QMessageBox.question(self, '시간표 연동 확인',
                    '\n'.join(issues) + '\n\n계산기 작업 파일로 저장할까요? 입력을 수정하지는 않습니다.\n(시간표 가져오기 전에는 위 항목을 고쳐야 합니다. 같은 내용은 다시 묻지 않습니다.)',
                    QMessageBox.Yes|QMessageBox.No, QMessageBox.Yes) != QMessageBox.Yes:
                return False
            self._acked_issues = (id(self.project), tuple(issues))      # 작업을 바꾸면 다시 물음
        try:
            self.project.save(path)
        except Exception as exc:
            QMessageBox.warning(self, "저장", f"저장하지 못했습니다: {exc}")
            return False
        self.dirty = False
        self.add_recent(path)
        self.set_last_dir(path)
        self.update_title()
        self.status(f"저장했습니다: {path}")
        self.cheer(f"저장했습니다. {random.choice(SUCCESS)}")
        return True

    def closeEvent(self, e):
        if self.confirm_discard():
            e.accept()
        else:
            e.ignore()


def run_gui():
    app = QApplication(sys.argv)
    configure_application(app)
    w = MainWindow()
    if getattr(w, "_maximize", False):
        w.showMaximized()
    else:
        w.show()
    if len(sys.argv) > 1 and sys.argv[1].endswith(PROJECT_EXT) and os.path.exists(sys.argv[1]):
        w.open_project(sys.argv[1])
    return app.exec()


##############################################################################
# 4. 실행
##############################################################################
def cli(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    src = argv[1]
    if src.lower().endswith(PROJECT_EXT):
        p = Project.load(src)
        out = argv[2] if len(argv) > 2 else os.path.splitext(src)[0] + ".xlsx"
    else:
        names = sheet_names(src)
        sheet = argv[2] if len(argv) > 2 and argv[2] in names else guess_all_grade_sheet(names)
        out = argv[-1] if len(argv) > 2 and argv[-1].lower().endswith(".xlsx") else os.path.splitext(src)[0] + "_시수.xlsx"
        p = Project()
        for line in load_curriculum(p, src, sheet):
            print(line)
    export_excel(p, out)
    lines, tot, specials = summary(p)
    for ln in lines:
        if ln.get("per") and ln["level"] == "dept":
            print(f"  {ln['name']:<10} 교사 {fmt(ln['teachers']):>4}  실제 학기 평균 {fmt(avg2(ln['hours']['actual'])):>6}  1인 {fmt(avg2(ln['per']['actual']))}")
    for w in warnings(p):
        print("  ! " + w)
    print("엑셀:", out)
    return 0


# 1.4: 학기별 외부 담당, 정원 순시수, 편제표 변환 계약

def validate_external_staff(project):
    staff = getattr(project, 'external_staff', [])
    if not isinstance(staff, list): raise ValueError('겸임·강사 목록은 배열이어야 합니다.')
    names = {b['name'] for b in project.buckets if b.get('kind') in ('normal','common')}
    seen = set()
    for i,x in enumerate(staff,1):
        label=f"겸임·강사 {i}행" + (f" '{x.get('name','')}'" if isinstance(x,dict) else '')
        if not isinstance(x, dict): raise ValueError(label+': 항목 형식 오류')
        if not isinstance(x.get('name'), str) or not x['name'].strip(): raise ValueError(label+': 이름을 입력하세요.')
        x['name']=x['name'].strip()
        if x.get('kind') not in ('겸임','강사'): raise ValueError(label+': 겸임 또는 강사를 지정하세요.')
        sem=_as_whole(x.get('sem'))
        if sem not in (1,2):raise ValueError(label+': 학기는 1 또는 2입니다.')
        x['sem']=sem
        if x.get('bucket') not in names: raise ValueError(label+f": 담당 '{x.get('bucket')}'은 없거나 정원 대상 교과가 아닙니다. ① 겸임·강사에서 담당을 수정하세요.")
        if not _finite(x.get('hours')): raise ValueError(label+': 담당 시수는 0 이상 유한한 숫자여야 합니다.')
        key=(sem,x['name'])
        if key in seen:raise ValueError(label+': 같은 학기 동일 이름이 중복됩니다.')
        seen.add(key)


def external_hours(project):
    out=defaultdict(lambda:[0.,0.])
    for x in getattr(project,'external_staff',[]):
        sem=_as_whole(x.get('sem'))
        if sem not in (1,2):raise ValueError(f"겸임·강사 '{x.get('name')}'의 학기를 확인하세요.")
        out[x['bucket']][sem-1]+=float(x['hours'])
    return out


def timetable_compatibility_warnings(project, include_notice=True):
    result=[]
    for x in getattr(project,'external_staff',[]):
        name=str(x.get('name','')).strip();hours=x.get('hours')
        if not _finite(hours) or _as_whole(hours) is None or float(hours)>10000:
            result.append(f"{name}: 담당 시수 {hours} — 시간표는 0~10000 정수 시수만 지원합니다.")
        if len(name)>20 or any(c in name for c in ',，、;/|·.()（）[]\n\t') or (name and name[0] in '=+-@'):
            result.append(f"{name}: 시간표 교사명 규격을 확인하세요(20자 이하, 괄호·구분기호 제외).")
    if include_notice and getattr(project,'external_staff',[]):result.append('겸임·강사 자동 연동은 동봉한 시간표 호환본을 사용하세요. 구형 EXE는 새 항목을 경고 없이 무시할 수 있습니다.')
    result.extend(getattr(project,'curriculum_review',[]))
    return result


_original_merge_inputs14 = merge_inputs

def merge_inputs(old, new):
    result = _original_merge_inputs14(old, new)
    new.external_staff = copy.deepcopy(getattr(old, 'external_staff', []))
    for x in new.external_staff:new.ensure_bucket(x['bucket'])
    return result


_original_load_curriculum14 = load_curriculum

def metadata_number(value, label, whole=False):
    if isinstance(value,str):
        try:value=float(value.strip())
        except ValueError:raise ValueError(label+': 숫자를 입력하세요.')
    if not _finite(value):raise ValueError(label+': 0 이상의 유한한 숫자가 필요합니다.')
    if whole:
        value=_as_whole(value)
        if value is None:raise ValueError(label+': 정수가 필요합니다.')
    return value


def _build_tuple(build):
    m=re.match(r"\s*(\d+)\.(\d+)(?:\.(\d+))?",str(build or ""))
    return tuple(int(x or 0) for x in m.groups()) if m else (0,0,0)


def recheck_source_blocks(project, build=None):
    """1.4.2 이전에 저장한 작업은 '선택군 칸만 병합·행마다 후보 학점' 검사를 거치지 않았다.
    원본 편제표가 그 자리에 있으면 같은 검사를 다시 하고, 없으면 확인 안내만 남긴다. 값을 추측해 바꾸지 않는다."""
    if _build_tuple(build)>=(1,4,2) or not project.blocks:
        return set()
    src=project.source if isinstance(project.source,dict) else {}
    path,sheet=src.get("path"),src.get("sheet")
    note="1.4.2 이전에 저장한 작업이라 선택군 이수학점(후보 과목 학점 합산 여부)을 다시 확인해야 합니다."
    if not path or not sheet or not os.path.isfile(path):
        project.load_notes.append(note+" 원본 편제표를 찾지 못했습니다 — ② 편제표를 다시 읽거나 ③의 선택군 비교를 확인하세요.")
        return set()
    try:
        wb=openpyxl.load_workbook(path,data_only=True)
        try:
            if "선택군이수" in wb.sheetnames or sheet not in wb.sheetnames:
                return set()
            ambiguous=ambiguous_curriculum_groups(wb,sheet,src.get("layout"))
        finally:
            wb.close()
    except Exception as exc:
        project.load_notes.append(note+f" 원본 편제표를 읽지 못했습니다({exc.__class__.__name__}) — ② 편제표를 다시 읽으세요.")
        return set()
    hit={k for k in ambiguous if any((b.get("block"),b.get("grade"),b.get("sem"))==k for b in project.blocks)}
    if hit:
        project.blocks=[b for b in project.blocks if (b.get("block"),b.get("grade"),b.get("sem")) not in hit]
        for key in sorted(hit):
            msg="선택군 이수학점 미확인: "+str(key)+" — 원본 편제표에서 후보 학점이 여러 행에 있어 학생 1인 이수학점을 확정할 수 없습니다. 선택군이수 시트에 지정하세요."
            if msg not in project.curriculum_review:project.curriculum_review.append(msg)
        project.load_notes.append(note+" 원본 편제표에서 확정할 수 없는 선택군 "+str(len(hit))+"개를 '미확인'으로 돌렸습니다(⑤ 확인할 점).")
    return hit


def sanitize_curriculum_blocks(project):
    grouped=defaultdict(list)
    for b in project.blocks:grouped[(b.get('block'),b.get('grade'),b.get('sem'))].append(b)
    ambiguous={key for key,rows in grouped.items() if len(rows)>1}
    if ambiguous:
        project.blocks=[b for b in project.blocks if (b.get('block'),b.get('grade'),b.get('sem')) not in ambiguous]
        for key in sorted(ambiguous):
            msg='선택군 이수학점 미확인: '+str(key)+' — 선택군이수 시트로 학생 1인 이수학점을 지정하세요.'
            if msg not in project.curriculum_review:project.curriculum_review.append(msg)
    return ambiguous


def canonical_selection_name(name):
    name=re.sub(r'\s+','',str(name or ''))
    if name.startswith('선택군'):return name
    if name.startswith('선택'):return '선택군'+name[2:]
    return '선택군'+name


def ambiguous_curriculum_groups(wb, sheet, layout=None):
    """A merged group label does not imply that per-candidate credits are student totals."""
    ws=wb[sheet];anchor=_merged_lookup(ws)
    lay=dict(layout) if layout else _find_layout(ws,anchor)
    blockcol=lay.get('block')
    if not blockcol:return set()
    counts=defaultdict(set);previous=''
    for row in range(int(lay.get('start') or lay['header']+2),ws.max_row+1):
        key=anchor.get((row,blockcol),(row,blockcol))
        block=_norm_block(ws.cell(*key).value,previous)
        if block=='__합계__':previous='';continue
        previous=block
        if not block.startswith('선택군'):continue
        namecol=lay['name'];name=ws.cell(*anchor.get((row,namecol),(row,namecol))).value
        if not str(name or '').strip():continue
        for grade in (1,2,3):
            for sem in (1,2):
                col=lay.get(f'g{grade}s{sem}')
                if not col or anchor.get((row,col),(row,col))!=(row,col):continue
                value=num(ws.cell(row,col).value)
                if value is not None and value>0:counts[(block,grade,sem)].add(row)
    return {key for key,rows in counts.items() if len(rows)>1}


def load_curriculum(project, path, sheet, layout=None):
    import tempfile
    proposed=copy.deepcopy(project);proposed.curriculum_review=[]
    wb=openpyxl.load_workbook(path,data_only=True)
    temporary=None
    try:
        metadata=[];present='선택군이수' in wb.sheetnames
        if present:
            values=list(wb['선택군이수'].values)
            if not values or tuple(str(x or '').strip() for x in values[0][:4])!=('선택군','학년','학기','이수학점'):
                raise ValueError('선택군이수 머리글은 선택군·학년·학기·이수학점이어야 합니다.')
            aliases={}
            for no,row in enumerate(values[1:],2):
                if not any(v not in (None,'') for v in row):continue
                block,grade,sem,credits=(list(row)+[None]*4)[:4]
                label=f'선택군이수 {no}행';name=str(block or '').strip()
                if not name:raise ValueError(label+': 선택군 이름이 비어 있습니다.')
                canonical=canonical_selection_name(name)
                g=metadata_number(grade,label+' 학년',True);ss=metadata_number(sem,label+' 학기',True);cr=metadata_number(credits,label+' 이수학점')
                if g not in (1,2,3) or ss not in (1,2):raise ValueError(label+': 학년·학기 범위 오류')
                metadata.append(dict(block=canonical,grade=g,sem=ss,credits=cr));aliases[name]=canonical
            # An explicit metadata name identifies elective groups even if the school calls one A/B.
            if any(k!=v for k,v in aliases.items()):
                ws=wb[sheet];lay=dict(layout) if layout else _find_layout(ws,_merged_lookup(ws));col=lay.get('block')
                if col:
                    for row in range(int(lay['start']),ws.max_row+1):
                        cell=ws.cell(row,col)
                        if isinstance(cell,openpyxl.cell.cell.MergedCell):continue
                        name=str(cell.value or '').strip()
                        if name in aliases:cell.value=aliases[name]
                    fd,temporary=tempfile.mkstemp(suffix='.xlsx');os.close(fd);wb.save(temporary)
        report=_original_load_curriculum14(proposed,temporary or path,sheet,layout)
        proposed.source['path']=path
        actual={(r['block'],r['grade'],r['sem']) for r in proposed.rows if r['block'].startswith('선택군')}
        if present:
            seen=set()
            for item in metadata:
                key=(item['block'],item['grade'],item['sem'])
                if key not in actual or key in seen:raise ValueError('선택군이수 중복 또는 없는 선택군: '+str(key))
                seen.add(key)
            proposed.blocks=metadata
            for key in sorted(actual-seen):proposed.curriculum_review.append('선택군 이수학점 미확인: '+str(key)+' — 선택군이수 시트에서 학생 1인 이수학점을 확인하세요.')
        else:
            sanitize_curriculum_blocks(proposed)
            ambiguous=ambiguous_curriculum_groups(wb,sheet,layout)
            if ambiguous:
                proposed.blocks=[b for b in proposed.blocks if (b['block'],b['grade'],b['sem']) not in ambiguous]
                for key in sorted(ambiguous):
                    if not any(str(key) in msg for msg in proposed.curriculum_review):
                        proposed.curriculum_review.append('선택군 이수학점 미확인: '+str(key)+' — 후보 학점이 여러 행에 있어 학생 1인 이수학점을 확정할 수 없습니다. 선택군이수 시트에 지정하세요.')
        report.extend(proposed.curriculum_review)
    finally:
        wb.close()
        if temporary and os.path.exists(temporary):os.remove(temporary)
    project.__dict__.update(proposed.__dict__)
    return report


_gross_aggregate_full = aggregate_full

def aggregate_full(project):
    agg, lib = _gross_aggregate_full(project)
    for bucket, hours in external_hours(project).items():
        if bucket not in agg: continue
        for basis in BASES:
            for i in (0,1):
                agg[bucket][basis][i] = max(0., agg[bucket][basis][i] - hours[i])
                lib[bucket][basis][i] = min(lib[bucket][basis][i], agg[bucket][basis][i])
    return agg, lib


_original_detail_items = detail_items

def detail_items(project):
    out = _original_detail_items(project)
    for bucket, hours in external_hours(project).items():
        deductions = []
        for i in (0,1):
            left = hours[i]
            # Non-liberal hours are deducted first; no unsupported course assignment is inferred.
            rows = sorted([x for x in out.get(bucket,[]) if x['sem']==i+1], key=lambda x:x['kind'] in ('교양','진로(창체)'))
            for x in rows:
                take = min(left, max(0.,x['hours']))
                if take:
                    deductions.append(dict(x,name='겸임·강사 공제',hours=-take,sections=None,credits=0,
                        note='교과 총량 공제 표시이며 실제 담당 과목·학년 배정을 뜻하지 않음'))
                    left -= take
                if left <= 1e-9: break
        out[bucket].extend(deductions)
    return out


_original_school_compare = school_compare

def school_compare(project):
    out = _original_school_compare(project)
    gross, _ = _gross_aggregate_full(project); net = aggregate(project)
    for sem in (1,2):
        i=sem-1; deduction=sum(gross[b]['actual'][i]-net[b]['actual'][i] for b in gross)
        out[sem]['external'] = deduction
        out[sem]['total'] += deduction
        out[sem]['teacher'] += deduction  # whole-school coverage includes external teachers
    out['avg']['total']=(out[1]['total']+out[2]['total'])/2
    out['avg']['teacher']=(out[1]['teacher']+out[2]['teacher'])/2
    out['avg']['external']=(out[1]['external']+out[2]['external'])/2
    return out


_original_warnings = warnings

def warnings(project):
    result = _original_warnings(project)
    result.extend(timetable_compatibility_warnings(project))
    gross,_ = _gross_aggregate_full(project)
    for bucket,hours in external_hours(project).items():
        for i in (0,1):
            available=gross.get(bucket,{}).get('actual',[0,0])[i]
            if hours[i]>available+1e-9:
                result.append(f'{bucket} {i+1}학기 겸임·강사 {fmt(hours[i])}시간이 전체 {fmt(available)}시간보다 많습니다. 정원 계산 시수는 0으로 표시합니다.')
    return result


_original_export_excel = export_excel

def export_excel(project, path):
    validate_external_staff(project)
    _original_export_excel(project,path)
    wb=openpyxl.load_workbook(path)
    ws=wb.create_sheet('겸임·강사')
    ws.append(['학기','성명/식별명','구분','담당 교과','주당 담당 시수','정원 반영'])
    for x in getattr(project,'external_staff',[]):
        ws.append([x['sem'],x['name'],x['kind'],x['bucket'],x['hours'],'제외'])
        for cell in ws[ws.max_row]:
            if isinstance(cell.value,str) and cell.value.startswith('='):cell.data_type='s'
    ws.append([]);ws.append(['안내','교과 시수와 1인 평균은 겸임·강사 시수를 공제한 값입니다. 편제표·과목별 총시수는 수업 누락 방지를 위해 유지합니다.'])
    ws.append(['주의','상세 공제 행의 학년·과목은 총량 표시 위치입니다. 실제 겸임·강사 담당 수업은 시간표에서 배정하세요.'])
    for c in ws[1]:c.fill=PatternFill('solid',fgColor='E7F0FF');c.font=Font(name=FONT,color='4C6EF5')
    for col,width in zip('ABCDEF',[9,24,12,24,20,20]):ws.column_dimensions[col].width=width
    ws.freeze_panes='A2';ws.sheet_properties.tabColor='AFC4E8'
    # Default chart themes can introduce pink even when cell fills use the UI palette.
    for sheet in wb:
        for chart in sheet._charts:
            for i,series in enumerate(chart.series):
                series.graphicalProperties.solidFill=['AFC4E8','4C6EF5','D7DBE0','6C757D'][i%4]
                series.graphicalProperties.line.solidFill=['AFC4E8','4C6EF5','D7DBE0','6C757D'][i%4]
    wb.save(path);wb.close()
    return path


CURRICULUM_MD = '''# 정원·시수 계산기 1.4 — AI 편제표 변환 지침

이 문서와 학교 편제표(PDF·사진·Excel)를 AI에 함께 첨부하고 아래 규격의 **.xlsx 파일**로 변환하도록 요청하세요.
최종 결과는 계산기의 ② 편제표에서 불러옵니다. 이 MD 자체를 프로그램에 입력하는 것은 아닙니다.

## AI에게 보낼 요청
원본을 읽고 시트 이름이 `전학년`인 Excel 통합문서를 만드세요. 추측하지 말고 판독 불가·누락·충돌은 별도 `확인필요` 시트에 기록하세요.
학교 지정과 선택군을 구분하고 과목·학년·학기·학점을 원본대로 보존하세요. 설명만 제공하지 말고 실제 xlsx를 첨부하세요.

## 정확한 셀 규격
- 1행(A:N): 구분 / 교과(군) / 과목 유형 / 과목 / 기본 / 운영 / 1학년 / 빈칸 / 2학년 / 빈칸 / 3학년 / 빈칸 / 개설 / 빈칸
- 2행(A:N): 빈칸 6개 / 1학기 / 2학기 / 1학기 / 2학기 / 1학기 / 2학기 / 1학기 / 2학기
- 3행부터 과목 자료. 셀 병합 없이 구분·교과·과목명을 매 행 반복합니다. G:L은 숫자 학점, 미개설은 0 또는 빈칸.
- A열: `학교지정` 또는 `선택군A`, `선택군B`처럼 서로 다른 선택군 이름. 같은 선택군끼리 연속 배치하세요.
- B열: 원본 교과명(국어·수학·영어·사회·과학·체육·예술·기술가정 등).
- C열: 원본 과목 유형. D열: 정확한 과목명. E·F열: 원본 기본·운영 학점(없으면 빈칸).
- M·N열: 원본 1·2학기 개설 O/X(없으면 빈칸). 전체 학년에서 해당 학기 개설 여부이므로 학년별 판단은 G:L을 우선합니다.
- 같은 과목이 여러 학년·학기에 개설되면 G:L에 각각 기록합니다. 과목 합계·소계·졸업학점·설명행을 과목처럼 넣지 마세요.
- 선택군 표의 학생 1명당 이수학점은 별도 `선택군이수` 시트에 기록합니다. 1행 머리글은 정확히 `선택군 / 학년 / 학기 / 이수학점`이고 2행부터 값입니다. 예: `선택군A / 2 / 1 / 9`. 후보 과목이 5개이고 3학점씩 3개를 고르면 15가 아닌 9입니다. 원본에 선택 개수·이수학점이 없으면 추측하지 말고 해당 행을 생략하여 확인필요에 적으세요. 전학년 시트 각 후보 과목의 G:L에는 해당 과목의 실제 개설 학년·학기 학점을 각각 적습니다. 계산기 1.4는 선택군이수 시트를 우선하여 후보 과목 학점의 잘못된 합산을 피합니다.
- 진로(창체)는 계산기가 학교 기준에 따라 자동 추가하므로 교과 진로 과목과 구분하세요. 자동 추가되는 진로(창체) 행을 중복 삽입하지 마세요.
- 인원·실제 개설 반수는 편제표 학점과 다릅니다. 여기서 임의로 넣지 말고 계산기 ③ 이동수업의 별도 양식에 입력합니다.
- 겸임·강사도 과목/학점을 지우지 마세요. ① 학교 정보에서 별도로 담당 교과·학기·시수를 등록합니다.

## 불러오기 및 검증
② 편제표 → 파일 선택 → `전학년` 선택 → 열 확인 → 학점이 G:L(1~3학년·두 학기)에 맞는지 확인합니다.
자료 시작 행은 3입니다. 선택군·교차운영·기술가정/한문과 같이 학교별 구조가 다른 부분은 변환 뒤 반드시 원본과 대조하세요.
행 수·과목명·학년·학기별 학점·선택군 이수학점을 대조하고 ③에서 인원·반수를 입력한 다음 .sisu로 저장합니다.
시간표 프로그램에는 .sisu를 가져옵니다. 겸임·강사 자동 명단 반영은 동봉된 호환 수정본에서 지원합니다. 선택군이수 시트가 없고 동일 선택군 값이 여러 번 기록되어 이수학점을 확정할 수 없으면 계산기는 확인 경고를 남기고, 시간표 호환본은 가져오기를 중단합니다. 이 경우 선택군이수 시트를 작성해 다시 읽으세요.
'''


def export_curriculum_md(path):
    with open(path,'w',encoding='utf-8') as f:f.write(CURRICULUM_MD)
    return path


def export_curriculum_template(path):
    wb=openpyxl.Workbook();ws=wb.active;ws.title='전학년'
    ws.append(['구분','교과(군)','과목 유형','과목','기본','운영','1학년',None,'2학년',None,'3학년',None,'개설',None])
    ws.append([None]*6+['1학기','2학기']*4)
    for row in ws:
        for c in row:c.fill=PatternFill('solid',fgColor='E7F0FF');c.font=Font(name=FONT,color='4C6EF5')
    for col in 'ABCDEFGHIJKLMN':ws.column_dimensions[col].width=12
    ws.column_dimensions['D'].width=28;ws.freeze_panes='G3'
    meta=wb.create_sheet('선택군이수');meta.append(['선택군','학년','학기','이수학점'])
    for c in meta[1]:c.fill=PatternFill('solid',fgColor='E7F0FF')
    for col in 'ABCD':meta.column_dimensions[col].width=20
    wb.save(path);wb.close();return path


def external_bucket_combo(choices, stored=None):
    combo=QComboBox()
    for name in choices:combo.addItem(name,name)
    if stored is not None and stored not in choices:
        combo.insertItem(0,str(stored)+' (담당 재지정 필요)',stored)
        combo.setCurrentIndex(0)
    elif stored is not None:combo.setCurrentIndex(combo.findData(stored))
    return combo


_BaseSchoolPage14 = SchoolPage
class SchoolPage(_BaseSchoolPage14):
    def __init__(self,app,idx):
        super().__init__(app,idx)
        self.v.insertWidget(2,button('학기별 겸임·강사…',self.edit_external,
            tip='정원 인원에는 넣지 않고, 해당 학기 교과 총시수에서 담당 시간을 공제합니다.'))

    def edit_external(self):
        from PySide6.QtWidgets import QDoubleSpinBox
        dialog=QDialog(self);dialog.setWindowTitle('학기별 겸임·강사 — 정원 제외');v=QVBoxLayout(dialog)
        v.addWidget(note('교과별 주당 담당 시수입니다. 정원 인원에 포함하지 않으며, 원래 과목·수업은 유지합니다. 같은 사람이 두 학기 근무하면 학기별로 두 줄 입력하세요.',INK))
        table=QTableWidget(0,5);table.setHorizontalHeaderLabels(['학기','이름/식별명','구분','담당 교과','주당 시수']);v.addWidget(table)
        choices=[b['name'] for b in self.project.buckets if b['kind'] in ('normal','common')]
        def add(x=None):
            x=x if isinstance(x,dict) else {};r=table.rowCount();table.insertRow(r)
            sem=QComboBox();sem.addItems(['1학기','2학기']);sem.setCurrentIndex(int(x.get('sem',1))-1);table.setCellWidget(r,0,sem)
            table.setItem(r,1,QTableWidgetItem(x.get('name','')))
            kind=QComboBox();kind.addItems(['겸임','강사']);kind.setCurrentText(x.get('kind','겸임'));table.setCellWidget(r,2,kind)
            bucket=external_bucket_combo(choices,x.get('bucket'));table.setCellWidget(r,3,bucket)
            hours=QDoubleSpinBox();hours.setRange(0,10000);hours.setDecimals(2);hours.setValue(float(x.get('hours',0)));table.setCellWidget(r,4,hours)
        for x in self.project.external_staff:add(x)
        bar=QHBoxLayout();bar.addWidget(button('추가',add));bar.addWidget(button('선택 삭제',lambda:table.removeRow(table.currentRow()) if table.currentRow()>=0 else None));bar.addStretch();v.addLayout(bar)
        buttons=QDialogButtonBox(QDialogButtonBox.Save|QDialogButtonBox.Cancel);v.addWidget(buttons);buttons.rejected.connect(dialog.reject)
        def save():
            values=[dict(sem=table.cellWidget(r,0).currentIndex()+1,name=table.item(r,1).text().strip(),kind=table.cellWidget(r,2).currentText(),bucket=table.cellWidget(r,3).currentData(),hours=table.cellWidget(r,4).value()) for r in range(table.rowCount())]
            test=copy.deepcopy(self.project);test.external_staff=values
            try:validate_external_staff(test)
            except ValueError as e:QMessageBox.warning(dialog,'입력 확인',str(e));return
            self.project.external_staff=values;self.app.changed();self.refresh();dialog.accept()
        buttons.accepted.connect(save);dialog.resize(800,430);dialog.exec()


_BaseExportPage14 = ExportPage
class ExportPage(_BaseExportPage14):
    def __init__(self,app,idx):
        super().__init__(app,idx)
        self.v.insertWidget(1,button('AI 편제표 변환용 MD·빈 Excel 양식 저장…',self.save_ai_guide))

    def save_ai_guide(self):
        path,_=QFileDialog.getSaveFileName(self,'AI 편제표 변환 지침 저장','편제표_AI변환_지침.md','Markdown (*.md)')
        if not path:return
        if not path.lower().endswith('.md'):path+='.md'
        try:
            export_curriculum_md(path);template=os.path.splitext(path)[0]+'_빈양식.xlsx';export_curriculum_template(template)
            self.last.setText('MD와 빈 Excel 양식을 저장했습니다: '+path)
        except Exception as e:QMessageBox.warning(self,'저장 실패',str(e))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--엑셀", "--excel"):
        sys.exit(cli(sys.argv[1:]))
    sys.exit(run_gui())
