import json
import tempfile
import unittest
from unittest.mock import patch

from mandu.stem import jobs


class TimetableCores(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.manager = jobs.JobManager(folder.name, cores=11)
        for name in ("threading.Thread.start", "subprocess.Popen"):
            mock = patch(name)
            mock.start()
            self.addCleanup(mock.stop)

    def automatic(self, expected):
        job = self.manager.submit("timetable.solve", cores=0, resume=True)
        self.assertEqual(job.state, jobs.RUNNING)
        self.assertEqual(job.cores, expected)
        order = json.loads((job.folder / "작업.json").read_text())
        self.assertEqual(order["cores"], expected)
        self.assertTrue(order["args"]["resume"])

    def test_idle(self):
        self.automatic(10)

    def test_shared(self):
        self.manager.submit("other", cores=2)
        self.automatic(9)

    def test_wait_then_recalculate(self):
        first = self.manager.submit("other", cores=4)
        job = self.manager.submit("timetable.solve", cores=0)
        self.assertEqual(job.state, jobs.WAITING)
        first.state = jobs.DONE
        self.manager._start_waiting()
        self.assertEqual(job.cores, 10)
        self.assertEqual(job.state, jobs.RUNNING)

    def test_small_and_explicit(self):
        self.manager.cores = 3
        self.automatic(3)
        self.assertEqual(self.manager.submit("timetable.solve", cores=1).cores, 1)
        self.assertEqual(self.manager.submit("other", cores=0).cores, 1)
