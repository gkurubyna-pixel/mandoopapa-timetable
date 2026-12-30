"""기기별 기본값과 시스템 호출. 계산 정책과 화면 구성은 호출자가 결정한다."""
import ctypes
import os
import subprocess
import sys
from subprocess import SubprocessError

SIPS = "/usr/bin/sips" if os.path.isfile("/usr/bin/sips") else ""


def cpu_count():
    return os.cpu_count()


def read_pages(reader, path, folder, most):
    return subprocess.run(["/usr/bin/osascript", "-l", "JavaScript", str(reader), str(path),
                           str(folder), str(most)], capture_output=True, text=True, timeout=180)


def resize_jpeg(src, dst, size, quality=None):
    if SIPS:
        opts = ["-s", "formatOptions", str(quality)] if quality else []
        done = subprocess.run([SIPS, "-Z", str(size), "-s", "format", "jpeg", *opts,
                               str(src), "--out", str(dst)], capture_output=True, timeout=15)
        return done.returncode == 0 and dst.is_file() and dst.stat().st_size > 0
    try:
        from PIL import Image, ImageOps
        with Image.open(src) as source:
            image = ImageOps.exif_transpose(source).convert("RGB")
            image.thumbnail((size, size))
            image.save(dst, format="JPEG", quality=int(quality or 78))
        return True
    except (ImportError, OSError, ValueError):
        return False


def memory_pressure():
    free, size = ctypes.c_int(100), ctypes.c_size_t(4)
    ctypes.CDLL(None).sysctlbyname(b"kern.memorystatus_level", ctypes.byref(free), ctypes.byref(size), None, ctypes.c_size_t(0))
    return 100 - free.value


def ticks():
    """부팅한 뒤 CPU가 (일한, 전체) 시간. 맥이 아니면 None."""
    if sys.platform != "darwin":
        return None
    lib, out, count = ctypes.CDLL("/usr/lib/libSystem.dylib"), (ctypes.c_uint32 * 4)(), ctypes.c_uint32(4)
    if lib.host_statistics(ctypes.c_uint32(_host(lib)), 3, out, ctypes.byref(count)):
        return None
    user, system, idle, nice = out
    return user + system + nice, user + system + nice + idle


def _host(lib, kept=[]):        # noqa: B006  권한 번호는 한 번만 받아 둔다
    if not kept:
        lib.mach_host_self.restype = ctypes.c_uint32
        kept.append(lib.mach_host_self())
    return kept[0]


def prefer_performance_cores():
    """macOS에서 계산 워커와 하위 CP-SAT 스레드가 고성능 코어(P/Super)에 우선 배치되도록 QoS를 올린다."""
    if sys.platform != "darwin":
        return False
    try:
        lib = ctypes.CDLL("/usr/lib/libSystem.B.dylib")
        # QOS_CLASS_USER_INITIATED = 0x19: 고성능 코어 우선 배정, 자식 스레드에 상속
        return lib.pthread_set_qos_class_self_np(ctypes.c_uint(0x19), ctypes.c_int(0)) == 0
    except OSError:
        return False
