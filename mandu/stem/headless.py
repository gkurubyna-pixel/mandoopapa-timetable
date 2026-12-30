"""PySide6 자리를 채우는 빈 껍데기.

원본 세 파일은 맨 위에서 PySide6를 불러오고 화면 클래스를 정의한다. 계산만 할 때는
화면이 필요 없으므로, 무엇을 불러도 아무 일도 하지 않는 가짜 모듈을 끼워 넣는다.
계산 프로세스(mandu.stem.worker)에서만 쓴다. 화면을 실제로 띄우는 프로그램에서는 쓰지 않는다.
"""
import re
import sys
import types

_MODULES = ("QtCore", "QtGui", "QtWidgets")


class _Meta(type):
    def __getattr__(cls, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return Blank()

    def __or__(cls, other):
        return Blank()


class Blank(metaclass=_Meta):
    """속성을 읽어도, 불러도, 더해도 다시 빈 껍데기가 나온다."""

    def __init__(self, *args, **kwargs):
        pass

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return Blank()

    def __call__(self, *args, **kwargs):
        return Blank()

    def __or__(self, other):
        return self

    __ror__ = __and__ = __add__ = __or__

    def __int__(self):
        return 0

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return False


class _Module(types.ModuleType):
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        value = _Meta(name, (Blank,), {})
        setattr(self, name, value)
        return value


def install():
    """가짜 PySide6를 끼운다. 여러 번 불러도 된다."""
    if isinstance(sys.modules.get("PySide6.QtCore"), _Module):
        return
    if "PySide6" in sys.modules:
        raise RuntimeError("진짜 PySide6가 이미 불려 있습니다. 계산은 별도 프로세스(mandu.stem.worker)에서 실행하세요.")
    package = types.ModuleType("PySide6")
    package.__path__ = []
    for name in _MODULES:
        module = _Module("PySide6." + name)
        module.__all__ = []
        setattr(package, name, module)
        sys.modules["PySide6." + name] = module
    sys.modules["PySide6"] = package


def allow_star_import(source):
    """`from PySide6.QtWidgets import *`가 원본에 나오는 Q로 시작하는 이름을 모두 내주게 한다."""
    module = sys.modules["PySide6.QtWidgets"]
    names = set(module.__all__) | set(re.findall(r"\bQ[A-Z]\w+", source))
    module.__all__ = sorted(names)
