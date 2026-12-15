# /// script
# dependencies = ["opencv-python-headless", "numpy"]
# ///
"""Per-row picture check: one frame per listed time (no audio decoded), labelled tiles, one sheet per sequence."""
import subprocess, sys, numpy as np, cv2
H = "E:/Bullshit Folder/Henry/"; B = "E:/Bullshit Folder/"; P = "X:/Claude Projects/video-editor-client/video-editor/projects/"
F = {
 "KIIS": H + "Prince Jackson Opens Up_ Michael Jackson\u2019s Legacy, the Michael Movie _ Moments Fans Never Knew.mp4",
 "HB": H + "Prince Jackson, Philanthropist and Producer - Hotboxin' with Mike Tyson.mp4",
 "TODAY": B + "Jaafar Jackson on Auditioning for \u2018Michael,' Family Reactions, More.mp4",
 "PF": P + "mj-the-dad-he-never-had/sources/9Cnw4Hn6KL0/9Cnw4Hn6KL0.mp4",
 "PHM": H + "Michael Jackson - Private Home Movies (Full Version).mp4",
 "MEM": H + "Michael Jackson Memorial Service 1958-2009 (4K).mp4",
 "ZL": H + "Paris Jackson_ _the breeze,_ _just me and you,_ and Family _ Zane Lowe Interview.mp4",
 "GGN": P + "jermaine-mocked-skin/src/NOUJ2LxWV70.mkv",
 "LEAK": H + "EXCLUSIVE LEAK- Joe Jackson's FULL Interview.mp4",
}
SEQ = {
 "S1_candy": [("TODAY", t) for t in (104, 107, 110)],
 "S2_bubbles": [("KIIS", t) for t in (631, 636, 640, 645, 650, 655, 659, 663, 667)] + [("HB", t) for t in (128, 130.5, 132.5)],
 "S3_giraffe": [("HB", t) for t in (4136.5, 4139, 4142, 4144)] + [("KIIS", t) for t in (343.5, 347, 351, 356, 361, 366, 370, 374)],
 "S4_toys": [("KIIS", t) for t in (1433, 1437, 1440, 1443, 1446, 1449, 1452, 1456, 1460, 1465, 1469, 1473, 1477)],
 "S5_disguise": [("PF", t) for t in (503.5, 508, 513, 517.5)] + [("PHM", t) for t in (1315, 1319, 1324)] + [("MEM", t) for t in (9287, 9292, 9300, 9305, 9311, 9318, 9323, 9327, 9332, 9338, 9341.5, 9345, 9348)],
 "S6_iloveyou": [("ZL", t) for t in (747, 750, 753, 756, 760, 764, 768, 772, 774.5, 777, 780, 783, 786, 788.5, 791)],
 "S7S8_ggn": [("GGN", t) for t in (178, 181, 184, 187.5, 393, 395.5, 397.5, 399.5, 401.5, 416.5, 419.5, 422.5, 425.5, 428, 431, 433)],
 "S9_joe": [("LEAK", t) for t in (548, 551, 554, 557, 560, 563, 566, 569, 572, 575, 578, 581, 584, 587, 589.5)],
 "S10S11_hotboxin": [("HB", t) for t in (2571, 2574, 2577, 2580, 2583, 2586, 2589, 2592, 2598, 3603, 3607, 3610, 3619.5, 3622, 3625, 3628)],
}
OUT = sys.argv[1]; TW, TH = 320, 180
def grab(path, t):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", path, "-an", "-frames:v", "1",
                          "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw[:TW*TH*3], np.uint8).reshape(TH, TW, 3).copy() if len(raw) >= TW*TH*3 else np.zeros((TH, TW, 3), np.uint8)
for name, items in SEQ.items():
    tiles = []
    for src, t in items:
        im = grab(F[src], t)
        cv2.rectangle(im, (0, 0), (150, 20), (0, 0, 0), -1)
        cv2.putText(im, f"{src} {t:g}", (3, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        tiles.append(im)
    while len(tiles) % 4: tiles.append(np.zeros((TH, TW, 3), np.uint8))
    cv2.imwrite(f"{OUT}/{name}.jpg", np.vstack([np.hstack(tiles[i:i+4]) for i in range(0, len(tiles), 4)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(name, len(items), flush=True)
