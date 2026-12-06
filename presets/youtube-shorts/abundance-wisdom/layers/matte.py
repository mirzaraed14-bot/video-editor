# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["opencv-python-headless", "numpy", "mediapipe"]
# ///
"""matte.py: a live PERSON MATTE for the AW style-upgrade layers that sit BEHIND or AROUND the subject
(depth-sandwich type, colour isolate). MediaPipe selfie_multiclass_256x256 (assets/models, the repo's existing model,
pattern: projects/jealous-uncle-fire-head/work/v2/fire2.py), VIDEO mode, person = 1 - P(background).
Edge refinement: a guided filter on the frame's luma (r 8, eps 1e-3) so hair edges follow the picture, then a
light temporal EMA (0.35) that never lags more than a frame on fast motion (|delta| > 0.25 passes straight through).

  uv run presets/youtube-shorts/abundance-wisdom/layers/matte.py <clean.mp4> <out_matte.mkv> [t0 t1]     (gray8 FFV1, same fps/size, span t0..t1 s)
"""
import os, subprocess, sys
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
MODEL = os.path.join(ROOT, "assets", "models", "selfie_multiclass_256x256.tflite")
W, H, FPS = 1080, 1920, 60


def guided(I, p, r=8, eps=1e-3):
    box = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mI, mp_ = box(I), box(p)
    cov = box(I * p) - mI * mp_
    var = box(I * I) - mI * mI
    a = cov / (var + eps)
    b = mp_ - a * mI
    return box(a) * I + box(b)


def main():
    src, out = sys.argv[1], sys.argv[2]
    t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    t1 = float(sys.argv[4]) if len(sys.argv) > 4 else None
    args = ["ffmpeg", "-v", "error", "-ss", "%.4f" % t0, "-i", src]
    if t1 is not None:
        args += ["-t", "%.4f" % (t1 - t0)]
    rd = subprocess.Popen(args + ["-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "%dx%d" % (W, H),
                           "-r", str(FPS), "-i", "-", "-c:v", "ffv1", out], stdin=subprocess.PIPE)
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=mpt.BaseOptions(model_asset_path=MODEL), running_mode=vision.RunningMode.VIDEO,
        output_confidence_masks=True, output_category_mask=False))
    prev, n = None, 0
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        r = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)), int(n * 1000 / FPS))
        bg = cv2.resize(r.confidence_masks[0].numpy_view(), (W, H), interpolation=cv2.INTER_LINEAR)
        m = np.clip(1.0 - bg, 0, 1).astype(np.float32)
        I = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255.0
        small = lambda x: cv2.resize(x, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
        g = guided(small(I), small(m), r=6, eps=2e-3)
        m = np.clip(cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR), 0, 1)
        if prev is not None:
            d = np.abs(m - prev)
            k = np.where(d > 0.25, 1.0, 0.65).astype(np.float32)
            m = prev + (m - prev) * k
        prev = m
        wr.stdin.write((m * 255 + 0.5).astype(np.uint8).tobytes())
        n += 1
        if n % 120 == 0:
            print("matte frame", n, flush=True)
    wr.stdin.close(); wr.wait(); rd.wait()
    print("MATTE", out, n, "frames")


if __name__ == "__main__":
    main()
