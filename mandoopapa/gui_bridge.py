"""원본 시간표 화면(4.0)을 띄우되 계산은 판만두 알고리즘으로 하게 연결한다.

원본 파일은 고치지 않는다. 불러온 뒤 두 가지만 바꾼다.
- 화면 쪽 채점 함수에도 판만두와 같은 조정(벌점 D_clean, 같은 차수 같은 과목 허용 규칙)을 끼운다.
- 원본 엔진이 계산 프로세스를 띄울 때 쓰는 명령(engine_command)을 engine_bridge.py로 바꾼다.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BRIDGE = Path(__file__).resolve().with_name("engine_bridge.py")


def load():
    from mandu.stem import programs

    path = programs.LEGACY / programs.FILES["timetable"]
    spec = importlib.util.spec_from_file_location("mandoopapa_gui_timetable", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    programs.ADJUST["timetable"](module)
    original = module.backend

    def backend():
        T = original()
        if not getattr(T, "_mandoopapa_bridge", False):
            T.engine_command = lambda: (sys.executable, ["-B", str(BRIDGE)])
            T._mandoopapa_bridge = True
        return T

    module.backend = backend
    return module


def main():
    module = load()
    sys.argv = [str(programs_path())]
    return module.main()


def programs_path():
    from mandu.stem import programs
    return programs.LEGACY / programs.FILES["timetable"]


if __name__ == "__main__":
    sys.exit(main())
