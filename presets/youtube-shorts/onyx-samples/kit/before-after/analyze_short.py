#!/usr/bin/env python3
"""analyze_short.py: the MEASURED half of a breakdown of their Short (the other half is reading the first-5-s strip and the title).

  python presets/youtube-shorts/onyx-samples/kit/before-after/analyze_short.py <their.mp4> <out_dir> [--views N --median N --title "..."]

Writes <out_dir>/analysis-facts.json and <out_dir>/first5s.png (11 frames, 0-5 s, to read for a name / setup / title on screen).
Facts: duration, fps, size, cut times (whole frame; and the top / bottom half separately when it is a split), average shot length,
loudness, and whether SPEECH RUNS TO THE LAST FRAME (the tail's level against the speech level) = "cuts off mid-sentence".
Silent: ffmpeg decodes to -f null / raw pipes only. Low memory on purpose (the box runs near its commit limit).
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw


def run(cmd):
    return subprocess.run(cmd, capture_output=True)


def probe(p):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", p])
    j = json.loads(r.stdout)
    s = j["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return dict(width=s["width"], height=s["height"], fps=round(int(n) / int(d), 3), duration=round(float(j["format"]["duration"]), 3))


def cuts(p, crop=None, thr=0.22):
    vf = (f"crop={crop}," if crop else "") + f"select='gt(scene,{thr})',showinfo"
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-vf", vf, "-an", "-f", "null", "-"])
    return [round(float(x), 2) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr.decode(errors="replace"))]


def loudness(p):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.decode(errors="replace")
    t = r[r.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", t).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", t).group(1))


def pcm(p):
    r = run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
    return np.frombuffer(r.stdout, np.float32)


def rms_db(x):
    return 20 * np.log10(max(float(np.sqrt(np.mean(x ** 2))), 1e-7)) if len(x) else -99.0


def main():
    a = sys.argv[1:]
    src, out = a[0], a[1]
    opt = {a[i]: a[i + 1] for i in range(2, len(a) - 1, 2) if a[i].startswith("--")}
    os.makedirs(out, exist_ok=True)
    f = probe(src)
    f["source"] = src
    w, h, dur = f["width"], f["height"], f["duration"]
    f["cuts_whole"] = cuts(src)
    if h > w:
        f["cuts_top_half"] = cuts(src, f"{w}:{h // 2}:0:0")
        f["cuts_bottom_half"] = cuts(src, f"{w}:{h // 2}:0:{h // 2}")
    edges = [0.0] + f["cuts_whole"] + [dur]
    f["avg_shot_s"] = round(dur / max(len(f["cuts_whole"]) + 1, 1), 2)
    f["lufs"], f["true_peak"] = loudness(src)
    x = pcm(src)
    win = 800
    env = np.array([rms_db(x[i:i + win]) for i in range(0, len(x) - win, win)])
    speech = float(np.median(env[env > -45])) if (env > -45).any() else -99.0
    tail = rms_db(x[-int(0.15 * 16000):])
    f["speech_level_db"] = round(speech, 1)
    f["tail_150ms_db"] = round(tail, 1)
    f["speech_runs_to_last_frame"] = bool(tail > speech - 12)
    f["facts_note"] = "speech_runs_to_last_frame true = the clip ends while he is still talking (cut off); confirm by reading the last words of the transcript"
    # first 5 s strip
    tiles = []
    for i in range(11):
        r = run(["ffmpeg", "-v", "error", "-ss", f"{i * 0.5:.2f}", "-i", src, "-frames:v", "1", "-vf", "scale=216:-2", "-f", "image2pipe", "-vcodec", "png", "-"])
        import io
        tiles.append(Image.open(io.BytesIO(r.stdout)).convert("RGB"))
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (tw * 6, (th + 18) * 2), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % 6) * tw, (i // 6) * (th + 18) + 18))
        d.text(((i % 6) * tw + 4, (i // 6) * (th + 18) + 2), f"{i * 0.5:.1f} s", fill=(255, 255, 255))
    sheet.save(os.path.join(out, "first5s.png"))
    for k in ("views", "median", "title"):
        if f"--{k}" in opt:
            f[k] = opt[f"--{k}"]
    json.dump(f, open(os.path.join(out, "analysis-facts.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps(f, indent=1))


if __name__ == "__main__":
    main()
