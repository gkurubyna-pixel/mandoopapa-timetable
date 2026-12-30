"""T-012 구현 전 호환성 대조. 기존 원본의 공개 함수와 저장된 설정만 사용한다."""
import copy
import unittest
from pathlib import Path

from mandu.stem import programs
from .fake_data import School, lock_classes
from .test_flow import Base


class Staffing(unittest.TestCase):
    def test_scenarios(self):
        m = programs.load("timetable")
        data = dict(app="정원·시수 계산기", teachers={"정보": 2.5}, temps_s={"정보": [1, 0]},
                    scenarios=[{"delta": {"정보": 1}}, {"delta_s2": {"정보": 2}}], active=1)
        before = copy.deepcopy(data)
        for selected, index, expected in [(None, 1, (3, 4)), (0, 0, (4, 3))]:
            result = m.read_adjusted_sisu_data(data, selected)
            self.assertEqual(result["staffing_source"]["scenario_index"], index)
            self.assertEqual(tuple(result["counts"][s]["정보"] for s in "12"), expected)
        self.assertEqual(data, before)
        for invalid in (-1, 99, True):
            result = m.read_adjusted_sisu_data(dict(data, active=invalid))
            self.assertEqual(result["staffing_source"]["scenario_index"], 0)
        stored = m.read_adjusted_sisu_data(dict(data, scenarios=[]))
        self.assertIsNone(stored["staffing_source"]["scenario_index"])
        self.assertEqual(tuple(stored["counts"][s]["정보"] for s in "12"), (3, 2))


class Resources(Base):
    def test_overlapping_saved_limits_and_shared(self):
        names = ["물리학", "화학", "지구과학"]
        school = School(self.folder, {2: names, 3: names}, pick=1, classes=4)
        # 학년마다 물리학 2개, 화학과 지구과학 각 1개. 고정반 금지로 한 차수에 네 교실이 필요하다.
        choices = [[(names + names[:1])[i % 4]] for i in range(112)]
        limits = [dict(sem='1', subjects=names[:1], max=2, shared=True),
                  dict(sem='1', subjects=names[:2], max=3, shared=False)]
        files = []
        for grade in [2, 3]:
            path = self.run_job("placement.import", students=school.students(choices, grade=grade),
                                settings=school.placement(grade))["files"][0]
            lock_classes(path, class_of=lambda i, _: i // 28 + 1, fix_policy="금지", joint=dict(resources=limits))
            files.append(path)
        originals = [Path(f).read_bytes() for f in files]
        result = self.run_job("placement.solve", placements=files[::-1], seed=42, seconds=12)
        self.assertEqual((result["valid"], result["unassigned"], result["errors"]), (True, 0, []))
        engine = programs.load("placement")
        projects = [engine.Project.load(path) for path in result["files"]]
        self.assertEqual(len(projects), 2)
        for p in projects:
            self.assertEqual(p.settings["joint"]["resources"], limits)
            rooms = [r for b in engine.blocks_of(p, "1") for r in b["rooms"] if not r.get("fixed")]
            self.assertCountEqual([r["subject"] for r in rooms], names + names[:1])
        config = copy.deepcopy(projects[0].settings["joint"])
        score = engine.joint_score(projects, config)
        self.assertEqual(score["raw"].get("V2", 0), 0)
        self.assertGreater(score["raw"].get("A1", 0), 0)
        config["resources"][0]["shared"] = False
        self.assertEqual(engine.joint_score(projects, config)["raw"].get("A1", 0), 0)
        config["resources"][0]["max"] = 1
        self.assertGreater(engine.joint_score(projects, config)["raw"].get("V2", 0), 0)
        config["resources"][0]["max"] = 0
        with self.assertRaisesRegex(ValueError, "1 이상"):
            engine.joint_validate(projects, config)
        self.assertEqual([Path(f).read_bytes() for f in files], originals)

    def test_fixed_hours_and_simultaneous_demand(self):
        names = ["정보", "일본어"]
        school = School(self.folder, names, pick=1, credit=3, classes=8,
                        staff={"정보": 4, "일본어": 4})
        choices = [["정보" if i < 84 or i >= 168 and i % 2 else "일본어"] for i in range(224)]
        limits = [dict(sem=s, subjects=[name], max=1, shared=False) for s in "12" for name in names]
        sisu, files = self.place(school, choices, class_of=lambda i, _: i // 28 + 1, min_fixed=6)
        m = programs.load("placement")
        project = m.Project.load(files[0])
        config = dict(project.settings["joint"], resources=limits)
        for sem in "12":
            moving = [r["subject"] for b in m.blocks_of(project, sem) for r in b["rooms"] if not r.get("fixed")]
            self.assertCountEqual(moving, names)
        self.assertEqual(m.joint_score([project], config)["raw"].get("V2", 0), 0)
        timetable = self.import_moves(sisu, files, school.credit)
        self.assertEqual(timetable["shortages"], [])
        for term in timetable["weekly"]:
            self.assertEqual(timetable["terms"][str(term["semester"])]["fixed"], 6)
            totals = [(c["subject"], c["hours"]) for g in term["groups"]
                      for c in g["courses"] if c["subject"] in names]
            self.assertCountEqual(totals, [("정보", 12), ("일본어", 12)])
