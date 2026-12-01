"""denoise_voice.py: ONE fixed-profile spectral denoise of the cut's voice (zero latency, sample-exact length).
   python work/cut/denoise_voice.py <in.mp4|wav> <out.wav> [--db 12]
Why not ffmpeg afftdn/anlmdn: afftdn shifts the audio 1198 samples (25 ms) and its floor pumps with speech; this one is a symmetric-window
STFT (WOLA), so it cannot shift or change the length.
Method: the noise PSD is MEASURED from the quietest ~6 % of STFT frames of THIS clip (the gaps), then a decision-directed Wiener gain
(floored at -DB dB, smoothed over frequency and with a slow release) is applied with ONE shared gain to both channels (the source is joint-stereo
mono, so a shared gain keeps the image). Static in time: the profile never adapts, nothing gates, speech frames keep ~unity gain.
Run it ONCE on the cut's audio; the mix (kit yt_mix.py) then applies the static gain + limiter on top (spec audio.voice points at the output)."""
import subprocess, sys, numpy as np

SR = 48000; NFFT = 2048; HOP = 512

def read(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)

def write(p, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_f32le", p],
                   input=x.astype(np.float32).tobytes(), check=True)

def stft(x, win):
    pad = np.concatenate([np.zeros(NFFT), x, np.zeros(NFFT + HOP)])
    nfr = 1 + (len(pad) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(nfr)[:, None]
    return np.fft.rfft(pad[idx] * win, axis=1), len(pad)

def istft(S, win, n_pad, n_out):
    fr = np.fft.irfft(S, n=NFFT, axis=1) * win
    out = np.zeros(n_pad); wsum = np.zeros(n_pad)
    for i in range(fr.shape[0]):
        out[i * HOP:i * HOP + NFFT] += fr[i]; wsum[i * HOP:i * HOP + NFFT] += win ** 2
    out /= np.maximum(wsum, 1e-9)
    return out[NFFT:NFFT + n_out]

def main():
    src, dst = sys.argv[1], sys.argv[2]
    db = float(sys.argv[sys.argv.index("--db") + 1]) if "--db" in sys.argv else 12.0
    x = read(src); n = len(x)
    win = np.sqrt(np.hanning(NFFT + 1)[:-1])
    mid = x.mean(1)
    M, n_pad = stft(mid, win)
    P = np.abs(M) ** 2
    fe = P.sum(1)
    valid = np.arange(len(fe)); valid = valid[(valid >= NFFT // HOP) & (valid < len(fe) - NFFT // HOP - 1)]
    thr = np.percentile(fe[valid], 6)
    gap = valid[fe[valid] <= thr]
    N = P[gap].mean(0)                                   # the noise PSD, from the gaps of this clip
    k = 5; N = np.convolve(np.pad(N, k // 2, mode="edge"), np.ones(k) / k, mode="valid")
    Gmin = 10 ** (-db / 20); alpha = 0.97; rel = 0.82     # rel: per-frame release factor of the gain (attack is instant)
    G = np.ones_like(P); prev_g = np.ones(P.shape[1]); prev_g2g = np.ones(P.shape[1])
    for t in range(P.shape[0]):
        gam = P[t] / N
        xi = alpha * prev_g2g + (1 - alpha) * np.maximum(gam - 1, 0)
        g = xi / (1 + xi)
        prev_g2g = (g ** 2) * gam
        g = np.maximum(g, Gmin)
        g = np.maximum(g, prev_g * rel)                  # slow release, instant attack: no gating chatter
        gs = np.convolve(np.pad(g, 1, mode="edge"), np.ones(3) / 3, mode="valid")
        g = np.maximum(gs, Gmin); G[t] = g; prev_g = g
    out = np.zeros_like(x)
    for c in range(2):
        S, _ = stft(x[:, c], win)
        out[:, c] = istft(S * G, win, n_pad, n)
    write(dst, out)
    print(f"denoise: {db:.0f} dB max, {len(gap)} gap frames, noise profile {10*np.log10(N.sum()/ (NFFT/2)**2 + 1e-18):.1f} dB(FS-ish); mean gain in gap frames {20*np.log10(G[gap].mean()):.1f} dB; {n} samples out")

main()
