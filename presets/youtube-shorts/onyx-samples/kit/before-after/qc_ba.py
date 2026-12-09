#!/usr/bin/env python3
"""qc_ba.py: the objective checks on an EXPORTED before/after review (decode only, silent).

  python presets/youtube-shorts/onyx-samples/kit/before-after/qc_ba.py projects/<job>/review-ba/ba.json

Prints PASS/FAIL per check: gap between their end and our start, loudness of the two sections (must match within 0.5 LU),
audio offset of each section against its source (xcorr, must be within 5 ms), picture frame match at checkpoints (best frame
offset must be 0), SFX cues 11-18 dB under the voice peak, no two neighbouring cues the same sound, text inside the frame.
"""
import json, os, re, subprocess, sys
import numpy as np
from numpy.fft import rfft, irfft

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
PH_LX, PH_RX, PH_Y, BEZEL, SCR_W, SCR_H = 236, 560, 172, 12, 468, 832     # keep equal to build_ba.py


def run(c):
    return subprocess.run(c, capture_output=True)


def lufs(f, ss, t):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(ss), "-t", str(t), "-i", f, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.decode(errors="replace")
    tail = r[r.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail).group(1))


def pcm(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss), "-t", str(t)] if ss is not None else []) + ["-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(run(cmd).stdout, np.float32)


def frame(path, n, vf, pre=""):
    r = run(["ffmpeg", "-v", "error", "-i", path, "-vf", pre + "select=eq(n\," + str(n) + ")," + vf, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]).stdout
    return np.frombuffer(r, np.uint8).astype(np.float32)


def main():
    ba_path = os.path.abspath(sys.argv[1])
    ba = json.load(open(ba_path, encoding="utf-8"))
    d = os.path.dirname(ba_path)
    rep = json.load(open(os.path.join(d, "ba-report.json"), encoding="utf-8"))
    F = os.path.join(d, f"{ba['job']}.review-ba.mp4")
    fn, fd = ba.get("fps", [30000, 1001])
    DT = fd / fn
    tl = rep["timeline"]
    their = os.path.join(REPO, ba["their"]["video"])
    ours = os.path.join(REPO, ba["ours"]["video"])
    res = []

    def chk(name, ok, detail):
        res.append(ok)
        print(("PASS " if ok else "FAIL ") + name + ": " + detail)

    gap = tl["ours_play"][0] - tl["their_play"][1]
    chk("gap between their end and our start", 0 <= gap <= 0.30, f"{gap:.2f} s")
    a, b = tl["their_play"]; c, e = tl["ours_play"]
    l1, p1 = lufs(F, a + 0.05, b - a - 0.1)
    l2, p2 = lufs(F, c + 0.05, e - c - 0.1)
    chk("loudness of the two sections matches (<= 0.5 LU)", abs(l1 - l2) <= 0.5, f"theirs {l1} LUFS / {p1} dBTP, ours {l2} LUFS / {p2} dBTP")
    chk("true peaks under -1 dBFS", max(p1, p2) <= -1.0, f"{max(p1, p2)}")
    segs = ba["their"]["segments"]
    for name, src, (s0, s1), ss, tt in (("their", their, tl["their_play"], segs[0][0], min(segs[0][1] - segs[0][0], tl["their_play"][1] - tl["their_play"][0]) - 0.4),
                                         ("ours", ours, tl["ours_play"], 0.0, tl["ours_play"][1] - tl["ours_play"][0] - 0.4)):
        pre_s = min(0.3, s0)
        x = np.abs(pcm(src, ss, tt)); y = np.abs(pcm(F, s0 - pre_s, tt + pre_s + 0.3))
        L = 1 << int(np.ceil(np.log2(len(x) + len(y))))
        xc = irfft(rfft(y - y.mean(), L) * np.conj(rfft(x - x.mean(), L)), L)
        lag = int(np.argmax(xc[:len(y)]))
        off = (lag / 16000 - pre_s) * 1000
        chk(f"audio offset, {name} section", abs(off) <= 5.0, f"{off:+.1f} ms")
    nb0 = round(tl["their_play"][0] / DT); na0 = round(tl["ours_play"][0] / DT)
    seg0_frames = int((segs[0][1] - segs[0][0]) * fn / fd) - 2
    their_ks = [k for k in (0, 40, 150, 300, 450) if k < seg0_frames]
    ours_ks = [40, 200, 500, 900]
    ours_n = int((tl["ours_play"][1] - tl["ours_play"][0]) / DT) - 5
    for name, src, n0, x0, ks in (("their", their, nb0, PH_LX + BEZEL, their_ks), ("ours", ours, na0, PH_RX + BEZEL, [k for k in ours_ks if k < ours_n])):
        bad = []
        for k in ks:
            fin = frame(F, n0 + k, f"crop={SCR_W}:{SCR_H}:{x0}:{PH_Y + BEZEL}")
            errs = {dd: float(np.mean((fin - frame(src, k + dd, f"scale={SCR_W}:{SCR_H}:flags=lanczos", pre=f"fps={fn}/{fd},")) ** 2)) for dd in (-1, 0, 1) if k + dd >= 0}
            if errs.get(0, 1e9) > min(errs.values()) * 1.01 + 0.05:      # a tie with a neighbouring frame (static footage, 24 -> 29.97 near-duplicates) is not an offset
                bad.append((k, {dd: round(v) for dd, v in errs.items()}))
        chk(f"picture frame match, {name} ({len(ks)} checkpoints)", not bad, "all best offset 0" if not bad else str(bad))
    cues = rep["cues"]
    und = [c["under_voice_peak_db"] for c in cues]
    chk("SFX cues 11-18 dB under the voice peak", min(und) >= 11 and max(und) <= 18, f"{min(und)}..{max(und)} dB, {len(cues)} cues, {len(set(c['sound'] for c in cues))} distinct sounds")
    seq = [c["sound"] for c in sorted(cues, key=lambda c: c["t_event"])]
    rpt = [(x, y) for x, y in zip(seq, seq[1:]) if x == y]
    chk("no two neighbouring cues the same sound", not rpt, str(rpt) if rpt else "ok")
    ts = sorted(c["t_event"] for c in cues)
    close = [(round(x, 2), round(y, 2)) for x, y in zip(ts, ts[1:]) if y - x < 0.25]
    chk("no two SFX cues closer than 0.25 s (they would sum)", not close, str(close) if close else "ok")
    chk("text inside the frame (60 px side margins)", not rep["text_outside_frame"], str(rep["text_outside_frame"]) if rep["text_outside_frame"] else "ok")
    chk("mix peak under -1 dBFS", rep["mix_peak_dbfs"] <= -1.0, f"{rep['mix_peak_dbfs']} dBFS")
    tot = tl["total_s"]
    chk("length 55-120 s (hard max 2:00)", 55 <= tot <= 120, f"{tot:.1f} s")
    print("RESULT:", "ALL PASS" if all(res) else f"{res.count(False)} FAIL")


if __name__ == "__main__":
    main()
