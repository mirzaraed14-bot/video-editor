# Silent check: is the steady sound under the voice a hum (fixed lines at mains multiples) or music (held notes that
# start and stop, on a semitone grid)? Reads 16 kHz mono WAVs made with ffmpeg. numpy only. Nothing is played.
import sys, wave, json, math
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
N, HOP, SR = 4096, 512, 16000
def load(p):
    w = wave.open(p, "rb"); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0; w.close(); return a
def analyse(p):
    a = load(p); win = np.hanning(N)
    frames = [a[i:i+N] * win for i in range(0, len(a) - N, HOP)]
    S = np.abs(np.fft.rfft(np.array(frames), axis=1)); db = 20 * np.log10(S + 1e-9)
    f = np.fft.rfftfreq(N, 1 / SR); lo, hi = np.searchsorted(f, 90), np.searchsorted(f, 3000)
    K = 12  # +-47 Hz neighbourhood
    peaks = np.zeros_like(db, dtype=bool)
    for t in range(db.shape[0]):
        row = db[t]
        for k in range(lo, hi):
            if row[k] > row[k-1] and row[k] >= row[k+1]:
                nb = np.median(np.r_[row[k-K:k-2], row[k+3:k+K+1]])
                if row[k] - nb > 15: peaks[t, k] = True
    T = db.shape[0]; dur = len(a) / SR
    pers = peaks.mean(axis=0)
    # steady lines: a bin (or its neighbour) peaked in more than 60 % of frames
    p3 = np.maximum.reduce([pers, np.r_[pers[1:], 0], np.r_[0, pers[:-1]]])
    steady = [(round(float(f[k]), 1), round(float(pers[k]), 2)) for k in range(lo, hi) if pers[k] > 0.45 and pers[k] == max(pers[k-2:k+3])]
    # held tones: a peak that stays within +-1 bin for 0.4 s to 6 s, then ends
    notes = []; used = np.zeros_like(peaks)
    minlen = int(0.4 * SR / HOP)
    for t in range(T):
        for k in np.nonzero(peaks[t] & ~used[t])[0]:
            tt, kk, ks = t, k, [k]
            used[tt, kk] = True
            while tt + 1 < T:
                c = [j for j in (kk, kk-1, kk+1) if peaks[tt+1, j] and not used[tt+1, j]]
                if not c: break
                kk = c[0]; tt += 1; used[tt, kk] = True; ks.append(kk)
            if tt - t + 1 >= minlen:
                notes.append((round(t * HOP / SR, 2), round((tt - t + 1) * HOP / SR, 2), float(np.mean(f[ks]))))
    held = [n for n in notes if n[1] < 0.8 * dur]
    cents = [(1200 * math.log2(n[2] / 440.0)) % 100 for n in held]
    # circular spread of the cents offsets: tight (R near 1) means the tones sit on one semitone grid
    if cents:
        ang = np.array(cents) / 100 * 2 * math.pi; R = float(np.hypot(np.cos(ang).mean(), np.sin(ang).mean()))
    else: R = 0.0
    mains = [s for s in steady if min(s[0] % 60, 60 - s[0] % 60) <= 2.5 or min(s[0] % 50, 50 - s[0] % 50) <= 2.5]
    return {"file": p, "seconds": round(dur, 2), "frames": T,
            "steady_lines_hz_share": steady, "steady_lines_on_mains_multiples": len(mains),
            "held_tones": len(held), "held_tones_per_10s": round(len(held) / dur * 10, 1),
            "held_tone_list_start_len_hz": [(n[0], n[1], round(n[2], 1)) for n in held][:60],
            "semitone_grid_R": round(R, 2)}
out = [analyse(p) for p in sys.argv[1:]]
json.dump(out, open("tone/tone_check_beat3_15db.json", "w", encoding="utf-8"), indent=1)
for o in out:
    print(o["file"], o["seconds"], "s | steady lines:", o["steady_lines_hz_share"][:12], "| on mains multiples:", o["steady_lines_on_mains_multiples"],
          "| held tones:", o["held_tones"], "(", o["held_tones_per_10s"], "per 10 s) | grid R:", o["semitone_grid_R"])
