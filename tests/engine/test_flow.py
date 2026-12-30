"""원본 세 프로그램의 계산을 별도 프로세스로 처음부터 끝까지 돌려 본다.

실행: python -m unittest -v        (시험 하나: python -m unittest -v tests.test_flow.취소)
R01~R08은 docs/지시서/T-004의 검증 시나리오 번호다.
"""
import copy
import json
import os
import shutil
import tempfile
import time
import unittest
from collections import defaultdict
from pathlib import Path

from tests.engine import checks

from mandu.stem import jobs, programs

from .fake_data import COMMON, School, lock_classes, rename_teachers


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.manager = jobs.JobManager(self.folder / "작업", cores=max(2, os.cpu_count() or 2))
        self.addCleanup(self.manager.close)

    def run_job(self, task, timeout=400, **args):
        job = self.manager.submit(task, **args).wait(timeout)
        self.assertEqual(job.state, jobs.DONE, f"{task}: {job.error}\n" + "\n".join(job.log[-15:]))
        return job.value

    def fail_job(self, task, **args):
        job = self.manager.submit(task, **args).wait(400)
        self.assertEqual((job.state, job.error_kind), (jobs.FAILED, "input"), job.error)
        return job.error

    def sisu(self, school):
        sisu = self.run_job("sisu.import", curriculum=school.curriculum(), settings=school.settings, staff=school.staff)
        self.assertEqual(sisu["review"], [])
        return sisu["file"]

    def place_grade(self, school, grade=None, choices=None, seconds=12, **lock):
        """학생 → 반편성·이동수업 한 학년. lock: lock_classes의 class_of·min_fixed·fix_policy·joint"""
        files = self.run_job("placement.import", students=school.students(choices, grade=grade), settings=school.placement(grade))["files"]
        if lock:
            lock_classes(files[0], **lock)
        placed = self.run_job("placement.solve", placements=files, seconds=seconds)
        self.assertEqual((placed["valid"], placed["unassigned"], placed["issues"], placed["fixed_short"]), (True, 0, [], []))
        return placed["files"]

    def place(self, school, choices=None, seconds=12, **lock):
        """편제표·학생 → 이동수업까지(한 학년). 반환 (.sisu, .mban 목록)"""
        sisu = self.sisu(school)
        files = self.place_grade(school, choices=choices, seconds=seconds, **lock)
        return self.count(sisu, files), files

    def count(self, sisu, files):
        counted = self.run_job("sisu.apply_moves", sisu=sisu, placements=files)
        self.assertEqual(counted["missed"], [])
        return counted["file"]

    def import_moves(self, sisu, files, hours):
        sent = self.run_job("placement.export", placements=files)
        table = self.run_job("timetable.new", sisu=sisu)
        named = self.folder / f"교사명_{len(list(self.folder.glob('교사명_*.manduy')))}.manduy"
        shutil.copy(table["file"], named)
        rename_teachers(named)              # T-008A: 시간표 시험의 교사는 교사01, 교사02, … 로 구분한다
        table = self.run_job("timetable.import_moves", manduy=str(named), moveplan=sent["moveplan"], hours=hours, links_file=sent["links"])
        return dict(table, links=sent["links"], moveplan=sent["moveplan"])

    def load_term(self, manduy, semester):
        m = programs.load("timetable")
        m.backend()
        return m, m.load_annual(manduy, str(self.folder))["terms"][str(semester)]

    def solve(self, table, semester=1, seconds=60):
        table = self.run_job("timetable.assign", manduy=table["file"], semester=semester, seed=1)
        return self.run_job("timetable.solve", manduy=table["file"], semester=semester, seconds=seconds, candidates=1, cores=2)

    def solve_and_check(self, school, files, table, people, semester=1, seconds=60):
        """시간표를 만들고 두 프로그램의 학생 시간표를 양방향으로 대조한다(R06·R08).

        학생 집합·이동수업 칸·과목·교사·교실, 학생별 과목 시수(고정반 포함), 교사의 동시 두 교실, 학생의 동시 두 수업을 본다.
        """
        solved = self.solve(table, semester, seconds)
        self.assertEqual((solved["students"], solved["student_issues"]), (people, []))
        back = self.run_job("placement.read_timetable", placements=files, timetable=solved["timetable"], semester=semester,
                            links_file=table["links"])
        self.assertEqual((back["notes"], back["unresolved"], back["confirmed"]), ([], [], True))
        self.assertEqual([g["issues"] for g in back["grades"]], [[] for _ in back["grades"]])
        self.assertEqual(sum(g["students"] for g in back["grades"]), people)

        m, term = self.load_term(solved["file"], semester)
        week = m.personal_schedules(term, solved["timetable"])
        right, names = checks.placement_side(back)
        self.assertEqual(checks.compare_moving(checks.timetable_side(term, week), right, names), [])

        teachers, hours = defaultdict(set), defaultdict(lambda: defaultdict(set))
        for student in term["students"]:
            for (day, period), cell in week[student["id"]].items():
                if cell["teacher"]:
                    teachers[day, period, cell["teacher"]].add((cell["subject"], cell["room"]))
                if cell["subject"] in school.electives:
                    hours[student["id"]][cell["subject"]].add((day, period))
            credit = school.credits[int(student["grade"])]
            chosen = student["selections"][str(semester)]
            self.assertEqual({s: len(h) for s, h in hours[student["id"]].items()}, {s: credit for s in chosen}, student["name"])
        self.assertEqual({k: v for k, v in teachers.items() if len(v) > 1}, {}, "한 교사가 같은 시간에 두 교실")
        return dict(solved=solved, back=back, term=term, week=week, hours=hours)


class 전체흐름(Base):
    def test_편제표부터_학생_시간표까지(self):
        school = School(self.folder, ["화학", "생명과학", "지구과학", "세계사", "윤리와 사상", "세계시민과 지리"], pick=3)
        sisu, files = self.place(school, seconds=20)
        report = self.run_job("sisu.report", sisu=sisu)
        # 시수 손계산: 공통 과목 학점 × 반 수 + 이동수업 3차 × 5교실 × 4학점 + 학년마다 진로 1학점
        common = sum(credit for _a, _n, credit, _g in COMMON) * school.classes
        self.assertEqual(report["total_hours"], [common + 3 * 5 * 4 + 3 * 5] * 2)
        self.solve_and_check(school, files, self.import_moves(sisu, files, school.credit), 140, seconds=90)


class 이동수업연결(Base):
    def test_과목이_똑같은_두_차수가_섞이지_않는다(self):
        """R01: 같은 과목 조합의 차수가 둘. 한 차수의 이름이 바뀌어도 다른 차수 연결은 그대로, 근거가 없으면 미해결"""
        school = School(self.folder, ["화학", "생명과학", "지구과학", "세계사", "윤리와 사상"], pick=2)
        sisu, files = self.place(school)
        table = self.import_moves(sisu, files, school.credit)
        done = self.solve_and_check(school, files, table, 140)

        renamed = self.folder / "차수이름변경.mban"
        data = json.loads(Path(files[0]).read_text(encoding="utf-8"))
        blocks = data["moves"]["1"]["blocks"]
        self.assertGreaterEqual(len(blocks), 2)
        last = blocks[-1]
        old, last["label"] = last["label"], last["label"] + "새"
        for seats in data["moves"]["1"]["assign"].values():
            if old in seats:
                seats[last["label"]] = seats.pop(old)
        renamed.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        before = checks.placement_side(done["back"])[0]
        for links_file in (table["links"], None):
            back = self.run_job("placement.read_timetable", placements=[renamed], timetable=done["solved"]["timetable"], semester=1,
                                links_file=links_file)
            after = checks.placement_side(back)[0]
            wrong = [(k, slot) for k, cells in after.items() for slot, cell in cells.items() if before[k].get(slot) != cell]
            self.assertEqual(wrong, [], "다른 차수 연결이 바뀜")
            kept = sum(len(c) for c in after.values())
            if back["confirmed"]:
                self.assertEqual(kept, sum(len(c) for c in before.values()))
            else:
                self.assertTrue(back["unresolved"])
                self.assertLess(kept, sum(len(c) for c in before.values()))
            if links_file is None:
                self.assertFalse(back["confirmed"], "근거 없이 이름 바뀐 차수를 이었음")

    def test_W005_L1_L2_ID가_없거나_학생_오류가_있으면_확정하지_않는다(self):
        """L1: 결과 엑셀에서 '연간이동구조'만 지움(대응표 있음·없음). L2: 학생 한 명의 한 차수 좌석만 지움."""
        import openpyxl
        school = School(self.folder, ["화학", "생명과학", "지구과학", "세계사", "윤리와 사상"], pick=2)
        sisu, files = self.place(school)
        table = self.import_moves(sisu, files, school.credit)
        done = self.solve_and_check(school, files, table, 140)
        book = openpyxl.load_workbook(done["solved"]["timetable"])
        del book["연간이동구조"]
        stripped = self.folder / "ID없는시간표.xlsx"
        book.save(stripped)
        for links_file in (table["links"], None):
            back = self.run_job("placement.read_timetable", placements=files, timetable=str(stripped), semester=1, links_file=links_file)
            self.assertTrue(back["unresolved"], links_file)
            self.assertFalse(back["confirmed"], f"ID 없는 시간표를 확정함(대응표 {'있음' if links_file else '없음'})")

        data = json.loads(Path(files[0]).read_text(encoding="utf-8"))
        sid, seats = next((sid, seats) for sid, seats in data["moves"]["1"]["assign"].items() if seats)
        seats.pop(next(iter(seats)))
        broken = self.folder / "좌석하나없음.mban"
        broken.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        back = self.run_job("placement.read_timetable", placements=[broken], timetable=done["solved"]["timetable"], semester=1,
                            links_file=table["links"])
        self.assertEqual(back["unresolved"], [])
        self.assertGreater(back["blocking"], 0)
        self.assertFalse(back["confirmed"], "학생 오류가 있는데 확정함")
        self.assertEqual({x["sid"] for g in back["grades"] for x in g["issues"] if x["level"] in ("오류", "경고")}, {sid})
        self.assertNotIn("name", json.dumps(back["grades"][0]["issues"], ensure_ascii=False))

    def test_고정_6반과_혼합_2반(self):
        school = School(self.folder, ["정보", "일본어"], pick=1, credit=3, classes=8, staff={"정보": 4, "일본어": 4})
        # 1~3반 정보 전원, 4~6반 일본어 전원, 7·8반은 절반씩 섞임
        choices = [["정보" if i < 84 or i >= 168 and i % 2 else "일본어"] for i in range(224)]
        sisu, files = self.place(school, choices, class_of=lambda i, _s: i // 28 + 1, min_fixed=6)
        table = self.import_moves(sisu, files, school.credit)
        self.assertEqual((table["terms"]["1"]["fixed"], table["shortages"]), (6, []))
        self.solve_and_check(school, files, table, 224)

    def two_physics(self, teachers):
        """1·2·3반 묶음이 물리학·물리학·화학, 4반은 전원 지구과학"""
        school = School(self.folder, ["물리학", "화학", "지구과학"], pick=1, classes=4, staff={"과학(물리)": teachers})
        choices = [["지구과학"] if i >= 84 else ["화학" if i % 3 == 2 else "물리학"] for i in range(112)]
        sisu, files = self.place(school, choices, class_of=lambda i, _s: i // 28 + 1)
        return school, files, self.import_moves(sisu, files, school.credit)

    def test_한_묶음에_물리학_두_교실(self):
        school, files, table = self.two_physics(teachers=2)
        self.assertEqual({k: v for k, v in table["terms"]["1"].items() if k != "hours"}, {"waves": 1, "students": 112, "fixed": 1})
        self.assertEqual(table["shortages"], [])
        done = self.solve_and_check(school, files, table, 112)
        bundle = done["term"]["waves"][0]
        self.assertEqual(sorted(s["subject"] for s in bundle["sections"]), ["물리학", "물리학", "화학"])
        physics = [s["teachers"][0]["teacher"] for s in bundle["sections"] if s["subject"] == "물리학"]
        self.assertEqual(len(set(physics)), 2)
        same_time = {frozenset(h) for who in done["hours"].values() for subject, h in who.items() if subject != "지구과학"}
        self.assertEqual(len(same_time), 1, "묶음의 물리학·화학은 늘 같은 시간")

    def test_물리_교사가_한_명이면_차수_분리나_고정반을_안내한다(self):
        _school, _files, table = self.two_physics(teachers=1)
        self.assertEqual([(x["semester"], x["subjects"], x["rooms"], len(x["teachers"]), x["short"]) for x in table["shortages"]],
                         [(1, {"물리학": 2}, 2, 1, 1), (2, {"물리학": 2}, 2, 1, 1)])
        error = self.fail_job("timetable.assign", manduy=table["file"], semester=1)
        self.assertIn("차수를 나누거나 고정반으로", error)

    def test_물리학_세_교실에_교사_한_명(self):
        """R05: 부족을 한 번만, 정확한 수로 알린다. 다른 교과 교사를 허용하면 경고가 사라진다."""
        school = School(self.folder, ["물리학", "지구과학"], pick=1, classes=4, staff={"과학(물리)": 1, "과학(화학)": 2})
        choices = [["지구과학"] if i >= 84 else ["물리학"] for i in range(112)]
        sisu, files = self.place(school, choices, class_of=lambda i, _s: i // 28 + 1, fix_policy="금지")
        table = self.import_moves(sisu, files, school.credit)
        self.assertEqual([(x["subjects"], x["rooms"], len(x["teachers"]), x["short"]) for x in table["shortages"] if x["semester"] == 1],
                         [({"물리학": 3}, 3, 1, 2)])
        self.assertIn("부족 2명", table["shortages"][0]["message"])

        annual = json.loads(Path(table["file"]).read_text(encoding="utf-8"))
        for term in annual["terms"].values():
            chemistry = [t["name"] for t in term["roster"] if t["bucket"] == "과학(화학)"]
            physics = [s for w in term["waves"] for s in w["sections"] if s["subject"] == "물리학"]
            for section, name in zip(physics[1:], chemistry):          # 다른 교과 추가 허용
                term["extras"][section["id"]] = [name]
        Path(table["file"]).write_text(json.dumps(annual, ensure_ascii=False), encoding="utf-8")
        self.run_job("timetable.assign", manduy=table["file"], semester=1, seed=1)

    def test_고정반_허용과_금지(self):
        """R04: 반마다 전원 한 과목. 금지면 이동수업으로 남고, 허용이면 보낸 그대로 고정반이 된다. 양쪽 다 학생 시간표 일치"""
        names = ["물리학", "화학", "생명과학", "지구과학"]
        school = School(self.folder, names, pick=1, classes=4)
        choices = [[names[i // 28]] for i in range(112)]
        sisu = self.sisu(school)
        for policy, fixed in (("금지", 0), ("허용", 4)):
            with self.subTest(policy):
                files = self.place_grade(school, choices=choices, class_of=lambda i, _s: i // 28 + 1, fix_policy=policy,
                                         min_fixed=fixed)
                table = self.import_moves(self.count(sisu, files), files, school.credit)
                self.assertEqual(table["terms"]["1"]["fixed"], fixed)
                self.solve_and_check(school, files, table, 112)


class 학년_두개(Base):
    def school(self):
        return School(self.folder, {2: ["화학", "생명과학", "지구과학"], 3: ["세계사", "윤리와 사상", "세계시민과 지리"]},
                      pick=1, credit={2: 3, 3: 4}, classes=4)

    def test_2학기_두_학년_학점이_달라도_끝까지_이어진다(self):
        """R02·R06·R08: 한 학기에 2학년 3학점·3학년 4학점. 가져오기·재열기·시간표·학생 시간표가 모두 맞고, 1학기 자료는 그대로"""
        school = self.school()
        sisu = self.sisu(school)
        files = self.place_grade(school, 2) + self.place_grade(school, 3)
        counted = self.count(sisu, files)
        hours = {sem: {"grades": {"2": 3, "3": 4}} for sem in "12"}
        table = self.import_moves(counted, files, hours)
        for sem in "12":
            self.assertEqual({int(k.split(":")[0]): v for k, v in table["terms"][sem]["hours"].items()}, {2: 3, 3: 4})
        m, term2 = self.load_term(table["file"], 2)
        self.assertEqual(sorted({(w["grade"], w["hours"]) for w in term2["waves"]}), [(2, 3), (3, 4)], "저장 후 다시 열기")
        first = self.load_term(table["file"], 1)[1]

        done = self.solve_and_check(school, files, table, 224, semester=2, seconds=90)
        again = self.load_term(done["solved"]["file"], 1)[1]
        self.assertEqual((again["waves"], again["students"]), (first["waves"], first["students"]), "1학기 자료 보존")

        # R06: 이동수업 한 칸을 빼고, 다른 학생에게 한 칸을 더하면 비교기가 둘 다 찾아낸다
        right, names = checks.placement_side(done["back"])
        left = checks.timetable_side(done["term"], done["week"])
        broken = copy.deepcopy(right)
        (one, cells), (two, other) = sorted(broken.items())[:2]
        slot = sorted(cells)[0]
        del cells[slot]
        free = next((d, p) for d in "월화수목금" for p in range(1, 8) if (d, p) not in other)
        other[free] = ("화학", "가짜교사", f"{two[0]}-1")
        diffs = checks.compare_moving(left, broken, names)
        self.assertEqual(len(diffs), 2, diffs)
        self.assertIn(f"{one[0]}학년 {names[one]} {slot[0]}{slot[1]}교시", diffs[0] + diffs[1])
        self.assertIn(f"{two[0]}학년 {names[two]} {free[0]}{free[1]}교시", diffs[0] + diffs[1])

    def test_학점을_정하지_않은_학년은_알려_준다(self):
        """R02: 3학년 학점이 없으면 가져오기를 멈추고 어느 차수인지 알려 준다"""
        school = self.school()
        sisu = self.sisu(school)
        files = self.place_grade(school, 2) + self.place_grade(school, 3)
        sent = self.run_job("placement.export", placements=files)
        table = self.run_job("timetable.new", sisu=self.count(sisu, files))
        error = self.fail_job("timetable.import_moves", manduy=table["file"], moveplan=sent["moveplan"],
                              hours={"1": {"grades": {"2": 3}}, "2": {"grades": {"2": 3}}}, links_file=sent["links"])
        self.assertIn("3학년", error)
        self.assertIn("학점을 정하지 않았습니다", error)

    def test_두_학년_설정은_입력_순서와_무관하다(self):
        """R07: 같은 설정이면 순서와 관계없이 계산되고, 다른 설정이면 순서와 관계없이 같은 충돌을 알린다"""
        school = self.school()
        two = self.run_job("placement.import", students=school.students(grade=2), settings=school.placement(2))["files"][0]
        three = self.run_job("placement.import", students=school.students(grade=3), settings=school.placement(3))["files"][0]
        for cap in (30, 33):
            lock_classes(three, joint={"max_cap": cap})
            lock_classes(two, joint={"max_cap": 30})
            errors = []
            for order in ([two, three], [three, two]):
                job = self.manager.submit("placement.solve", placements=order, seconds=10).wait(400)
                errors.append(job.error)
                if cap == 30:
                    self.assertEqual(job.state, jobs.DONE, job.error)
                else:
                    self.assertEqual((job.state, job.error_kind), (jobs.FAILED, "input"))
            if cap == 33:
                self.assertEqual(errors[0], errors[1])
                self.assertIn("max_cap", errors[0])


class 연결함수(unittest.TestCase):
    """함수에 직접 넣은 입력으로 보는 시험(프로그램이 실제로 만드는 경로는 위 시험들이 본다)."""

    def wave(self, wid, label, homes, rooms, sync="2:M:1", hours=4):
        return {"id": wid, "grade": 2, "label": label, "hours": hours, "participants": homes, "sync": sync,
                "sections": [{"id": f"{wid}:{r}", "subject": s, "room": r, "fixed": None, "allowed": homes} for r, s in rooms]}

    def table(self, *rows):
        return {"rows": {f"1|{wid}": {"origin": origin, "group": "M", "label": origin.rsplit(":", 1)[1], "grade": 2, "fixed_sent": []}
                         for wid, origin in rows}}

    def matcher(self, blocks, known, wave_map):
        """match_by_id에 가짜 반편성 모듈과 가짜 시간표 ID를 넣는다."""
        from types import SimpleNamespace
        from mandu.stem.rules import links
        fake = SimpleNamespace(
            match_timetable=lambda project, sem, meta: ("원본추정", {}, {}),
            openpyxl=SimpleNamespace(load_workbook=lambda *a, **k: SimpleNamespace(close=lambda: None)),
            _tt_json_waves=lambda book: known, blocks_of=lambda project, sem: blocks, subject_key=lambda s: s)
        notes, unresolved = [], []
        match = links.match_by_id(fake, "가짜.xlsx", notes, unresolved, wave_map)
        project = SimpleNamespace(settings={"target_grade": 2})
        return match, project, notes, unresolved

    def same_shape(self):
        rooms = [{"room": 1, "subject": "물리학"}, {"room": 2, "subject": "화학"}]
        known = {(2, c): (w, "", {1: ("물리학", "가"), 2: ("화학", "나")}) for c, w in (("A1", "2:M:A"), ("B1", "2:M:B"))}
        rows = {f"1|2:M:{x}": {"origin": f"2:M:{x}", "group": "M", "label": x, "grade": 2, "rooms": [[1, "물리학"], [2, "화학"]], "fixed_sent": []}
                for x in "AB"}
        meta = {"codes": [(2, "A1"), (2, "B1")], "waves": [{"grade": 2, "codes": ["A1", "B1"]}]}
        return [{"label": "A", "mgroup": "M", "rooms": rooms}], known, {"rows": rows}, meta

    def test_W005_L3_다른_원본_두_차수가_한_차수로_이어지지_않는다(self):
        blocks, known, wave_map, meta = self.same_shape()
        match, project, _notes, unresolved = self.matcher(blocks, known, wave_map)
        labels = match(project, "1", meta)[0]
        self.assertEqual(labels, {"A1": "A", "B1": None})
        self.assertTrue(unresolved)

    def test_W005_L1_ID가_없는_시간표는_확정하지_않는다(self):
        blocks, _known, wave_map, meta = self.same_shape()
        match, project, _notes, unresolved = self.matcher(blocks, {}, wave_map)
        self.assertEqual(match(project, "1", meta)[0], {"A1": None, "B1": None}, "대응표가 있는데 ID 없는 시간표를 추정으로 이음")
        self.assertTrue(unresolved)
        match, project, _notes, unresolved = self.matcher(blocks, {}, None)
        self.assertEqual(match(project, "1", meta)[0], "원본추정")
        self.assertTrue(unresolved, "추정 연결에 확인 항목이 없음")

    def test_같은_차수에서_나눈_행만_합친다(self):
        """R03 ① 원본 하나의 물리학 2실·화학 1실은 원래 차수 하나로"""
        from mandu.stem.rules import links
        waves = [self.wave("2:M:A:1", "A-1", [1, 2, 3], [(1, "물리학"), (3, "화학")]), self.wave("2:M:A:2", "A-2", [1, 2, 3], [(2, "물리학")])]
        student = {"name": "가", "assignments": {"2:M:A:2": "2:M:A:2:2"}}
        merged, people = links.merge_split_rows(waves, [student], self.table(("2:M:A:1", "2:M:A"), ("2:M:A:2", "2:M:A")))
        self.assertEqual([(w["id"], len(w["sections"])) for w in merged], [("2:M:A", 3)])
        self.assertEqual(people[0]["assignments"], {"2:M:A": "2:M:A:2:2"})

    def test_참여_반이_겹치지_않으면_그대로_둔다(self):
        """R03 ② 반 묶음별로 따로 움직이는 행"""
        from mandu.stem.rules import links
        waves = [self.wave("2:M:A", "A", [1, 2], [(1, "물리학")]), self.wave("2:M:B", "B", [3, 4], [(3, "물리학")])]
        merged, _ = links.merge_split_rows(waves, [], self.table(("2:M:A", "2:M:A"), ("2:M:B", "2:M:B")))
        self.assertEqual([w["id"] for w in merged], ["2:M:A", "2:M:B"])

    def test_다른_차수가_같은_반을_쓰면_합치지_않고_알린다(self):
        """R03 ③ A(1·2반)·B(3·4반)·C(2·3반)처럼 이어진 겹침, ④ 대응표가 없는 겹침"""
        from mandu.stem.rules import links
        waves = [self.wave("2:M:A", "A", [1, 2], [(1, "물리학")]), self.wave("2:M:B", "B", [3, 4], [(3, "물리학")]),
                 self.wave("2:M:C", "C", [2, 3], [(2, "화학")])]
        with self.assertRaisesRegex(links.LinkError, "서로 다른 차수"):
            links.merge_split_rows(waves, [], self.table(("2:M:A", "2:M:A"), ("2:M:B", "2:M:B"), ("2:M:C", "2:M:C")))
        with self.assertRaisesRegex(links.LinkError, "대응표가 없어"):
            links.merge_split_rows(waves, [])

    def test_가장_구체적인_학점이_이긴다(self):
        """R02 같은 학년 안에서 그룹·차수 학점이 다를 때"""
        from mandu.stem.rules import links
        waves = [self.wave("2:G1:A", "A", [1], [], sync="s1"), self.wave("2:G1:B", "B", [2], [], sync="s2"),
                 self.wave("2:G2:C", "C", [3], [], sync="s3")]
        got = links.resolve_hours({"1": {"default": 4, "groups": {"G2": 2}, "waves": {"2:G1:B": 3}}}, "1", waves)
        self.assertEqual(got, {"2:G1:A": (4, "학기 기본값"), "2:G1:B": (3, "차수"), "2:G2:C": (2, "그룹")})
        self.assertEqual(links.resolve_hours({"1": 4, "2": 3}, "2", waves[:1]), {"2:G1:A": (3, "학기 기본값")})
        with self.assertRaisesRegex(links.LinkError, "1~5 정수"):
            links.resolve_hours(7, "1", waves[:1])


class 취소(Base):
    def test_한_사람이_취소해도_다른_계산은_끝까지_간다(self):
        school = School(self.folder, ["화학", "생명과학", "지구과학", "세계사", "윤리와 사상"], pick=2)
        files = self.run_job("placement.import", students=school.students(), settings=school.placement())["files"]
        mine = self.manager.submit("placement.solve", placements=files, seconds=300, owner="갑")
        other = self.manager.submit("placement.solve", placements=files, seconds=20, owner="을")
        time.sleep(12)
        self.assertEqual((mine.state, other.state), (jobs.RUNNING, jobs.RUNNING))
        asked = time.time()
        self.manager.cancel(mine.id)
        mine.wait(60)
        self.assertLess(time.time() - asked, 30)
        self.assertTrue(mine.stopped)
        other.wait(120)
        self.assertEqual(other.state, jobs.DONE, other.error)
        self.assertFalse(other.stopped)
        self.assertEqual(other.value["unassigned"], 0)

    def test_기다리던_작업도_취소된다(self):
        school = School(self.folder, ["화학", "세계사"], pick=1)
        path = school.students()
        first = self.manager.submit("placement.import", cores=99, students=path)
        second = self.manager.submit("placement.import", cores=99, students=path)
        self.assertEqual(second.state, jobs.WAITING)
        self.manager.cancel(second.id)
        self.assertEqual(second.state, jobs.CANCELLED)
        self.assertEqual(first.wait(60).state, jobs.DONE)


class 오류(Base):
    def test_입력_오류는_까닭을_알려_준다(self):
        school = School(self.folder, ["화학", "세계사"], pick=1)
        error = self.fail_job("placement.import", students=school.curriculum())
        self.assertTrue(error)


if __name__ == "__main__":
    unittest.main()
