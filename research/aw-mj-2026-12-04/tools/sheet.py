"""Silent labelled frame sheet. Usage: python sheet.py out.jpg SRC START END STEP [COLS] [W]
Extracts one frame every STEP s (ffmpeg, -an), scales to width W (default 240), labels each tile with its source time, tiles COLS per row."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
out, src, a, b, step = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 8
W = int(sys.argv[7]) if len(sys.argv) > 7 else 240
tiles = []
t = a
with tempfile.TemporaryDirectory() as td:
    i = 0
    while t <= b + 1e-6:
        f = os.path.join(td, f"{i:04d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-an", "-frames:v", "1", "-vf", f"scale={W}:-2", "-y", f], check=True)
        im = Image.open(f).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 70, 16], fill=(0, 0, 0))
        d.text((3, 2), f"{t:.2f}", fill=(255, 255, 0))
        tiles.append(im)
        t += step; i += 1
w, h = tiles[0].size
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows))
for k, im in enumerate(tiles):
    sheet.paste(im, ((k % cols) * w, (k // cols) * h))
sheet.save(out, quality=88)
print(out, len(tiles), "tiles", sheet.size)
