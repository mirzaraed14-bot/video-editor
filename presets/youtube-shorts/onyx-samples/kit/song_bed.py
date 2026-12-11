r"""song_bed.py <plan.json> [job/look ...] [--apply]: Affan's song as a bed under a SHIPPED Onyx sample (2026-12-11; the 12-08 recipe in one script).
plan.json: [{"job","look","song","si","mix","voice","premix"?,"under"?}] (paths relative to projects/<job>/; song relative to the plan's folder).
Per look:
 1. STEM PROOF: the final's decoded audio must null against `mix` (< -50 dBFS), else stop. Premix = `premix` (voice + SFX before the master); without it
    (a custom mix whose limiter was idle) premix = mix / the voice's static gain. SFX stem = premix - a*voice.
 2. BED: the song from `si`, 1-4 kHz carved ~-5 dB, its 3 s loudness `under` LU (13) below the VOICE's own 3 s loudness, 2 s smoothing, never > 2 LU over its own median (12-11: a laugh pulled
    the bed up 10 LU on 100q), no ducking, no fade-in, 2 s tail fade. Floor: no speech window closer than 12.05 LU, measured on the MASTERED file (voice = the same-gain no-bed master).
 3. SFX LIFT (his standing rule): every cue's loudest 50 ms >= bed + 6.2 dB, never closer than 8 dB to the voice's local 50 ms peak. Same takes, same places.
 4. ONE master: static gain to -12 LUFS into the oversampled limiter (-1.8 dB ceiling). Video stream-copied, AAC 384k, no -shortest.
Writes outputs/<job>.sample-<look>.music.mp4, the Exports copy <job>.<look>.music.mp4, work/music/<look>/table.json. The no-music final is never touched. Nothing is played."""
import hashlib, json, os, shutil, subprocess, sys
import numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "presets", "youtube-shorts", "onyx-samples-youtube", "kit"))
import yt_mix as K
SR = 48000; EXP = r"X:\Claude Projects\Exports"; FLOOR = 12.05; TI, TTP, TAIL = -12.0, -1.5, 2.0; OVER, CAP = 6.2, 8.0
CARVE = "equalizer=f=1100:t=o:w=0.7:g=-4.8,equalizer=f=1700:t=o:w=0.7:g=-3,equalizer=f=2600:t=o:w=0.7:g=-3,equalizer=f=3700:t=o:w=0.7:g=-4.8"
run = lambda c: subprocess.run(c, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
rd = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", p, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12) if len(x) else -200.0
vmd5 = lambda p: run(["ffmpeg", "-v", "error", "-nostdin", "-i", p, "-map", "0:v:0", "-c", "copy", "-f", "md5", "-"]).stdout.strip()
frames = lambda p: run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p]).stdout.strip().strip(",")


def env50(x, hop=240):
    m = x.mean(1); k = 10; n = len(m) // hop; e = (m[:n * hop].reshape(n, hop) ** 2).mean(1)
    return 10 * np.log10(np.convolve(e, np.ones(k) / k, "same") + 1e-12)          # 50 ms RMS every 5 ms


def find_cues(s, thr=-58.0):
    e = env50(s); on = e > thr; segs = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + 16].any(): j += 1                          # gaps under 80 ms belong to the cue
            if j - i >= 8: segs.append([i, j])
            i = j
        else: i += 1
    out = []
    for a, b in segs:                                                                 # two crests > 0.4 s apart with a 6 dB dip between = two cues
        while True:
            c = a + int(np.argmax(e[a:b])); cut = None
            for lo, hi in ((a, c - 80), (c + 80, b)):
                if hi - lo < 8: continue
                c2 = lo + int(np.argmax(e[lo:hi])); x0, x1 = sorted((c, c2)); d = x0 + int(np.argmin(e[x0:x1]))
                if e[d] < e[c2] - 6 and e[c2] > thr + 6 and (cut is None or d < cut): cut = d
            if cut is None or cut <= a: out.append((a, b)); break
            out.append((a, cut)); a = cut
    return [(a * 240, b * 240, (a + int(np.argmax(e[a:b]))) * 240) for a, b in out]


def master(src, dst, gain, dur):
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
         f"volume={gain:.4f}dB,aresample=192000,alimiter=limit={10 ** ((TTP - 0.3) / 20):.4f}:attack=5:release=50:level=0:latency=1,"
         f"aresample=48000,afade=t=in:d=0.005,afade=t=out:st={dur - 0.010:.4f}:d=0.010", "-ar", "48000", "-c:a", "pcm_f32le", dst])


def one(p, root, go):
    job, look = p["job"], p["look"]; J = os.path.join(REPO, "projects", job); W = os.path.join(J, "work", "music", look); os.makedirs(W, exist_ok=True)
    f_ = lambda n: os.path.join(W, n)
    final = os.path.join(J, "outputs", f"{job}.sample-{look}.final.mp4"); song = os.path.join(root, p["song"]); under = p.get("under", 13.0)
    F, M, V = rd(final), rd(os.path.join(J, p["mix"])), rd(os.path.join(J, p["voice"])); N = len(M); dur = N / SR
    L = min(len(F), N); nul = rms(F[:L] - M[:L] * ((F[:L] * M[:L]).sum() / (M[:L] ** 2).sum()))
    print(f"== {job} {look}: {dur:.3f} s; the shipped final vs {p['mix']}: residual {nul:.1f} dBFS")
    if nul > -50: return print("   STOP: the final's audio is not that mix")
    V = np.vstack([V, np.zeros((max(0, N - len(V)), 2))])[:N]
    if p.get("premix"):
        P = rd(os.path.join(J, p["premix"])); P = np.vstack([P, np.zeros((max(0, N - len(P)), 2))])[:N]
    else:
        P = M / ((M * V).sum() / (V ** 2).sum())
    a = (P * V).sum() / (V ** 2).sum(); e = env50(P - a * V); q = np.repeat(e < -60, 240)[:N]; q = np.pad(q, (0, N - len(q)))
    if q.sum() > SR: a = (P[q] * V[q]).sum() / (V[q] ** 2).sum()                     # the voice's static gain, refined where no cue sounds
    V = V * a; S0 = P - V; cues = find_cues(S0)
    K.write_wav(f_("premix0.wav"), P); g0 = TI - K.lufs(f_("premix0.wav"))[0]; tgt = K.lufs(os.path.join(J, p["mix"]))[0]
    for _ in range(6):                                                                # the kit trims its gain until the limited file reads the target: do the same
        master(f_("premix0.wav"), f_("remaster0.wav"), g0, dur); r_ = K.lufs(f_("remaster0.wav"))[0]
        if abs(r_ - tgt) < 0.05: break
        g0 += tgt - r_
    R = rd(f_("remaster0.wav"))[:N]; print(f"   voice gain {20*np.log10(a):+.2f} dB; re-master of the premix vs the shipped mix: residual {rms(R - M[:len(R)]):.1f} dBFS; {len(cues)} cues at " + " ".join(f"{c[2]/SR:.1f}" for c in cues))
    run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{p['si']:.3f}", "-t", f"{dur:.4f}", "-i", song, "-map", "0:a:0", "-af", CARVE, "-ar", "48000", "-ac", "2", "-c:a", "pcm_f32le", f_("bed-raw.wav")])
    B0 = rd(f_("bed-raw.wav")); B0 = np.vstack([B0, np.zeros((max(0, N - len(B0)), 2))])[:N]
    K.write_wav(f_("voice.wav"), V); grid = np.arange(0, dur + 0.05, 0.1); ts = np.arange(N) / SR
    st = lambda path: np.interp(grid, *K.short_term(path))
    vst, bst = st(f_("voice.wav")), st(f_("bed-raw.wav"))
    tx = json.load(open(os.path.join(J, "outputs", f"{job}.transcript.json"), encoding="utf-8")); ws = tx.get("words") or tx["clips"][0]["words"]
    cov = np.array([sum(max(0, min(w["end"], t + 1.5) - max(w["start"], t - 1.5)) for w in ws) / 3 for t in grid])
    sp = (cov >= 0.5) & (grid >= 1.5) & (grid <= dur - 1.5)
    need = np.where(sp, vst - under - bst, np.nan); need = np.where(np.isnan(need), np.nanmedian(need), need)
    g = np.convolve(np.pad(need, 10, mode="edge"), np.ones(21) / 21, "valid")[:len(grid)]
    bl = bst + g; g = np.minimum(bl, np.median(bl[sp]) + 2.0) - bst                  # a steady bed: it never rises more than 2 LU over its own median under a loud line
    fade = np.clip((dur - ts) / TAIL, 0, 1); d = np.zeros(len(cues))
    def sfx():
        c = np.zeros(N)
        for (x, y, _), v in zip(cues, d): c[x:y] = v
        k = 240; return S0 * 10 ** (np.convolve(np.pad(c, k // 2, mode="edge"), np.ones(k) / k, "valid")[:N] / 20)[:, None]
    for it in range(14):
        bed = B0 * (10 ** (np.interp(ts, grid, g) / 20) * fade)[:, None]; S = sfx()
        K.write_wav(f_("nobed.wav"), V + S); K.write_wav(f_("premix.wav"), V + S + bed); gain = TI - K.lufs(f_("premix.wav"))[0]
        for _ in range(5):
            master(f_("premix.wav"), f_("mix.wav"), gain, dur); li, tp = K.lufs(f_("mix.wav"))
            if abs(li - TI) <= 0.08 and tp <= TTP + 0.05: break
            gain += TI - li - (0.1 if tp > TTP + 0.05 else 0)
        master(f_("nobed.wav"), f_("nobed.m.wav"), gain, dur)
        X, Y = rd(f_("mix.wav"))[:N], rd(f_("nobed.m.wav"))[:N]; K.write_wav(f_("bed.m.wav"), X - Y)
        gap = st(f_("nobed.m.wav")) - st(f_("bed.m.wav")); gs = gap[sp]
        G = 10 ** (gain / 20); eb, es, ev = env50(bed * G), env50(S * G), env50(V * G); rows = []; move = False
        for i, (x, y, c) in enumerate(cues):
            h = c // 240; cue = es[max(0, h - 4):h + 5].max(); lo, hi = max(0, h - 40), h + 41
            ref = max(eb[max(0, h - 4):h + 5].max(), 10 * np.log10((10 ** (eb[lo:hi] / 10)).mean())); vp = ev[max(0, h - 200):h + 201].max()
            want, room = OVER - (cue - ref), (vp - CAP) - cue; step = min(want, room)
            if want > 0.1 and step > 0.1: d[i] += step; move = True
            rows.append(dict(t=round(c / SR, 2), over_bed=round(cue - ref, 1), under_voice=round(vp - cue, 1), lift=round(d[i], 1), cap=bool(want > room + 0.1)))
        low = gs.min() < FLOOR
        if low:
            dz = np.where(sp, np.clip(FLOOR + 0.05 - gap, 0, None), 0.0); g = g - np.array([dz[max(0, i - 15):i + 16].max() for i in range(len(dz))])
        if not low and not move: break
    gsp = st(f_("bed.m.wav"))[sp]
    s = dict(song=p["song"], si=p["si"], under=under, passes=it + 1, worst=round(float(gs.min()), 2), median=round(float(np.median(gs)), 2), best=round(float(gs.max()), 2), windows=int(sp.sum()),
             lufs=li, tp=tp, bed_loudness_swing_lu=round(float(gsp.max() - gsp.min()), 1), cues=len(cues), lifted=int((d > 0.1).sum()), cap_hits=[r["t"] for r in rows if r["cap"]],
             over_bed_min=min([r["over_bed"] for r in rows], default=None), over_bed_median=float(np.median([r["over_bed"] for r in rows])) if rows else None)
    json.dump(dict(summary=s, cues=rows, gap=[[round(float(t), 1), round(float(x), 2)] for t, x, z in zip(grid, gap, sp) if z]), open(f_("table.json"), "w"), indent=1)
    print("   ", json.dumps(s))
    if gs.min() < 12.0: return print("   STOP: a speech window is under 12 LU, nothing muxed")
    if not go: return
    out = os.path.join(J, "outputs", f"{job}.sample-{look}.music.mp4")
    run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", final, "-i", f_("mix.wav"), "-map", "0:v:0", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-movflags", "+faststart", out])
    Z = rd(out); n = min(len(Z), len(F)); x, y = F[:n].mean(1), Z[:n].mean(1); NN = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.fft.irfft(np.fft.rfft(y, NN) * np.conj(np.fft.rfft(x, NN)), NN); k = int(np.argmax(c)); lag = k if k < NN // 2 else k - NN
    chk = dict(frames=(frames(final), frames(out)), video_same=vmd5(final) == vmd5(out), lag_samples=lag, file_lufs=K.lufs(out))
    exp = os.path.join(EXP, f"{job}.{look}.music.mp4"); shutil.copy2(out, exp); h = hashlib.md5(open(exp, "rb").read()).hexdigest()
    print(f"   -> {exp}  {os.path.getsize(exp)/1048576:.1f} MiB  md5 {h}  {chk}")
    json.dump(dict(summary=s, check=chk, md5=h, cues=rows), open(f_("result.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    A = [x for x in sys.argv[1:] if not x.startswith("--")]; plan = json.load(open(A[0], encoding="utf-8")); root = os.path.dirname(os.path.abspath(A[0]))
    for p in plan:
        if len(A) == 1 or f"{p['job']}/{p['look']}" in A[1:]: one(p, root, "--apply" in sys.argv)
