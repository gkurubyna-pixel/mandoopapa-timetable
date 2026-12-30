"""W-037 · W-036 실자료 검토에서 나온 현상을 가상 자료로 재현한다(실제 자료 없음).

편제표(정원·시수)와 학생 명단(반편성)의 과목 이름이 다른 가상 학교:
- 지구과학 ↔ (경남온)지구과학(포함 해제 행): 시간표 과목이 없으므로 잇지 않고 위치·인원·분반 수로 알린다
(W-039: 로마 숫자가 다른 이름(화학Ⅰ)은 입력 단계에서 멈추고, 앞부분만 같은 이름은 담당자 확인 뒤에만 잇는다 → tests.test_w039.
 원본 시간표는 과목명에 괄호를 받지 않으므로 '머리말만 다른 포함 과목'은 시간표까지 갈 수 없다)
- 편제표에 없는 과목: 수강생이 있으면 미연결, 0명이면 폐강으로 구분한다

실행: python -m unittest -v tests.test_w037
"""
import json
import shutil
from pathlib import Path

import openpyxl

from .fake_data import School, rename_teachers
from .test_flow import Base


def curriculum(school, rename=None, drop=(), extra=()):
    """school의 편제표를 만든 뒤 과목 이름을 바꾸거나(rename) 행을 지우거나(drop) 같은 선택군에 행을 더한다(extra: (원래 행 이름, 새 이름))."""
    path = school.curriculum()
    book = openpyxl.load_workbook(path)
    ws = book["2027 전학년"]
    for row in list(ws.iter_rows(min_row=3)):
        name = row[2].value
        for base, new in extra:
            if name == base:
                ws.append([c.value for c in row[:2]] + [new] + [c.value for c in row[3:]])
    for i in range(ws.max_row, 2, -1):
        name = ws.cell(i, 3).value
        if name in drop:
            ws.delete_rows(i)
        elif rename and name in rename:
            ws.cell(i, 3).value = rename[name]
    book.save(path)
    return path


class 과목연결(Base):
    def prepare(self, school, curr, seconds=12):
        sisu = self.run_job("sisu.import", curriculum=curr, settings=school.settings, staff=school.staff)
        imp = self.run_job("placement.import", students=school.students(), settings=school.placement())
        placed = self.run_job("placement.solve", placements=imp["files"], seconds=seconds)
        applied = self.run_job("sisu.apply_moves", sisu=sisu["file"], placements=placed["files"])
        sent = self.run_job("placement.export", placements=placed["files"])
        table = self.run_job("timetable.new", sisu=applied["file"])
        named = self.folder / f"교사명_{len(list(self.folder.glob('교사명_*')))}.manduy"
        shutil.copy(table["file"], named)
        rename_teachers(named)
        return applied, sent, named, placed

    def test_포함해제는_잇지_않고_알린다(self):
        school = School(self.folder, ["화학", "생명과학", "지구과학"], pick=1, classes=4)
        curr = curriculum(school, rename={"지구과학": "(경남온)지구과학"})
        applied, sent, named, _ = self.prepare(school, curr)
        got = self.run_job("timetable.import_moves", manduy=str(named), moveplan=sent["moveplan"], hours=4, links_file=sent["links"])
        reasons = {(x["semester"], x["subject"]): x["reason"] for x in got["unlinked"]}
        self.assertEqual(set(reasons), {(1, "지구과학"), (2, "지구과학")})
        self.assertIn("포함 해제", reasons[1, "지구과학"])
        for x in got["unlinked"]:
            self.assertGreater(x["students"], 0)
            self.assertGreater(x["sections"], 0)
        kinds = {x["kind"] for x in got["shortages"]}
        self.assertEqual(kinds, {"교과 미지정"}, "교과 미지정을 교사 부족으로 세지 않는다")
        job = self.manager.submit("timetable.assign", manduy=got["file"], semester=1, seed=1).wait(400)
        self.assertEqual(job.state, "실패")
        self.assertIn("교과 미지정", job.error)
        self.assertIn("같은 시간 맡을 교사 부족 0곳", job.error, "교과 미지정을 교사 부족으로 세지 않는다")

    def test_편제표에_없는_과목은_인원과_분반_또는_폐강으로(self):
        school = School(self.folder, ["화학", "생명과학", "지구과학"], pick=1, classes=4)
        choices = [["화학"] if i % 2 else ["생명과학"] for i in range(4 * 28)]      # 지구과학은 아무도 고르지 않는다
        sisu = self.run_job("sisu.import", curriculum=curriculum(school, drop=("생명과학", "지구과학")), settings=school.settings, staff=school.staff)
        imp = self.run_job("placement.import", students=school.students(choices), settings=school.placement())
        placed = self.run_job("placement.solve", placements=imp["files"], seconds=12)
        applied = self.run_job("sisu.apply_moves", sisu=sisu["file"], placements=placed["files"])
        self.assertTrue(applied["missed"] and all("생명과학" in x and "명·" in x and "분반" in x for x in applied["missed"]), applied["missed"])
        self.assertTrue(all("지구과학" in x and "0명(폐강)" in x for x in applied["closed"]), applied["closed"])


class 학점대조(Base):
    """2A: 공통 학점 한 칸. 과목 학점과 다르면 저장하지 않고, 같은 이동수업 안 차수 학점이 다르면 멈춘다."""

    def setUp(self):
        super().setUp()
        self.school = School(self.folder, ["화학", "생명과학", "지구과학"], pick=1, classes=4)
        self.applied, self.sent, self.named, _ = 과목연결.prepare(self, self.school, curriculum(self.school))

    def import_moves(self, hours):
        before = Path(self.named).read_bytes()
        job = self.manager.submit("timetable.import_moves", manduy=str(self.named), moveplan=self.sent["moveplan"], hours=hours,
                                  links_file=self.sent["links"]).wait(400)
        self.assertEqual(Path(self.named).read_bytes(), before, "원본 작업 파일 보존")
        return job

    def test_공통값이_과목학점과_다르면_저장하지_않고_맞는_값을_알린다(self):
        job = self.import_moves(3)
        self.assertEqual((job.state, job.error_kind), ("실패", "input"))
        self.assertIn("학점은 4인데 넣은 값은 3", job.error)
        self.assertIn("모두 4입니다", job.error)
        self.assertEqual(list((job.folder / "결과").glob("*.manduy")), [], "결과 파일을 만들지 않는다")

    def test_같은_이동수업_안_차수_하나만_다르면_멈춘다(self):
        school = School(self.folder, ["화학", "생명과학", "지구과학", "세계사"], pick=2, classes=4)
        _applied, sent, named, _ = 과목연결.prepare(self, school, curriculum(school))
        self.sent, self.named = sent, named
        waves = json.loads(Path(sent["moveplan"]).read_text(encoding="utf-8"))["terms"]["1"]["waves"]
        origins = sorted({":".join(w["id"].split(":")[:3]) for w in waves})       # 원본 차수 ID(분할 행 번호 뺌)
        self.assertGreater(len(origins), 1, "같은 이동수업에 차수가 둘 이상 있어야 한다")
        job = self.import_moves({"1": {"default": 4, "waves": {origins[0]: 3}}, "2": 4})
        self.assertEqual(job.state, "실패")
        self.assertIn("같은 이동수업 안 차수 학점이 다릅니다", job.error)

    def test_과목학점과_같으면_가져온다(self):
        job = self.import_moves(4)
        self.assertEqual(job.state, "완료", job.error)
