# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["opencv-python-headless", "numpy", "mediapipe"]
# ///
"""still_depth.py: split a photo into two depth planes for the 2.5D PHOTO DEPTH layer (STYLE-LAYERS.md, layer "photo depth").
  person plane  = MediaPipe selfie_multiclass person matte (1 - P(background)), guided-filter refined on the photo's luma;
  backdrop plane = the photo with the people removed: the matte dilated, then cv2.inpaint (Telea) at quarter size, so the
                   backdrop has picture (not a hole) wherever the person plane slides off it.
  uv run presets/youtube-shorts/abundance-wisdom/layers/still_depth.py <photo.png> <out_dir> [x0 y0 x1 y1 crop]
writes <out_dir>/fg_rgba.png (straight alpha) and <out_dir>/bg.png, both at the (cropped) photo's own size."""
import os, sys
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
MODEL = os.path.join(ROOT, "assets", "models", "selfie_multiclass_256x256.tflite")


def guided(I, p, r, eps):
    box = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mI, mp_ = box(I), box(p)
    a = (box(I * p) - mI * mp_) / (box(I * I) - mI * mI + eps)
    b = mp_ - a * mI
    return box(a) * I + box(b)


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    im = cv2.cvtColor(cv2.imread(src, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    if len(sys.argv) >= 7:
        x0, y0, x1, y1 = map(int, sys.argv[3:7])
        im = im[y0:y1, x0:x1]
    H, W = im.shape[:2]
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=mpt.BaseOptions(model_asset_path=MODEL), running_mode=vision.RunningMode.IMAGE,
        output_confidence_masks=True, output_category_mask=False))
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im)))
    m = 1.0 - cv2.resize(r.confidence_masks[0].numpy_view(), (W, H), interpolation=cv2.INTER_LINEAR)
    I = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255.0
    s = 4
    g = guided(cv2.resize(I, (W // s, H // s), interpolation=cv2.INTER_AREA),
               cv2.resize(m.astype(np.float32), (W // s, H // s), interpolation=cv2.INTER_AREA), 4, 1e-3)
    m = np.clip(cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR), 0, 1)
    m = np.clip((m - 0.25) / 0.5, 0, 1)
    fg = np.dstack([im, (m * 255 + 0.5).astype(np.uint8)])
    cv2.imwrite(os.path.join(out, "fg_rgba.png"), cv2.cvtColor(fg, cv2.COLOR_RGBA2BGRA))
    hole = (m > 0.08).astype(np.uint8) * 255
    q = 4
    small = cv2.resize(im, (W // q, H // q), interpolation=cv2.INTER_AREA)
    hs = cv2.dilate(cv2.resize(hole, (W // q, H // q), interpolation=cv2.INTER_NEAREST), np.ones((9, 9), np.uint8))
    fill = cv2.inpaint(cv2.cvtColor(small, cv2.COLOR_RGB2BGR), hs, 9, cv2.INPAINT_TELEA)
    fill = cv2.GaussianBlur(cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6)
    hb = cv2.GaussianBlur(cv2.dilate(hole, np.ones((25, 25), np.uint8)).astype(np.float32) / 255, (0, 0), 8)[..., None]
    bg = cv2.cvtColor(im, cv2.COLOR_RGB2BGR).astype(np.float32) * (1 - hb) + fill.astype(np.float32) * hb
    cv2.imwrite(os.path.join(out, "bg.png"), np.clip(bg, 0, 255).astype(np.uint8))
    print("DEPTH", out, W, H, "person px %.1f %%" % (100 * float((m > 0.5).mean())))


if __name__ == "__main__":
    main()
