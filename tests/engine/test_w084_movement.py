import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from mandu.stem import programs, timetable_penalty

from mandu.grapes.timetable import timetable_runs as runs


class MovementTests(unittest.TestCase):
    def test_full_search_removes_only_temporary_locks(self):
        m = programs.load("timetable")
        table, subjects = m.decode_books(m.new_annual()["terms"]["1"])
        m.write_json_sheet(table, m.PARTIAL_EDIT_SHEET, {"active": True, "pins": {"a": 1}})
        locks = {"b": {"grade": 2, "day": "월", "period": 2}}
        m.write_json_sheet(table, "차수잠금ID", locks)
        self.assertTrue(m.partial_movement_locks(table))
        runs.prepare_full_search(m, table, subjects)
        self.assertNotIn(m.PARTIAL_EDIT_SHEET, table)
        self.assertEqual(m.read_json_sheet(table, "차수잠금ID", {}), locks)

    def test_preserve_legacy_workers_and_override_only_count(self):
        solve = Mock()
        engine = SimpleNamespace(solve_with_stop=solve)
        solver = SimpleNamespace(parameters=SimpleNamespace(num_search_workers=1, max_time_in_seconds=60))

        def generate():
            engine.solve_with_stop(solver)
            self.assertEqual(solver.parameters.num_search_workers, 1)
            self.assertEqual(solver.parameters.max_time_in_seconds, 60)
            return {"status": "FEASIBLE"}

        m = SimpleNamespace(backend=lambda: engine, policy_start_placement=Mock(), solve_movement_candidate=generate,
                            staged_config=lambda book: {"rounds": 6}, optimize_policy=None, policy_metrics=None)
        with tempfile.TemporaryDirectory() as folder:
            with runs.observe(m, Path(folder), dict(mode="balance", total_seconds=60, budget_mode="total"), 10, 2):
                self.assertEqual(m.staged_config(None)["rounds"], 2)
                m.solve_movement_candidate()
                self.assertIs(engine.solve_with_stop, solve)
            progress = runs.progress(folder)
            self.assertEqual(progress["generated"], 1)
            self.assertEqual(progress["workers"], 10)
            self.assertEqual(progress["rules"], timetable_penalty.RULES)
            self.assertGreaterEqual(progress["cpu"], 0)
            self.assertIs(m.solve_movement_candidate, generate)
            self.assertEqual(m.staged_config(None)["rounds"], 6)

    def test_no_stall_cutoff_or_time_transfer(self):
        clock = [100.0]
        limits = []
        callback = SimpleNamespace(on_solution_callback=lambda: None, ObjectiveValue=lambda: 10)
        model = SimpleNamespace(HasObjective=lambda: True)

        def solve(solver, model, requested, callback):
            callback.on_solution_callback()
            clock[0] += 90
            return requested()

        def optimize(engine, model, x, meta, puzzles, slots, seconds, mode):
            limits.append(seconds)
            return m.policy_solve_with_stop(None, model, lambda: False, callback)

        engine = SimpleNamespace(solve_with_stop=Mock())
        m = SimpleNamespace(backend=lambda: engine, policy_start_placement=lambda *args: {0: 1},
                            solve_movement_candidate=lambda: {"status": "FEASIBLE"},
                            staged_config=Mock(), optimize_policy=optimize, policy_solve_with_stop=solve,
                            policy_metrics=lambda *args: {"balance": 10})
        cfg = dict(mode="balance", total_seconds=600, budget_mode="total", search="staged")
        with tempfile.TemporaryDirectory() as folder, patch.object(runs.time, "monotonic", lambda: clock[0]):
            with runs.observe(m, Path(folder), cfg):
                m.policy_start_placement(engine, {"units": [{}]})
                m.solve_movement_candidate()
                args = (engine, model, {}, {}, [], [], 300, "balance")
                self.assertFalse(m.optimize_policy(*args))
                self.assertFalse(m.optimize_policy(*args))
            self.assertEqual(limits, [300, 300])

    def test_cancel_restores_engine(self):
        engine = SimpleNamespace(solve_with_stop=Mock())
        solve = engine.solve_with_stop
        generate = Mock(side_effect=InterruptedError)
        m = SimpleNamespace(backend=lambda: engine, policy_start_placement=Mock(), solve_movement_candidate=generate, staged_config=Mock())
        with self.assertRaises(InterruptedError):
            with runs.movement_search(m, None, dict(generated=0), Mock()):
                m.solve_movement_candidate()
        self.assertIs(engine.solve_with_stop, solve)
        self.assertIs(m.solve_movement_candidate, generate)
