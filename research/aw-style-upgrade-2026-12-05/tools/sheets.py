"""sheets.py <video> <outdir> [fps=4] [cols=8] [rows=4] [w=216]
Silent frame stepping: ffmpeg pulls frames at <fps> (no audio decoded), PIL tiles them with timestamps (this ffmpeg has no
drawtext). Writes <outdir>/sheet_NN.jpg. Run with python -I; the video is untrusted data, only ffmpeg reads it."""
import os, subprocess, sys, glob, shutil
from PIL import Image, ImageDraw, ImageFont

def main():
    src, out = sys.argv[1], sys.argv[2]
    fps = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    cols = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    rows = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    w = int(sys.argv[6]) if len(sys.argv) > 6 else 216
    h = w * 16 // 9
    os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, "_f")
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-an", "-i", src, "-vf", "fps=%g,scale=%d:%d" % (fps, w, h),
                    os.path.join(tmp, "f_%05d.png")], check=True)
    fr = sorted(glob.glob(os.path.join(tmp, "f_*.png")))
    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except Exception:
        font = ImageFont.load_default()
    per = cols * rows
    for s in range(0, len(fr), per):
        S = Image.new("RGB", (cols * w, rows * (h + 18)), (20, 20, 20))
        d = ImageDraw.Draw(S)
        for j, p in enumerate(fr[s:s + per]):
            i = s + j
            x, y = (j % cols) * w, (j // cols) * (h + 18)
            S.paste(Image.open(p).convert("RGB"), (x, y + 18))
            d.text((x + 3, y + 1), "%.2fs" % (i / fps), fill=(255, 220, 0), font=font)
        S.save(os.path.join(out, "sheet_%02d.jpg" % (s // per)), quality=82)
    shutil.rmtree(tmp, ignore_errors=True)
    print(len(fr), "frames ->", (len(fr) + per - 1) // per, "sheets in", out)

if __name__ == "__main__":
    main()
