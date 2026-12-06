"""Silent labelled sheet at a real crop. Usage: python cropsheet.py out.jpg SRC "crop=w:h:x:y" t1,t2,... [COLS] [W]
Extracts one frame per listed time (ffmpeg -an), applies the crop, scales to width W, labels with time + crop, tiles COLS per row."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
out, src, crop, ts = sys.argv[1], sys.argv[2], sys.argv[3], [float(t) for t in sys.argv[4].split(',')]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 8
W = int(sys.argv[6]) if len(sys.argv) > 6 else 160
tiles = []
with tempfile.TemporaryDirectory() as d:
    for i, t in enumerate(ts):
        f = os.path.join(d, f"{i}.png")
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-an",
                        "-frames:v", "1", "-vf", f"{crop},scale={W}:-2", f], check=True)
        im = Image.open(f).convert("RGB"); dr = ImageDraw.Draw(im)
        lab = f"{t:.2f}"; dr.rectangle([0, 0, 8 * len(lab) + 6, 14], fill=(0, 0, 0)); dr.text((3, 1), lab, fill=(255, 255, 0))
        tiles.append(im)
w, h = tiles[0].size; rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows + 16), (0, 0, 0))
ImageDraw.Draw(sheet).text((4, h * rows + 2), f"{os.path.basename(src)[:60]}  {crop}", fill=(255, 255, 255))
for i, im in enumerate(tiles): sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=88)
