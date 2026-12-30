"""개인 시간표 요청 분리와 담임 회신 오류의 익명성."""
import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from types import SimpleNamespace

from mandu.grapes.placement import placement_ws


class ReviewTests(unittest.TestCase):
    def test_match_is_scoped_to_one_request_and_restored_on_error(self):
        module = SimpleNamespace(match_timetable="original")
        started = Event()
        entered = Event()

        def second_request():
            started.set()
            with placement_ws._personal_match(module, "second"):
                entered.set()
                return module.match_timetable

        with ThreadPoolExecutor(max_workers=1) as pool:
            with self.assertRaisesRegex(ValueError, "조회 중단"):
                with placement_ws._personal_match(module, "first"):
                    result = pool.submit(second_request)
                    self.assertTrue(started.wait(3))
                    self.assertFalse(entered.wait(0.1))
                    self.assertEqual(module.match_timetable, "first")
                    raise ValueError("조회 중단")
            self.assertEqual(result.result(timeout=3), "second")
        self.assertEqual(module.match_timetable, "original")

    def test_review_error_tells_which(self):
        module = SimpleNamespace(read_review_files=lambda *_: {
            "requests": [], "problems": ["가상학생: 지금 작업에 없는 학생"],
        })
        with self.assertRaisesRegex(ValueError, "회신 1건") as error:
            placement_ws._read_and_plan_review(module, None, ["reply.mbrev"], "test")
        self.assertIn("가상학생", str(error.exception))
