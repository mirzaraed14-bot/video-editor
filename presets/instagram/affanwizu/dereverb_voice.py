"""Remove the room echo from his voice, offline (first used ABW11 Seq 31, 2026-12-01: "remove the echo from my mic"). The in-Premiere
route (DeReverb ~40 % on every A1 clip, as on the GTA 41 job) needs QE, i.e. the sequence ACTIVE; when it isn't, use this.
Input: the sequence's lossless A1 rebuild (sequence_reference.py leaves it in %TMP%/seqref_<job>/audio.wav). Run with the
whisperx venv python (scipy). Seq 31 shipped: taps 30, delay 2, SUP=1 GMIN=-9 (room floor -6 dB, decays ~40 % faster, no warble),
then level-matched to the original (speech p95) so his mix does not change.
Multichannel WPE (weighted prediction error, Nakatani/Yoshioka; the nara_wpe algorithm) in the STFT domain: it predicts the
late reverb from the delayed past of the signal and subtracts it, so the direct voice is untouched (no gating, no musical noise).
usage: SUP=1 GMIN=-9 python dereverb_voice.py <in.wav> <out.wav> [taps] [delay] [iters]
Also prints a blind echo metric before/after: the median free-decay slope (dB per 100 ms) right after speech stops."""
import os, sys, wave, numpy as np
from scipy.signal import stft, istft
src, dst = sys.argv[1:3]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 10
DELAY = int(sys.argv[4]) if len(sys.argv) > 4 else 3
IT = int(sys.argv[5]) if len(sys.argv) > 5 else 3
w = wave.open(src); SR, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
x = np.frombuffer(w.readframes(n), np.int16).reshape(-1, ch).T.astype(np.float64) / 32768
NF, HOP = 1536, 384                                  # 32 ms / 8 ms at 48 kHz (= nara's 512/128 at 16 kHz)
_, _, Y = stft(x, SR, 'hann', NF, NF - HOP, boundary='zeros')   # (D, F, T)
D, F, T = Y.shape
def wpe(Y):
    X = Y.copy()
    for it in range(IT):
        pw = np.maximum(np.mean(np.abs(X) ** 2, axis=0), 1e-10)     # (F, T)
        for f in range(F):
            y = Y[:, f, :]                                        # (D, T)
            Yt = np.zeros((D * K, T), complex)                    # stacked delayed past
            for k in range(K):
                s = DELAY + k
                Yt[k * D:(k + 1) * D, s:] = y[:, :T - s]
            iw = 1 / pw[f]
            R = (Yt * iw) @ Yt.conj().T
            P = (Yt * iw) @ y.conj().T
            R += np.eye(D * K) * (1e-6 * np.trace(R).real / (D * K) + 1e-12)
            G = np.linalg.solve(R, P)                              # (DK, D)
            X[:, f, :] = y - G.conj().T @ Yt
    return X
X = wpe(Y)
import os
if os.environ.get('SUP'):                              # stage 2: late-reverb spectral suppression (Lebart/Habets), gentle
    T60 = float(os.environ.get('T60', '0.35')); NL = 6; GMIN = 10 ** (float(os.environ.get('GMIN', '-9')) / 20)
    dl = 3 * np.log(10) / T60
    P = np.mean(np.abs(X) ** 2, axis=0)                                # (F, T)
    lam = np.zeros_like(P); lam[:, NL:] = np.exp(-2 * dl * NL * HOP / SR) * P[:, :-NL]
    G = np.maximum(1 - lam / np.maximum(P, 1e-12), GMIN)
    from scipy.ndimage import uniform_filter1d
    G = uniform_filter1d(G, 3, axis=0)                                  # 3 bins: no musical noise
    for t in range(1, G.shape[1]): G[:, t] = np.maximum(G[:, t], 0.5 * G[:, t - 1] + 0.5 * G[:, t]) if False else 0.4 * G[:, t - 1] + 0.6 * G[:, t]
    X = X * G[None]
    print(f'suppression: T60 {T60} gain floor {20*np.log10(GMIN):.0f} dB, median gain {20*np.log10(np.median(G)):.1f} dB')
_, out = istft(X, SR, 'hann', NF, NF - HOP, boundary=True)
out = out[:, :n]
def echo_metric(sig):
    m = sig.mean(0); hop = SR // 100
    e = np.array([np.mean(m[i:i + hop] ** 2) for i in range(0, len(m) - hop, hop)]); db = 10 * np.log10(e + 1e-12)
    top = np.percentile(db, 95); slopes, tails = [], []
    i = 0
    while i < len(db) - 30:
        if db[i] > top - 12 and db[i + 1] < db[i] - 1:            # loud frame, starting to fall
            j = i
            while j + 1 < len(db) and db[j + 1] <= db[j] + 0.3 and j - i < 40: j += 1
            if j - i >= 10 and db[i] - db[j] >= 15:
                slopes.append((db[i] - db[min(i + 10, j)]) / 1.0)     # dB in the first 100 ms
                tails.append(db[min(i + 15, j)] - db[i])              # level 150 ms after the stop
            i = j
        i += 1
    return np.median(slopes) if slopes else float('nan'), np.median(tails) if tails else float('nan'), len(slopes), top
b = echo_metric(x); a = echo_metric(out)
print(f'free decays: {b[2]} before / {a[2]} after | first-100ms drop {b[0]:.1f} -> {a[0]:.1f} dB | level 150 ms after a stop {b[1]:.1f} -> {a[1]:.1f} dB | speech p95 {b[3]:.1f} -> {a[3]:.1f} dBFS')
def p95(sig):
    m = sig.mean(0); h = SR // 100; e = np.array([np.mean(m[i:i + h] ** 2) for i in range(0, len(m) - h, h)]); return np.percentile(10 * np.log10(e + 1e-12), 95)
if os.environ.get('MATCH', '1') == '1':                   # level-match the speech to the original, so his mix does not move
    g = p95(x) - p95(out); out = out * 10 ** (g / 20); print(f'level match {g:+.2f} dB')
pk = np.max(np.abs(out)); print(f'peak {20*np.log10(pk):.2f} dBFS (in {20*np.log10(np.max(np.abs(x))):.2f})')
if pk > 0.999: out *= 0.999 / pk
o = wave.open(dst, 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((np.clip(out.T, -1, 1) * 32767).round().astype(np.int16).tobytes()); o.close()
print('->', dst, f'{n / SR:.3f} s')
