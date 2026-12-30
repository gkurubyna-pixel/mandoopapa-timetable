"""파일 바꿔 넣기. 윈도우에서는 다른 곳이 그 파일을 읽는 짧은 순간에 바꾸기가 거절되므로 조금씩 기다려 다시 한다."""
import json
import os
import time
import uuid
from pathlib import Path

WAITS = (.01, .02, .05, .1, .2, .4, .8, 1.5)


def swap(temp, path):
    for wait in WAITS:
        try:
            return os.replace(temp, path)
        except PermissionError:
            if os.name != "nt":
                raise
            time.sleep(wait)
    return os.replace(temp, path)


def write_json(path, data, *, mode=None, indent=None, default=None):
    """같은 폴더의 임시 파일에 UTF-8로 쓴 뒤 원본을 바꾼다."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f".{uuid.uuid4().hex}.tmp")
    fd = None if mode is None else os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        if fd is None:
            temp.write_text(json.dumps(data, ensure_ascii=False, indent=indent, default=default), encoding="utf-8")
        else:
            with os.fdopen(fd, "w", encoding="utf-8") as out:
                json.dump(data, out, ensure_ascii=False, indent=indent, default=default)
        swap(temp, path)
    finally:
        temp.unlink(missing_ok=True)
