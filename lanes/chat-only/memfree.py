"""Prints '<MB free RAM> <MB commit headroom>' (Windows GlobalMemoryStatusEx). Used by gpuq.sh's memory gate (AW hub, 16 Dec 2026)."""
import ctypes


class MS(ctypes.Structure):
    _fields_ = [('len', ctypes.c_ulong), ('load', ctypes.c_ulong), ('phys', ctypes.c_ulonglong), ('avail_phys', ctypes.c_ulonglong),
                ('page', ctypes.c_ulonglong), ('avail_page', ctypes.c_ulonglong), ('virt', ctypes.c_ulonglong),
                ('avail_virt', ctypes.c_ulonglong), ('ext', ctypes.c_ulonglong)]


m = MS(); m.len = ctypes.sizeof(MS)
ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
print(m.avail_phys >> 20, m.avail_page >> 20)
