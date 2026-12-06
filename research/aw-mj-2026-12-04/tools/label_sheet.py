"""Silent labelled crop sheet: every 0.25 s across each span at its exact 608x1080 crop. Usage: python label_sheet.py out.jpg"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
PHM = r"E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4"
SPANS = [  # (start, end, X) as used in SEQ v2 section 5; stills as (t, t, X)
 (3166.0, 3167.9, 620), (3166.0, 3167.9, 700), (3190.0, 3190.9, 800), (3147.0, 3147.9, 416),
 (3195.0, 3199.9, 416), (3229.0, 3229.9, 540), (3197.0, 3197.0, 700), (3164.5, 3164.5, 416), (3167.5, 3167.5, 700)]
tw, th = 152, 270
tiles = []
tmp = tempfile.mkdtemp()
for a, b, x in SPANS:
    t = a
    while t <= b + 1e-6:
        f = os.path.join(tmp, f"{t:.2f}_{x}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", PHM, "-an", "-frames:v", "1", "-vf", f"crop=608:1080:{x}:0,scale={tw}:{th}", f], check=True)
        im = Image.open(f).convert("RGB"); d = ImageDraw.Draw(im)
        d.rectangle([0, th - 16, tw, th], fill=(0, 0, 0)); d.text((3, th - 14), f"{t:.2f} X{x}", fill=(255, 255, 0))
        tiles.append(im); t += 0.25
cols = 12; rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th))
for i, im in enumerate(tiles): sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(sys.argv[1], quality=88); print(len(tiles), "tiles")
