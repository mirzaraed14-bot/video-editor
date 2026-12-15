# /// script
# dependencies = ["opencv-python-headless", "numpy"]
# ///
import json, sys, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hdcheck_lib as L
res = json.load(open("hd/hdcheck.json"))
paths = {n: p for n, p, a, b in L.JOBS}
tiles, out = [], []
def rt(g, k):
    h, w = g.shape
    d = cv2.resize(g, (int(round(w / k)), int(round(h / k))), interpolation=cv2.INTER_AREA)
    u = cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)
    return float(np.sqrt(np.mean((g.astype(np.float32) - u.astype(np.float32)) ** 2)))
for r in res:
    best = max(r["rows"], key=lambda x: x["face_px"])
    fr = L.grab(paths[r["name"]], best["t"])
    det = cv2.FaceDetectorYN_create(L.MODEL, "", (fr.shape[1], fr.shape[0]), score_threshold=0.6)
    _, d = det.detect(fr)
    x, y, w, h = [int(v) for v in max(d, key=lambda q: q[2] * q[3])[:4]]
    S = 300
    cx, cy = x + w // 2, y + int(0.42 * h)
    x0 = max(0, min(fr.shape[1] - S, cx - S // 2)); y0 = max(0, min(fr.shape[0] - S, cy - S // 2))
    c = fr[y0:y0 + S, x0:x0 + S].copy()
    g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY)
    m = {k: round(rt(g, k), 2) for k in (1.5, 2.0, 3.0)}
    ratio = round(m[1.5] / m[3.0], 3)
    out.append({"name": r["name"], "t": best["t"], "face_px": int(h), "rmse_rt": m, "r15_over_r3": ratio})
    print(f"{r['name']:26s} t={best['t']:8.1f} face {h:4d}px  RT-loss 1.5x {m[1.5]:5.2f}  2x {m[2.0]:5.2f}  3x {m[3.0]:5.2f}  ratio1.5/3 {ratio}")
    lab = np.zeros((26, S, 3), np.uint8)
    cv2.putText(lab, r["name"][:24], (4, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    tiles.append(np.vstack([lab, c]))
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]
cv2.imwrite("hd/sheet_1to1.png", np.vstack(rows))
json.dump(out, open("hd/hd2.json", "w"), indent=1)
