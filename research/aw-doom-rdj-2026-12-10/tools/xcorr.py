# xcorr.py (aw-doom-rdj, 10 Dec 2026): find where a reference snippet (a re-cut's audio) sits inside a longer source section.
# Silent: decodes with ffmpeg to 16 kHz mono float, FFT cross-correlation, prints the best offset and a peak-to-median score.
#   python -I tools/xcorr.py <ref media> <ref_start_s> <ref_dur_s> <candidate media> [<candidate media> ...]
import subprocess, sys
import numpy as np

SR = 16000

def load(path, ss=None, dur=None):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if ss is not None:
        cmd += ["-ss", str(ss)]
    cmd += ["-i", path]
    if dur is not None:
        cmd += ["-t", str(dur)]
    cmd += ["-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

def main():
    ref_path, rs, rd = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    ref = load(ref_path, rs, rd)
    ref = (ref - ref.mean()) / (ref.std() + 1e-9)
    for cand in sys.argv[4:]:
        x = load(cand)
        if len(x) < len(ref):
            print(f"{cand}: shorter than the reference"); continue
        x = (x - x.mean()) / (x.std() + 1e-9)
        n = 1 << int(np.ceil(np.log2(len(x) + len(ref))))
        c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(ref, n)), n)[: len(x) - len(ref) + 1]
        c = np.abs(c) / len(ref)
        i = int(np.argmax(c))
        score = c[i] / (np.median(c) + 1e-9)
        print(f"{cand.split('/')[-1]}: best offset {i / SR:.2f} s, corr {c[i]:.3f}, peak/median {score:.1f}")

if __name__ == "__main__":
    main()
