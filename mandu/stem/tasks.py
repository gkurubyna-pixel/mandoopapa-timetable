"""계산 작업의 이름표. 줄기는 어떤 작업이 있는지 모르고, 포도알이 @task로 올린 것만 안다.

계산 프로세스는 작업 이름의 앞부분('sisu.report' → sisu)으로 그 포도알만 부른다.
"""
import importlib

TASKS = {}


class TaskError(ValueError):
    """사용자가 입력을 고쳐야 하는 문제."""


class CheckCounts(TaskError):
    def __init__(self, rows):
        self.rows = rows
        super().__init__("수강 신청 인원을 확인하세요.\n" + "\n".join(f"{g}학년 {s}학기 {name}: {n}명" for g, s, name, n in rows))


def task(name):
    def register(func):
        TASKS[name] = func
        return func
    return register


def find(name):
    if name not in TASKS:
        importlib.import_module(f"mandu.grapes.{name.split('.')[0]}.tasks")
    return TASKS[name]
