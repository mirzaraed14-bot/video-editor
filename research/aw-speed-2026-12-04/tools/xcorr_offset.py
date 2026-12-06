# xcorr_offset.py <section.wav 16k mono> <full_audio.wav 16k mono> <section_start_video_s> <search_from_audio_s> <search_to_audio_s> [probe_from_s probe_len_s]
# Finds where a YouTube section's sound sits in the publisher audio (FFT cross-correlation, PHAT-weighted), and prints the
# offset  V = A + k  for that section. Read-only, silent (aw-speed-dec4, 4 Dec 2026).
import sys, wave
import numpy as np

def load(p, a=None, b=None):
    w = wave.open(p, "rb"); sr = w.getframerate(); n = w.getnframes()
    s = 0 if a is None else max(0, int(a * sr)); e = n if b is None else min(n, int(b * sr))
    w.setpos(s); x = np.frombuffer(w.readframes(e - s), dtype=np.int16).astype(np.float32)
    return x / 32768.0, sr, s / sr

sec, sr1, _ = load(sys.argv[1])
v0 = float(sys.argv[3]); a0, a1 = float(sys.argv[4]), float(sys.argv[5])
ref, sr2, ref_t0 = load(sys.argv[2], a0, a1)
assert sr1 == sr2 == 16000
pf = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0; pl = float(sys.argv[7]) if len(sys.argv) > 7 else 60.0
probe = sec[int(pf * sr1): int((pf + pl) * sr1)]   # a probe window of the section (default: its first 60 s)
n = 1 << int(np.ceil(np.log2(len(ref) + len(probe))))
X = np.fft.rfft(ref, n) * np.conj(np.fft.rfft(probe, n))
X /= np.abs(X) + 1e-9
cc = np.fft.irfft(X, n)[: len(ref)]
lag = int(np.argmax(cc)); peak = cc[lag]; second = np.sort(cc)[-50]
a_at_sec0 = ref_t0 + lag / sr1 - pf
print(f"[probe {pf:.0f}+{pl:.0f}s] section file t=0 (V {v0:.2f}s) = audio {a_at_sec0:.3f}s  ->  V = A + {v0 - a_at_sec0:+.3f}s   (peak {peak:.4f}, 50th {second:.4f}, ratio {peak / max(second, 1e-9):.1f})")
