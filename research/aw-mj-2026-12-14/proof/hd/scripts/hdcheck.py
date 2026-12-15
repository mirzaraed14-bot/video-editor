# /// script
# dependencies = ["opencv-python-headless", "numpy"]
# ///
"""Silent HD check: decode frames (no audio), find the teller's face, measure real detail.
Writes 1:1 face crops + a JSON of metrics. Nothing is played."""
import json, os, subprocess, sys
import numpy as np, cv2

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
H = "E:/Bullshit Folder/Henry/"
P = "X:/Claude Projects/video-editor-client/video-editor/projects/"
KIIS = H + "Prince Jackson Opens Up_ Michael Jackson\u2019s Legacy, the Michael Movie _ Moments Fans Never Knew.mp4"
HB = H + "Prince Jackson, Philanthropist and Producer - Hotboxin' with Mike Tyson.mp4"
GGN = P + "jermaine-mocked-skin/src/NOUJ2LxWV70.mkv"
JOBS = [
    ("02_bubbles", KIIS, 630, 670),
    ("03_giraffe", KIIS, 345, 375),
    ("04_toys", KIIS, 1436, 1449),
    ("05_marlon", H + "Michael Jackson Memorial Service 1958-2009 (4K).mp4", 9281, 9345),
    ("06_paris_zl", H + "Paris Jackson_ _the breeze,_ _just me and you,_ and Family _ Zane Lowe Interview.mp4", 746, 788),
    ("07_washer_ggn", GGN, 157, 189),
    ("07b_washer_katherine2010", H + "Katherine Jackson Interview 2010 Part 1.mp4", 243, 285),
    ("08_joe_leak", H + "EXCLUSIVE LEAK- Joe Jackson's FULL Interview.mp4", 547, 591),
    ("08b_joe_myson", H + "My Son, Michael Jackson - Joe Jackson In His Own Words - Full Documentary (4K 2160p) - the detail..mp4", 583, 608),
    ("08c_joe_taketwo", H + "The Michael Jackson Interview TAKE TWO_ The Footage You Were Never Meant To See (2003) - 4K UPSCALE.mp4", 2918, 2935),
    ("09_janet", H + "Janet-Jackson-SnapYT.App.mp4", 1640, 1688),
    ("10_pigeons", HB, 2564, 2596),
    ("11_brando", HB, 3598, 3631),
    ("12_paris_disney", P + "mj-the-dad-he-never-had/sources/9Cnw4Hn6KL0/9Cnw4Hn6KL0.mp4", 505, 521),
    ("13_oatmeal_ggn", GGN, 392, 434),
]
MODEL = "X:/Claude Projects/video-editor-client/video-editor/assets/models/face_detection_yunet_2023mar.onnx"

def grab(path, t):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", path,
           "-an", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")[:2])
    raw = subprocess.run(cmd, capture_output=True).stdout
    if len(raw) < w * h * 3:
        return None
    return np.frombuffer(raw[: w * h * 3], np.uint8).reshape(h, w, 3)

def hf_ratio(g):
    g = g.astype(np.float32)
    g -= g.mean()
    win = np.outer(np.hanning(g.shape[0]), np.hanning(g.shape[1]))
    F = np.abs(np.fft.fftshift(np.fft.fft2(g * win))) ** 2
    cy, cx = np.array(F.shape) // 2
    yy, xx = np.indices(F.shape)
    r = np.hypot((yy - cy) / cy, (xx - cx) / cx)  # 1.0 = Nyquist
    tot = F[(r > 0.05) & (r <= 1)].sum()
    return {k: float(F[(r > a) & (r <= b)].sum() / tot) for k, (a, b) in
            {"b50_67": (0.5, 0.667), "b67_100": (0.667, 1.0)}.items()}

res = []
for name, path, a, b in JOBS:
    if not os.path.exists(path):
        res.append({"name": name, "error": "missing"}); continue
    rows = []
    for i, t in enumerate(np.linspace(a + 1, b - 1, 5)):
        fr = grab(path, t)
        if fr is None:
            continue
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        det = cv2.FaceDetectorYN_create(MODEL, "", (g.shape[1], g.shape[0]), score_threshold=0.6)
        _, dets = det.detect(fr)
        faces = [] if dets is None else [(d[2] * d[3], int(d[0]), int(d[1]), int(d[2]), int(d[3])) for d in dets]
        if faces:
            _, x, y, w, h = max(faces)
        else:
            h0, w0 = g.shape; w = h = h0 // 4; x = w0 // 2 - w // 2; y = h0 // 4
        s = 360
        cx, cy = x + w // 2, y + h // 2
        x0 = int(max(0, min(g.shape[1] - s, cx - s // 2))); y0 = int(max(0, min(g.shape[0] - s, cy - s // 2)))
        crop = fr[y0:y0 + s, x0:x0 + s]
        gc = g[y0:y0 + s, x0:x0 + s]
        cv2.imwrite(os.path.join(OUT, f"{name}_{i}.png"), crop)
        m = hf_ratio(gc)
        rows.append({"t": round(float(t), 1), "face_px": int(h), "found": bool(faces),
                     "lapvar": round(float(cv2.Laplacian(gc, cv2.CV_64F).var()), 1), **{k: round(v * 1000, 2) for k, v in m.items()}})
    med = lambda k: float(np.median([r[k] for r in rows])) if rows else None
    res.append({"name": name, "frame": f"{g.shape[1]}x{g.shape[0]}", "face_px_med": med("face_px"), "lapvar_med": med("lapvar"),
                "hf50_67_permil": med("b50_67"), "hf67_100_permil": med("b67_100"), "rows": rows})
    print(name, res[-1]["frame"], "face", res[-1]["face_px_med"], "lap", res[-1]["lapvar_med"],
          "hf50-67", res[-1]["hf50_67_permil"], "hf67-100", res[-1]["hf67_100_permil"], flush=True)
json.dump(res, open(os.path.join(OUT, "hdcheck.json"), "w"), indent=1)
