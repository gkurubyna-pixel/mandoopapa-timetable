"""설치된 포도알의 선언을 한 번 읽는다. 계산 프로세스와 서버가 같은 허용 목록을 쓴다."""
import importlib
import pkgutil
import re
from pathlib import Path

from mandu import grapes

FILE_ARGS, FILE_FIELDS, RESULT_FIELDS = {}, {}, {}
CHECK, CLEAN, DOWNLOAD = {}, {}, {}
COUNTS, AUTO, ANNUAL, SAVED = set(), set(), set(), set()
EXTENSIONS = {".xlsx", ".json"}
INTERNAL, COPY, INSPECT, BROKEN = [], [], [], set()


def register(owner, module):
    if type(module.CONTRACT_VERSION) is not int or module.CONTRACT_VERSION != 1:
        raise ValueError("지원하지 않는 작업 계약")
    names = module.RESULT_FIELDS.keys()
    if not all(n.startswith(owner + ".") for n in names) or not module.FILE_ARGS.keys() <= names:
        raise ValueError("작업 주인과 결과 계약을 확인하세요.")
    if names & RESULT_FIELDS.keys() or EXTENSIONS.intersection(module.EXTENSIONS):
        raise ValueError("작업 또는 확장자 중복")
    FILE_ARGS.update(module.FILE_ARGS)
    FILE_FIELDS.update(module.FILE_FIELDS)
    RESULT_FIELDS.update(module.RESULT_FIELDS)
    EXTENSIONS.update(module.EXTENSIONS)
    SAVED.update(module.SAVED)
    COPY.extend(module.COPY)
    if getattr(module, "INTERNAL", False):
        INTERNAL.append(owner + ".")
    for target, key in ((COUNTS, "COUNTS"), (AUTO, "AUTO"), (ANNUAL, "ANNUAL"), (DOWNLOAD, "DOWNLOAD")):
        target.update(getattr(module, key, ()))
    for dest, attr in ((CHECK, "check_count"), (CLEAN, "result_value")):
        if hasattr(module, attr):
            dest.update(dict.fromkeys(names, getattr(module, attr)))
    INSPECT.extend(getattr(module, "INSPECT", ()))


def identify(kind, *args):
    for source, _, fn in INSPECT:
        if source == kind and (result := fn(*args)):
            return result
    return None


def _discover():
    for found in pkgutil.iter_modules(grapes.__path__):
        path = f"{grapes.__name__}.{found.name}.contract"
        if not found.ispkg or not any((Path(base) / found.name / "contract.py").exists() for base in grapes.__path__):
            continue
        targets = (FILE_ARGS, FILE_FIELDS, RESULT_FIELDS, CHECK, CLEAN, DOWNLOAD, COUNTS,
                   AUTO, ANNUAL, SAVED, EXTENSIONS, INTERNAL, COPY, INSPECT)
        snapshots = [v.copy() for v in targets]
        try:
            register(found.name, importlib.import_module(path))
        except Exception:
            for target, old in zip(targets, snapshots):
                target.clear()
                if isinstance(target, list):
                    target.extend(old)
                else:
                    target.update(old)
            BROKEN.add(found.name)


_discover()
INTERNAL = tuple(INTERNAL)
COPY_PATTERN = "(?:" + "|".join(map(re.escape, COPY)) + ")" if COPY else "(?!)"
INSPECT.sort(key=lambda row: row[1])
