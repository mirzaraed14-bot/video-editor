#!/usr/bin/env python3
"""sheet_ba.py: a 12-frame sheet of an exported review (frame 0, the callouts, the transition, every tag, the end card).
  python presets/youtube-shorts/onyx-samples/kit/before-after/sheet_ba.py projects/<job>/review-ba/ba.json   -> review-ba/frame-sheet.jpg
Decodes single frames only (silent)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ba_path = os.path.abspath(sys.argv[1])
ba = json.load(open(ba_path, encoding="utf-8"))
d = os.path.dirname(ba_path)
tl = json.load(open(os.path.join(d, "ba-report.json"), encoding="utf-8"))["timeline"]
F = os.path.join(d, f"{ba['job']}.review-ba.mp4")
tA0 = tl["ours_play"][0]
ptr = ba["pointers"]
tB0 = tl["their_play"][0]
cells = [(0.0, "FRAME 0: their Short starts instantly")]
cells.append((tB0 + ptr[1]["at"] + 0.9, "BEFORE: header + first callouts"))
cells.append((tB0 + ptr[min(3, len(ptr) - 1)]["at"] + 1.0, "BEFORE: the stack scrolls"))
cells.append((tl["transition"][0] - 0.3, "BEFORE: last callouts read"))
cells.append((tl["transition"][0] + 0.22, "TRANSITION: ours already playing"))
tags = ba["tags"]
for k in sorted({0, len(tags) // 3, 2 * len(tags) // 3, len(tags) - 1}):
    t = tags[k]
    cells.append((tA0 + (t["in"] + t["out"]) / 2, "AFTER: " + t["text"]))
cells.append((tl["total_s"] - 1.2, "END CARD (outro)"))
n = len(cells)
cw, ch = 800, 450
cols = 3
rows = (n + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * (ch + 34)), (24, 24, 24))
dr = ImageDraw.Draw(sheet)
f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
tmp = os.path.join(d, "_sh")
os.makedirs(tmp, exist_ok=True)
for i, (t, label) in enumerate(cells):
    p = os.path.join(tmp, f"c{i}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.3f}", "-i", F, "-frames:v", "1", "-vf", f"scale={cw}:{ch}", p], check=True)
    x, y = (i % cols) * cw, (i // cols) * (ch + 34)
    sheet.paste(Image.open(p), (x, y + 34))
    dr.text((x + 10, y + 5), f"{t:5.1f} s   {label}"[:58], fill=(235, 235, 235), font=f)
out = os.path.join(d, "frame-sheet.jpg")
sheet.save(out, quality=88)
for fn in os.listdir(tmp):
    os.remove(os.path.join(tmp, fn))
os.rmdir(tmp)
print(out, sheet.size)
