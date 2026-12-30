"""시험용 가짜 학교. 2·3학년에 이동수업을 둘 수 있다. 실제 학교·학생 자료가 아니다."""
import json
import random

import openpyxl

COMMON = [  # 교과, 과목, 학점, 학년
    ("국어", "공통국어1", 4, 1), ("국어", "문학", 4, 2), ("국어", "화법과 언어", 4, 3),
    ("수학", "공통수학1", 4, 1), ("수학", "대수", 4, 2), ("수학", "미적분Ⅰ", 4, 3),
    ("영어", "공통영어1", 4, 1), ("영어", "영어Ⅰ", 4, 2), ("영어", "영어Ⅱ", 4, 3),
    ("사회", "한국사1", 3, 1), ("사회", "사회와 문화", 4, 3), ("과학", "통합과학1", 4, 1), ("과학", "융합과학 탐구", 3, 3),
    ("체육", "체육1", 2, 1), ("체육", "체육2", 2, 2), ("체육", "스포츠 생활1", 2, 3),
]
AREA = {"물리학": "과학", "화학": "과학", "생명과학": "과학", "지구과학": "과학", "세계사": "사회", "윤리와 사상": "사회",
        "세계시민과 지리": "사회", "정보": "정보", "일본어": "제2외국어"}
BUCKET = {"물리학": "과학(물리)", "화학": "과학(화학)", "생명과학": "과학(생명과학)", "지구과학": "과학(지구과학)", "세계사": "사회(역사)",
          "윤리와 사상": "사회(윤리)", "세계시민과 지리": "사회(지리)", "정보": "정보", "일본어": "일본어"}


def _per_grade(value, grades):
    return {g: value[g] for g in grades} if isinstance(value, dict) else {g: value for g in grades}


class School:
    """classes개 반. electives: 2학년 과목 목록, 또는 {학년: 과목 목록}. pick·credit도 숫자 하나 또는 {학년: 값}."""

    def __init__(self, folder, electives, pick, credit=4, classes=5, staff=None):
        self.folder, self.classes = folder, classes
        self.by_grade = electives if isinstance(electives, dict) else {2: electives}
        self.grades = sorted(self.by_grade)
        self.pick, self.credits = _per_grade(pick, self.grades), _per_grade(credit, self.grades)
        self.electives = [n for g in self.grades for n in self.by_grade[g]]
        self.credit = self.credits[self.grades[0]]
        big = classes                                      # 공통 과목 교사는 넉넉하게
        self.staff = {"국어": big, "수학": big, "영어": big, "체육": 3, "사회(역사)": 3, "사회(일반사회)": 3, "과학(공통)": 4}
        for name in self.electives:
            self.staff.setdefault(BUCKET[name], 2)
        self.staff.update(staff or {})
        self.settings = {"school_name": "가상고", "year": 2027, "classes_now": {g: classes for g in "123"}}

    def placement(self, grade=None):
        return {"school_name": "가상고", "school_year": "2027", "target_grade": grade or self.grades[0], "num_classes": self.classes}

    def curriculum(self):
        book = openpyxl.Workbook()
        sheet = book.active
        sheet.title = "2027 전학년"
        sheet.append(["구분", "교과(군)", "과목", "기본", "운영", "1학년", None, "2학년", None, "3학년", None])
        sheet.append([None] * 5 + ["1학기", "2학기"] * 3)
        for area, name, credit, grade in COMMON:
            row = ["학교지정", area, name, credit, credit] + [None] * 6
            row[3 + 2 * grade] = row[4 + 2 * grade] = credit
            sheet.append(row)
        for g in self.grades:
            for name in self.by_grade[g]:
                c = self.credits[g]
                row = [f"선택군{g}", AREA[name], name, c, c] + [None] * 6
                row[3 + 2 * g] = row[4 + 2 * g] = c
                sheet.append(row)
        credits = book.create_sheet("선택군이수")
        credits.append(["선택군", "학년", "학기", "이수학점"])
        for g in self.grades:
            for sem in (1, 2):
                credits.append([f"선택군{g}", g, sem, self.pick[g] * self.credits[g]])
        path = self.folder / "편제표.xlsx"
        book.save(path)
        return path

    def students(self, choices=None, seed=1, grade=None):
        """choices: 학생마다 고른 과목 목록(두 학기 같음). 비우면 반마다 28명이 무작위로 고른다."""
        grade = grade or self.grades[0]
        names = self.by_grade[grade]
        rnd = random.Random(seed + grade)
        choices = choices or [rnd.sample(names, self.pick[grade]) for _ in range(self.classes * 28)]
        book = openpyxl.Workbook()
        sheet = book.active
        sheet.title = "학생"
        sheet.append([None] * 7 + [1] * len(names) + [2] * len(names))
        sheet.append(["순번", "학번", "이름", "성별", "성적", "기타", "비고"] + names * 2)
        base = (grade - 1) * 10000 + 10101
        for i, chosen in enumerate(choices):
            marks = [1 if name in chosen else None for name in names]
            sheet.append([i + 1, base + i // 28 * 100 + i % 28, f"가상{grade}{i + 1:03d}", "남" if i // 4 % 2 else "여", rnd.randint(300, 1000), None, None]
                         + marks * 2)
        path = self.folder / f"학생_{grade}학년.xlsx"
        book.save(path)
        return path


def lock_classes(path, class_of=None, min_fixed=0, fix_policy=None, joint=None):
    """.mban의 학생 반, 최소 고정반 수, 고정반 허용·금지, 공통 편성 설정을 정해 놓는다.

    class_of(학생 순서, 1학기 선택 과목) → 반. fix_policy: '허용' 또는 '금지'(모든 과목 묶음).
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if class_of:
        for i, student in enumerate(data["students"]):
            student["new_class"], student["locked"] = class_of(i, student["electives"]["1"]), True
    if min_fixed or fix_policy or joint:
        op = {"kind": "전체 이동", "min_fixed": min_fixed}
        if fix_policy:
            op["fixpol"] = {"선택과목": fix_policy}
        data["settings"]["joint"] = dict({"tables": {}, "ops": {f"{data['project_uid']}:{sem}": dict(op) for sem in "12"}}, **(joint or {}))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


def rename_teachers(manduy, names=None):
    """시간표 작업 파일(.manduy)의 교사 이름을 바꾼다(원본 프로그램의 이름 바꾸기 사용). 기본은 교사01, 교사02, … (T-008A: 시험 교사 표기 통일).

    names: 원래 이름 순서대로 붙일 이름 목록 또는 '접두어{n:02d}' 꼴 형식 문자열.
    """
    from pathlib import Path
    from mandu.stem import programs
    m = programs.load("timetable")
    m.backend()
    annual = json.loads(Path(manduy).read_text(encoding="utf-8"))
    for term in annual["terms"].values():
        table, subjects = m.decode_books(term)
        old = [t["name"] for t in term["roster"]]
        fmt = names if isinstance(names, str) else "교사{n:02d}"
        new = names if isinstance(names, list) else [fmt.format(n=i + 1) for i in range(len(old))]
        temp = {o: f"임시교사{i:04d}" for i, o in enumerate(old)}
        for step in (temp, dict(zip(temp.values(), new))):
            for a, b in step.items():
                m.rename_term_references(term, table, subjects, a, b)
            for t in term["roster"]:
                t["name"] = step.get(t["name"], t["name"])
                t["placeholder_name"] = t["name"]
        m.encode_books(term, table, subjects)
    Path(manduy).write_text(json.dumps(annual, ensure_ascii=False), encoding="utf-8")
    return manduy

