# align_sections.py: for each VOD video section clips/nickvod_2946220229_v<A>-<B>.mp4, find its true start in VOD seconds by
# cross-correlating its audio (first 20 s, 8 kHz mono) against the audio tail asr/vodtail_30300.wav (VOD 30300 + t). Silent: decode only.
import subprocess, sys, glob, re, numpy as np, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
SR = 8000
def pcm(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", path] + (["-t", str(t)] if t else []) + ["-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.int16).astype(np.float32)
for f in sorted(glob.glob("clips/nickvod_2946220229_v*-*.mp4")):
    a, b = map(int, re.search(r"_v(\d+)-(\d+)", f).groups())
    seg = pcm(f, 5, 20)                       # 20 s starting 5 s into the section (skip any pre-roll)
    ref = pcm("asr/vodtail_30300.wav", a - 30300 - 10, 40)   # 40 s window around the nominal start + 5
    seg = (seg - seg.mean()) / (seg.std() + 1e-6); ref = (ref - ref.mean()) / (ref.std() + 1e-6)
    n = len(ref) + len(seg); F = 1 << (n - 1).bit_length()
    xc = np.fft.irfft(np.fft.rfft(ref, F) * np.conj(np.fft.rfft(seg, F)), F)[: len(ref) - len(seg) + 1]
    k = int(np.argmax(xc)); peak = xc[k] / len(seg)
    true_start = (a - 10) + k / SR - 5      # VOD second at section t=0
    print(f"{f}: nominal {a}  true start {true_start:.3f}  offset {true_start - a:+.3f} s  peak r={peak:.2f}")
