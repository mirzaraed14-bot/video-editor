#!/usr/bin/env python3
"""build_ba.py: the Onyx BEFORE/AFTER review video, built from ONE small ba.json per job (PIL + numpy + ffmpeg, no browser).

  python presets/youtube-shorts/onyx-samples/kit/before-after/build_ba.py projects/<job>/review-ba/ba.json [--no-copy]

16:9 1920x1080 at 30000/1001, black, two phone frames. Title card -> BEFORE (their Short plays with its own audio, pointer cards rise in on the
right) -> transition (left phone dims and sets back, right phone slides in with motion blur) -> AFTER (our sample plays in full, tags timed to
what changed) -> end card (original Short + the host's conditions). Audio: only the playing phone's audio, each source ONE static gain to the
same integrated LUFS, no music, one soft swish per card/tag/phone entrance (peak sfx_under_db under the voice peak). No captions, no CTA.
Outputs projects/<job>/review-ba/<job>.review-ba.mp4 (+ copy to X:/Claude Projects/Exports/ unless --no-copy) and ba-report.json.
Silent: nothing is ever played, only decoded to pipes / -f null.
"""
import json, math, os, re, subprocess, sys, shutil, time
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # the box runs near its commit limit (Premiere + Chrome open): no per-thread BLAS buffers
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
FONT_BOLD = os.path.join(REPO, "assets", "fonts", "Inter-Bold.otf")
FONT_BLACK = os.path.join(REPO, "assets", "fonts", "Inter-Black.otf")
EXPORTS = os.environ.get("VE_EXPORT_DIR", "X:/Claude Projects/Exports")

W, H = 1920, 1080
FPSN, FPSD = 30000, 1001
DT = FPSD / FPSN
SR = 48000

# ---- look (one template; every number here is the look) ------------------------------------------------------------------------------
GOLD = np.array([232, 185, 74], np.float32)
WHITE = np.array([245, 245, 245], np.float32)
MUTED = np.array([150, 150, 150], np.float32)
CARD_BG = np.array([20, 20, 20], np.float32)
CARD_EDGE = np.array([46, 46, 46], np.float32)
BAR_GREY = np.array([120, 120, 120], np.float32)
BODY = np.array([14, 14, 14], np.float32)
BODY_EDGE = np.array([58, 58, 58], np.float32)

SCR_W, SCR_H, BEZEL = 468, 832, 12          # 9:16 screen (room for the credit line across the top)
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
PH_Y = 172                                   # outer top of both phones (labels above them, the credit line above the labels)
PH_LX = 236                                  # outer left of the BEFORE phone
PH_RX = 560                                  # outer left of the AFTER phone
LEFT_CX_AFTER = 330                          # the BEFORE phone's centre x once it has set back
LABEL_SIZE, TYPE_SIZE = 52, 52              # nothing under 48 px
CARD_X, CARD_W = 880, 920
TAG_X, TAG_MAXW = 1120, 740
SCALE_BACK, DIM_BACK = 0.70, 0.38

T_TITLE_OUT = 0.0                            # NO INTRO CARD (Affan 11-27): their Short starts at frame 0, the credit line sits above everything
T_STAGE = 0.0
T_PLAY_B = 0.0
HOLD_AFTER_B = 0.0                           # OURS STARTS THE INSTANT THEIRS ENDS (Affan 11-27: no gap)
TR_DUR = 0.45
PLAY_A_LEAD = 0.20                           # our audio + picture start this long after the transition starts (theirs has just ended)
GAP_PLAY_A = 0.10
HOLD_END_A = 0.6
PHONES_OUT = 0.5
END_HOLD = 3.0
CREDIT_Y = 20
CARD_RISE = 0.45
TAG_RISE = 0.35


def fnt(path, size):
    return ImageFont.truetype(path, size)


def ease_out(p, k=4):
    p = min(max(p, 0.0), 1.0)
    return 1 - (1 - p) ** k


def ease_io(p):
    p = min(max(p, 0.0), 1.0)
    return 3 * p * p - 2 * p ** 3


def snap(t):
    return round(t / DT) * DT


# ---- sprites -------------------------------------------------------------------------------------------------------------------------
def rr_alpha(w, h, r, ss=4):
    im = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], r * ss, fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255.0


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def text_rgba(lines, font, color, spacing=0, line_h=None, align="left"):
    lh = line_h or int(font.size * 1.2)
    widths = [font.getlength(l) + spacing * max(len(l) - 1, 0) for l in lines]
    w = int(math.ceil(max(widths))) + 8
    h = lh * len(lines) + 8
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x0 = 4 if align == "left" else (w - widths[i]) / 2
        if spacing:
            x = x0
            for ch in l:
                d.text((x, 4 + i * lh), ch, font=font, fill=tuple(int(c) for c in color) + (255,))
                x += font.getlength(ch) + spacing
        else:
            d.text((x0, 4 + i * lh), l, font=font, fill=tuple(int(c) for c in color) + (255,))
    a = np.asarray(im, np.float32)
    return a[..., :3], a[..., 3] / 255.0


class Sprite:
    def __init__(self, rgb, a, name=""):
        self.rgb, self.a, self.name = rgb.astype(np.float32), a.astype(np.float32), name
        self.h, self.w = a.shape


def solid(color, a):
    rgb = np.empty(a.shape + (3,), np.float32)
    rgb[:] = color
    return rgb


def paste_text(rgb, trgb, ta, x, y):
    reg = rgb[y:y + ta.shape[0], x:x + ta.shape[1]]
    hh, ww = reg.shape[:2]
    reg[:] = reg * (1 - ta[:hh, :ww, None]) + trgb[:hh, :ww] * ta[:hh, :ww, None]


GREEN = np.array([110, 205, 150], np.float32)
ICON = 40


def icon_alpha(kind, ss=4):
    """kind 'works' = a check mark, anything else = an arrow pointing on (could go further)"""
    n = ICON * ss
    im = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(im)
    lw = 6 * ss
    if kind == "works":
        pts = [(0.08 * n, 0.55 * n), (0.36 * n, 0.82 * n), (0.92 * n, 0.18 * n)]
        d.line(pts, fill=255, width=lw, joint="curve")
    else:
        d.line([(0.06 * n, 0.5 * n), (0.88 * n, 0.5 * n)], fill=255, width=lw)
        d.line([(0.58 * n, 0.2 * n), (0.9 * n, 0.5 * n), (0.58 * n, 0.8 * n)], fill=255, width=lw, joint="curve")
    return np.asarray(im.resize((ICON, ICON), Image.LANCZOS), np.float32) / 255.0


def pointer_card(p, f_label, f_body, h_fixed=None):
    """a breakdown callout: icon + CATEGORY on the first row, the observation (<= 2 lines) under it. kind: works | further"""
    pad_x, pad_y = 48, 21
    col = GREEN if p.get("kind", "further") == "works" else WHITE
    body = [ln for part in p["text"].split("\n") for ln in wrap(part, f_body, CARD_W - 2 * pad_x - 10)]   # "\n" = a forced break
    lh = int(f_body.size * 1.2)
    lab_h = int(f_label.size * 1.2)
    h = h_fixed or (pad_y + lab_h + 8 + lh * len(body) + pad_y)
    a = rr_alpha(CARD_W, h, 26)
    inner = rr_alpha(CARD_W - 4, h - 4, 24)
    rgb = solid(CARD_EDGE, a)
    rgb[2:h - 2, 2:CARD_W - 2] = np.where(inner[..., None] > 0.5, CARD_BG, rgb[2:h - 2, 2:CARD_W - 2])
    bar = rr_alpha(8, h - 44, 4)
    rgb[22:h - 22, 20:28] = rgb[22:h - 22, 20:28] * (1 - bar[..., None]) + col * bar[..., None]
    ia = icon_alpha(p.get("kind", "further"))
    y0 = pad_y + (lab_h - ICON) // 2 + 4
    rgb[y0:y0 + ICON, pad_x:pad_x + ICON] = rgb[y0:y0 + ICON, pad_x:pad_x + ICON] * (1 - ia[..., None]) + col * ia[..., None]
    word = "WORKS" if p.get("kind", "further") == "works" else "GO FURTHER"
    lrgb, la = text_rgba([f"{word} · {p['label'].upper()}"], f_label, col, spacing=3, line_h=lab_h)
    paste_text(rgb, lrgb, la, pad_x + ICON + 16, pad_y)
    trgb, ta = text_rgba(body, f_body, WHITE, line_h=lh)
    paste_text(rgb, trgb, ta, pad_x - 4, pad_y + lab_h + 8)
    return Sprite(rgb, a, "pointer:" + p["label"] + ":" + p["text"])


def tag_chip(text, font):
    pad_x, pad_y = 30, 22
    lines = wrap(text, font, TAG_MAXW - 2 * pad_x)
    lh = int(font.size * 1.15)
    tw = max(font.getlength(l) for l in lines)
    w = int(math.ceil(tw)) + 2 * pad_x + 8
    h = lh * len(lines) + 2 * pad_y + 8
    a = rr_alpha(w, h, 30)
    rgb = solid(GOLD, a)
    trgb, ta = text_rgba(lines, font, np.array([10, 10, 10], np.float32), line_h=lh)
    paste_text(rgb, trgb, ta, pad_x, pad_y)
    return Sprite(rgb, a, "tag:" + text)


def label_sprite(text, font, color, spacing=6):
    rgb, a = text_rgba([text], font, color, spacing=spacing)
    return Sprite(solid(color, a), a, "label:" + text)


PHONE_OUT_A = rr_alpha(PH_W, PH_H, 60)
PHONE_IN_A = rr_alpha(SCR_W, SCR_H, 48)
_ring = rr_alpha(PH_W - 4, PH_H - 4, 58)
PHONE_BODY = np.empty((PH_H, PH_W, 3), np.float32)
PHONE_BODY[:] = BODY_EDGE
PHONE_BODY[2:PH_H - 2, 2:PH_W - 2] = BODY_EDGE * (1 - _ring[..., None]) + BODY * _ring[..., None]
IN_FULL = np.zeros((PH_H, PH_W), np.float32)
IN_FULL[BEZEL:BEZEL + SCR_H, BEZEL:BEZEL + SCR_W] = PHONE_IN_A


_PB = np.empty((PH_H, PH_W, 3), np.float32)     # shared phone buffer: the box runs near its memory commit limit, so no big per-frame allocations
CHUNK = 96


def phone_image(frame):
    """frame: uint8 SCR_H x SCR_W x 3 -> float rgb PH_H x PH_W x 3 (screen inside the bezel). Returns the SHARED buffer: copy it to keep it."""
    _PB[:] = PHONE_BODY
    for r0 in range(0, SCR_H, 64):
        r1 = min(r0 + 64, SCR_H)
        reg = _PB[BEZEL + r0:BEZEL + r1, BEZEL:BEZEL + SCR_W]
        reg += (frame[r0:r1] - reg) * PHONE_IN_A[r0:r1, :, None]
    return _PB


def blit(cv, rgb, a, x, y, op=1.0, ymin=0):
    h, w = a.shape
    x0, y0, x1, y1 = max(x, 0), max(y, 0, ymin), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0 or op <= 0:
        return
    for r0 in range(y0, y1, CHUNK):
        r1 = min(r0 + CHUNK, y1)
        sa = a[r0 - y:r1 - y, x0 - x:x1 - x] * op
        s = rgb[r0 - y:r1 - y, x0 - x:x1 - x]
        reg = cv[r0:r1, x0:x1]
        reg += (s - reg) * sa[..., None]


# ---- sources -------------------------------------------------------------------------------------------------------------------------
def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, **kw)


def make_vf():
    return f"fps={FPSN}/{FPSD},scale={SCR_W}:{SCR_H}:flags=lanczos:in_color_matrix=bt709:out_range=full,format=rgb24"


VF = make_vf()


def seg_graph(segs, tail):
    """filter_complex that trims each source segment, concatenates them, then applies `tail` -> [out]"""
    parts = [f"[0:v]trim=start={s:.4f}:end={e:.4f},setpts=PTS-STARTPTS[v{i}]" for i, (s, e) in enumerate(segs)]
    if len(segs) == 1:
        return ";".join(parts) + f";[v0]{tail}[out]" if tail else ";".join(parts).replace("[v0]", "[out]")
    return ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0" + (f",{tail}" if tail else "") + "[out]"


def count_seg_frames(path, segs):
    r = run(["ffmpeg", "-hide_banner", "-i", path, "-filter_complex", seg_graph(segs, f"fps={FPSN}/{FPSD}"), "-map", "[out]", "-an", "-fps_mode", "passthrough", "-f", "null", "-"])
    return int(re.findall(r"frame=\s*(\d+)", r.stderr.decode(errors="replace"))[-1])


class FrameReader:
    """sequential reader of the used segments, scaled to the phone screen (streamed, nothing held but the current frame)"""
    def __init__(self, path, segs):
        cmd = ["ffmpeg", "-v", "error", "-i", path, "-filter_complex", seg_graph(segs, VF), "-map", "[out]", "-an", "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=SCR_W * SCR_H * 3 * 4)
        self.first = self._read()
        self.cur, self.idx = self.first, 0

    def _read(self):
        b = self.p.stdout.read(SCR_W * SCR_H * 3)
        if len(b) < SCR_W * SCR_H * 3:
            return None
        return np.frombuffer(b, np.uint8).reshape(SCR_H, SCR_W, 3)

    def get(self, i):
        if i < self.idx:
            return self.first if i == 0 else self.cur
        while self.idx < i:
            f = self._read()
            if f is None:
                break
            self.cur, self.idx = f, self.idx + 1
        return self.cur


def decode_audio(path, segs):
    parts = []
    for s, e in segs:
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{s:.4f}", "-t", f"{e - s:.4f}", "-i", path, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
        parts.append(np.frombuffer(run(cmd).stdout, np.float32).reshape(-1, 2).copy())
    if len(parts) > 1:                       # a join between two played segments: 8 ms fades so it never clicks
        parts = [fade(x, 0.008, 0.008) for x in parts]
    return np.concatenate(parts) if len(parts) > 1 else parts[0]


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout.decode().split()[0])


def measure(a):
    """integrated LUFS + true peak of a float stereo array (ffmpeg ebur128, raw pipe)"""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       input=a.astype(np.float32).tobytes(), capture_output=True)
    t = r.stderr.decode(errors="replace")
    tail = t[t.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1))
    TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail).group(1))
    return I, TP


def db(x):
    return 20 * math.log10(max(x, 1e-9))


def fade(a, fin_s, fout_s):
    a = a.copy()
    n = int(fin_s * SR)
    if n:
        a[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    n = int(fout_s * SR)
    if n:
        a[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
    return a


# ---- the build -----------------------------------------------------------------------------------------------------------------------
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    ba_path = os.path.abspath(args[0])
    ba = json.load(open(ba_path, encoding="utf-8"))
    global FPSN, FPSD, DT, VF
    FPSN, FPSD = ba.get("fps", [30000, 1001])        # the SAMPLE's native frame rate (no Topaz, no retime)
    DT = FPSD / FPSN
    VF = make_vf()
    os.chdir(REPO)
    job = ba["job"]
    out_dir = os.path.dirname(ba_path)
    out_mp4 = os.path.join(out_dir, f"{job}.review-ba.mp4")
    sfxmap = json.load(open(os.path.join(HERE, "sfx.json"), encoding="utf-8"))
    A = ba.get("audio", {})
    target_i = A.get("target_lufs", -15.0)
    under = A.get("sfx_under_db", 12)

    their_path = os.path.join(REPO, ba["their"]["video"])
    ours_path = os.path.join(REPO, ba["ours"]["video"])
    their_segs = ba["their"].get("segments") or [[0.0, duration(their_path)]]
    ours_segs = [[0.0, 1e6]]
    nB = count_seg_frames(their_path, their_segs)
    nA = count_seg_frames(ours_path, ours_segs)
    dur_their, dur_ours = nB * DT, nA * DT
    a_their = decode_audio(their_path, their_segs)[:int(round(dur_their * SR))]
    a_ours = decode_audio(ours_path, [[0.0, dur_ours]])[:int(round(dur_ours * SR))]
    rep = {"job": job, "their_frames": nB, "ours_frames": nA}

    # --- audio: ONE static gain each to the same integrated LUFS (never past -1 dBFS true peak)
    meas = {key: measure(a) for key, a in (("their", a_their), ("ours", a_ours))}
    # the common target: the requested one, or lower when a source cannot reach it without its true peak passing -1 dBFS
    # (then BOTH sections drop to what the limiting one can reach, so they stay matched)
    reach = min(I + (-1.0 - TP) for I, TP in meas.values())
    target_eff = min(target_i, reach)
    gains = {}
    for key, (I, TP) in meas.items():
        gains[key] = dict(measured_lufs=I, true_peak=TP, gain_db=round(target_eff - I, 3),
                          warn=(f"target lowered to {target_eff:.2f} LUFS (the other source's true peak limits the gain)" if target_eff < target_i - 1e-6 else None))
    a_their = fade(a_their * np.float32(10 ** (gains["their"]["gain_db"] / 20)), 0.010, 0.012)
    a_ours = fade(a_ours * np.float32(10 ** (gains["ours"]["gain_db"] / 20)), 0.010, 0.025)
    rep["gains"] = gains

    # --- timeline (every start on the frame grid)
    tB0 = snap(T_PLAY_B)
    tB1 = tB0 + dur_their
    pointers = ba["pointers"]
    t_tr = snap(tB1 + HOLD_AFTER_B)
    t_slide_end = t_tr + TR_DUR
    tA0 = snap(t_tr + PLAY_A_LEAD)
    tA1 = tA0 + dur_ours
    t_phones_out = snap(tA1 + HOLD_END_A)
    t_end_in = t_phones_out + PHONES_OUT - 0.1
    T_TOTAL = snap(t_phones_out + PHONES_OUT + END_HOLD)
    NFR = int(round(T_TOTAL / DT))
    rep["timeline"] = dict(title_out=T_TITLE_OUT, their_play=[round(tB0, 3), round(tB1, 3)], transition=[round(t_tr, 3), round(t_slide_end, 3)],
                           ours_play=[round(tA0, 3), round(tA1, 3)], end_card_in=round(t_end_in, 3), total_s=round(T_TOTAL, 3), frames=NFR)

    # --- sprites and layout
    f_card, f_tag, f_lab = fnt(FONT_BOLD, TYPE_SIZE), fnt(FONT_BLACK, TYPE_SIZE), fnt(FONT_BLACK, LABEL_SIZE)
    f_clab = fnt(FONT_BLACK, 48)
    SLOTS = 3                                    # callouts stack in 3 slots; the 4th takes the 1st slot (the old one rises out), and so on
    cards = [pointer_card(p, f_clab, f_card) for p in pointers]
    maxh = max(c.h for c in cards)
    cards = [pointer_card(p, f_clab, f_card, h_fixed=maxh) for p in pointers]
    gap = 20
    hl = ba.get("header_lines") or [ba.get("pointers_header", "WHAT WE NOTICED")]
    head_parts = [label_sprite(hl[0], fnt(FONT_BLACK, 48), WHITE, spacing=3)] + [label_sprite(x, fnt(FONT_BLACK, 48), MUTED, spacing=3) for x in hl[1:]]
    head_h = sum(s.h for s in head_parts) + 4 * (len(head_parts) - 1)
    col_h = head_h + 26 + SLOTS * maxh + gap * (SLOTS - 1)
    col_top = PH_Y + (PH_H - col_h) // 2
    slot_y = [col_top + head_h + 26 + i * (maxh + gap) for i in range(SLOTS)]
    ys = [slot_y[k % SLOTS] for k in range(len(cards))]
    head_xy = (CARD_X + 6, col_top)
    arr = [tB0 + p["at"] for p in pointers]                       # arrival times; callout 4+ pushes the stack up one slot (scroll), the top one fades out
    slot_step = maxh + gap
    tags = [tag_chip(t["text"], f_tag) for t in ba["tags"]]
    ah = ba.get("after_header", [])
    ah_parts = [label_sprite(x["text"], fnt(FONT_BLACK, 48), {"gold": GOLD, "white": WHITE}.get(x.get("tone", "muted"), MUTED), spacing=2) for x in ah]
    ah_top = PH_Y + 30
    ah_h = sum(sp.h for sp in ah_parts) + 4 * max(len(ah_parts) - 1, 0)
    tag_y = ah_top + ah_h + 60 if ah_parts else PH_Y + (PH_H - 260) // 2
    lab_b = label_sprite("BEFORE", f_lab, WHITE)
    lab_a = label_sprite("AFTER", f_lab, GOLD)
    t1rgb, t1a = text_rgba([f"{ba['show']}'s Short"], fnt(FONT_BOLD, 84), MUTED)
    title1 = Sprite(solid(MUTED, t1a), t1a, "title1")
    f2 = fnt(FONT_BLACK, 150)
    parts = [("BEFORE", WHITE), (" vs ", MUTED), ("AFTER", GOLD)]
    w2 = int(sum(f2.getlength(t) for t, _ in parts)) + 16
    t2_rgb = np.zeros((190, w2, 3), np.float32)
    t2_a = np.zeros((190, w2), np.float32)
    xx = 6
    for t, col in parts:
        s_rgb, s_a = text_rgba([t], f2, col, line_h=180)
        hh, ww = min(s_a.shape[0], 190), min(s_a.shape[1], w2 - xx)
        t2_rgb[:hh, xx:xx + ww] = np.where(s_a[:hh, :ww, None] > 0, s_rgb[:hh, :ww], t2_rgb[:hh, xx:xx + ww])
        t2_a[:hh, xx:xx + ww] = np.maximum(t2_a[:hh, xx:xx + ww], s_a[:hh, :ww])
        xx += int(f2.getlength(t))
    title2 = Sprite(t2_rgb, t2_a, "title2")
    cparts = ba.get("credit_parts") or [[f"{ba['show'].upper()}'S SHORT", "muted"], ["  ·  ORIGINAL: ", "muted"], [ba["end"]["handle"], "white"]]
    fcr = fnt(FONT_BLACK, 48)
    cw_total = int(sum(fcr.getlength(t) for t, _ in cparts)) + 16
    c_rgb = np.zeros((66, cw_total, 3), np.float32); c_a = np.zeros((66, cw_total), np.float32); cx0 = 6
    for t, tone in cparts:
        s_rgb, s_a = text_rgba([t], fcr, {"white": WHITE, "gold": GOLD}.get(tone, MUTED), line_h=58)
        hh, ww = min(s_a.shape[0], 66), min(s_a.shape[1], cw_total - cx0)
        c_rgb[:hh, cx0:cx0 + ww] = np.where(s_a[:hh, :ww, None] > 0, s_rgb[:hh, :ww], c_rgb[:hh, cx0:cx0 + ww])
        c_a[:hh, cx0:cx0 + ww] = np.maximum(c_a[:hh, cx0:cx0 + ww], s_a[:hh, :ww])
        cx0 += int(fcr.getlength(t))
    credit = Sprite(c_rgb, c_a, "credit-line")
    endd = ba["end"]
    end_label = label_sprite(endd["label"].upper(), fnt(FONT_BLACK, 56), MUTED)
    end_handle = label_sprite(endd["handle"], fnt(FONT_BLACK, 128), WHITE, spacing=0)
    end_lines = []
    for ln in endd.get("lines", []):
        for wl in wrap(ln, fnt(FONT_BOLD, 52), 1500):
            end_lines.append(label_sprite(wl, fnt(FONT_BOLD, 52), MUTED, spacing=0))
    t1x, t2x = (W - title1.w) // 2, (W - title2.w) // 2
    title_y = (H - (title1.h + 20 + title2.h)) // 2
    end_total = end_label.h + 18 + end_handle.h + (24 + sum(s.h + 6 for s in end_lines) if end_lines else 0)
    ey = (H - end_total) // 2

    rects = []
    def reg(sp, x, y): rects.append((sp.name, x, y, x + sp.w, y + sp.h))
    for c, yy in zip(cards, ys): reg(c, CARD_X, yy)
    hy = head_xy[1]
    for hp in head_parts:
        reg(hp, head_xy[0], hy); hy += hp.h + 4
    if col_top < 20 or col_top + col_h > H - 20:
        print("CALLOUT COLUMN DOES NOT FIT", col_top, col_h); sys.exit(2)
    for tg in tags: reg(tg, TAG_X, tag_y)
    ay = ah_top
    for sp in ah_parts:
        reg(sp, TAG_X + 6, ay); ay += sp.h + 4
    reg(credit, (W - credit.w) // 2, CREDIT_Y)
    reg(end_label, (W - end_label.w) // 2, ey); reg(end_handle, (W - end_handle.w) // 2, ey + end_label.h + 18)
    yy = ey + end_label.h + 18 + end_handle.h + 24
    for s in end_lines:
        reg(s, (W - s.w) // 2, yy); yy += s.h + 6
    reg(lab_b, PH_LX + (PH_W - lab_b.w) // 2, PH_Y - lab_b.h - 6)
    reg(lab_b, int(LEFT_CX_AFTER - lab_b.w / 2), PH_Y - lab_b.h - 6)
    reg(lab_a, PH_RX + (PH_W - lab_a.w) // 2, PH_Y - lab_a.h - 6)
    bad = [(n, x0, y0, x1, y1) for n, x0, y0, x1, y1 in rects if x0 < 60 or y0 < 20 or x1 > W - 60 or y1 > H - 20]
    rep["text_rects"] = [dict(name=n, box=[x0, y0, x1, y1]) for n, x0, y0, x1, y1 in rects]
    rep["text_outside_frame"] = bad
    if bad:
        print("TEXT OUTSIDE SAFE AREA:", bad)
        sys.exit(2)

    # --- audio mix: the two voice sections + swishes
    total_n = int(round(T_TOTAL * SR))
    mix = np.zeros((total_n, 2), np.float32)
    iB, iA = int(round(tB0 * SR)), int(round(tA0 * SR))
    mix[iB:iB + len(a_their)] += a_their
    mix[iA:iA + len(a_ours)] += a_ours
    peak_their, peak_ours = float(np.abs(a_their).max()), float(np.abs(a_ours).max())
    sfx_dir = os.path.join(HERE, "sfx")

    def load(fn):
        raw = run(["ffmpeg", "-v", "error", "-i", os.path.join(sfx_dir, fn), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

    cues = []
    lib, roles, delta = sfxmap["library"], sfxmap["roles"], sfxmap["role_delta_db"]

    def cue(kind, name, t_event, ref_peak, note):
        spec = lib[name]
        s = load(spec["file"])
        if spec.get("dur"):
            s = s[:int(spec["dur"] * SR)]
        s = s / max(float(np.abs(s).max()), 1e-6) * np.float32(ref_peak * 10 ** (-(under + delta.get(kind, 0)) / 20))
        s = fade(s, 0.003, spec.get("tail", 0.04))
        i0 = int(round((t_event - spec["offset"]) * SR))
        i0c = max(i0, 0)
        s = s[i0c - i0:]
        n = min(len(s), total_n - i0c)
        mix[i0c:i0c + n] += s[:n]
        cues.append(dict(kind=kind, sound=name, t_event=round(t_event, 3), note=note, peak_dbfs=round(db(float(np.abs(s).max())), 2),
                         under_voice_peak_db=round(db(ref_peak) - db(float(np.abs(s).max())), 2)))

    n_works = n_further = 0
    for p in pointers:                          # a different sound per callout: tonal glass for what works, paper for what could go further (rotating)
        if p.get("kind", "further") == "works":
            nm = roles["works"][n_works % len(roles["works"])]; n_works += 1
        else:
            nm = roles["further"][n_further % len(roles["further"])]; n_further += 1
        cue(p.get("kind", "further"), nm, tB0 + p["at"] + 0.16, peak_their, p["label"] + ": " + p["text"].replace(chr(10), " "))
    cue("slide", roles["slide"], t_tr + 0.12, peak_ours, "phone slide-in")
    cue("land", roles["land"], t_slide_end + 0.04, peak_ours, "phone lands")
    if ba.get("after_header"):
        cue("tag", roles.get("header", "glass_calm"), t_tr + 0.85, peak_ours, "after header (editing stats)")
    for k, t in enumerate(ba["tags"]):
        nm = t.get("sfx") or roles["tags"][k % len(roles["tags"])]
        cue("tag", nm, tA0 + t["in"] + 0.10, peak_ours, t["text"])
    cue("end", roles["end"], t_end_in + 0.22, peak_ours, "end card handle")
    mix_peak = float(np.abs(mix).max())
    rep["mix_peak_dbfs"] = round(db(mix_peak), 2)
    rep["cues"] = cues
    if mix_peak > 0.97:
        print("MIX PEAK TOO HOT", db(mix_peak)); sys.exit(3)
    f32 = os.path.join(out_dir, "_mix.f32")
    mix.astype(np.float32).tofile(f32)

    # --- video
    ours_reader = FrameReader(ours_path, ours_segs)
    their_reader = FrameReader(their_path, their_segs)
    left_cache = {}

    def left_phone(f, scale, dim):
        key = (round(scale, 4), round(dim, 3), id(f))
        if key in left_cache:
            return left_cache[key]
        img = phone_image(f)
        if dim < 0.999:
            img = img * np.float32(dim)
        elif abs(scale - 1) <= 1e-4:
            return img, PHONE_OUT_A           # live BEFORE frame: the shared buffer, used at once
        a = PHONE_OUT_A
        if abs(scale - 1) > 1e-4:
            nw, nh = int(round(PH_W * scale)), int(round(PH_H * scale))
            img = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((nw, nh), Image.LANCZOS), np.float32)
            a = np.asarray(Image.fromarray((PHONE_OUT_A * 255).astype(np.uint8)).resize((nw, nh), Image.LANCZOS), np.float32) / 255
        if len(left_cache) > 3:
            left_cache.clear()
        left_cache[key] = (img, a)
        return img, a

    def state_left(t):
        p = ease_io((t - t_tr) / TR_DUR)
        return 1 - (1 - SCALE_BACK) * p, 1 - (1 - DIM_BACK) * p, (PH_LX + PH_W / 2) + (LEFT_CX_AFTER - (PH_LX + PH_W / 2)) * p

    def slide_dx(t):
        p = (t - (t_tr + 0.05)) / TR_DUR
        return (1 - ease_out(p, 4)) * (W - PH_RX + 120) if p < 1 else 0.0

    def draw(t, cv):
        stage_in = 1.0
        end_out = 1 - ease_out((t - t_phones_out) / PHONES_OUT, 2) if t >= t_phones_out else 1.0
        phone_op = stage_in * end_out
        blit(cv, credit.rgb, credit.a, (W - credit.w) // 2, CREDIT_Y, end_out)
        if t < t_tr + 0.6:
            hop = ease_out((t - (tB0 + 0.1)) / 0.45, 3)
            hexit = ease_out((t - (t_tr + 0.10)) / 0.22, 2)
            yh = head_xy[1]
            for hp in head_parts:
                blit(cv, hp.rgb, hp.a, head_xy[0], int(yh + (1 - hop) * 30 - hexit * 24), hop * (1 - hexit))
                yh += hp.h + 4
            scroll = sum(ease_io((t - arr[j]) / 0.35) for j in range(SLOTS, len(cards)))
            for k, (p, c) in enumerate(zip(pointers, cards)):
                cin = ease_out((t - arr[k]) / CARD_RISE, 3)
                cex = ease_out((t - (t_tr + 0.10 + 0.02 * (k % SLOTS))) / 0.22, 2)
                pos = k - scroll
                op = cin * (1 - cex) * min(max(1 + pos, 0.0), 1.0)
                if op > 0.001:
                    cy = slot_y[0] + pos * slot_step + (1 - cin) * (44 if k < SLOTS else 0) - cex * 26
                    blit(cv, c.rgb, c.a, CARD_X, int(cy), op, ymin=slot_y[0] - 6)
        if phone_op > 0.001:
            s, d, lcx = state_left(t)
            fi = min(max(int((t - tB0) / DT + 1e-6), 0), nB - 1)
            img, a = left_phone(their_reader.get(fi), s, d)
            lw, lh = a.shape[1], a.shape[0]
            lx = int(lcx - lw / 2)
            ly = PH_Y + (PH_H - lh) // 2 + int((1 - stage_in) * 34)
            blit(cv, img, a, lx, ly, phone_op)
            lab_op = phone_op * (1 - (1 - DIM_BACK) * ease_io((t - t_tr) / TR_DUR) * 0.55)
            blit(cv, lab_b.rgb, lab_b.a, int(lcx - lab_b.w / 2), ly - lab_b.h - 6, lab_op)
            if t >= t_tr:
                dx = slide_dx(t)
                gi = min(max(int((t - tA0) / DT + 1e-6), 0), nA - 1)
                rimg = phone_image(ours_reader.get(gi))
                rx = int(PH_RX + dx)
                blit(cv, rimg, PHONE_OUT_A, rx, PH_Y, end_out)
                blit(cv, lab_a.rgb, lab_a.a, rx + (PH_W - lab_a.w) // 2, PH_Y - lab_a.h - 6, end_out)
        if ah_parts and t >= t_tr + 0.3:
            hin = ease_out((t - (t_tr + 0.40)) / 0.45, 3)
            hout = 1 - ease_out((t - t_phones_out) / PHONES_OUT, 2) if t >= t_phones_out else 1.0
            yh2 = ah_top
            for sp in ah_parts:
                blit(cv, sp.rgb, sp.a, TAG_X + 6, int(yh2 + (1 - hin) * 30), hin * hout)
                yh2 += sp.h + 4
        for tg, spec in zip(tags, ba["tags"]):
            tin, tout = tA0 + spec["in"], tA0 + spec["out"]
            if tin - 0.01 <= t <= tout + 0.4:
                pin = ease_out((t - tin) / TAG_RISE, 3)
                pout = ease_out((t - tout) / 0.3, 2)
                op = pin * (1 - pout)
                if op > 0.001:
                    blit(cv, tg.rgb, tg.a, TAG_X, int(tag_y + (1 - pin) * 36 - pout * 24), op)
        if t >= t_end_in:
            def rise(t0, dur=0.5): return ease_out((t - t0) / dur, 3)
            r0 = rise(t_end_in)
            blit(cv, end_label.rgb, end_label.a, (W - end_label.w) // 2, int(ey + (1 - r0) * 30), r0)
            r1 = rise(t_end_in + 0.15)
            blit(cv, end_handle.rgb, end_handle.a, (W - end_handle.w) // 2, int(ey + end_label.h + 18 + (1 - r1) * 30), r1)
            yy2 = ey + end_label.h + 18 + end_handle.h + 24
            for j, s in enumerate(end_lines):
                r2 = rise(t_end_in + 0.35 + 0.1 * j)
                blit(cv, s.rgb, s.a, (W - s.w) // 2, int(yy2 + (1 - r2) * 24), r2)
                yy2 += s.h + 6
            fo = 1 - min(max((t - (T_TOTAL - 0.35)) / 0.30, 0), 1)
            if fo < 1:
                cv *= fo

    BUF = np.zeros((H, W, 3), np.float32)      # reused every frame: the box runs near its commit limit, so no per-frame 24 MB allocations
    ACC = np.zeros((H, W, 3), np.float32)
    OUT8 = np.zeros((H, W, 3), np.uint8)

    def render(n):
        t = n * DT
        BUF.fill(0)
        moving = t_tr < t < t_slide_end + 0.2 and abs(slide_dx(t - DT) - slide_dx(t)) > 6
        if moving:
            S = int(min(max(math.ceil(abs(slide_dx(t - DT) - slide_dx(t)) / 14), 2), 12))
            ACC.fill(0)
            for k in range(S):
                tk = t + ((k + 0.5) / S - 0.5) * 0.8 * DT
                BUF.fill(0)
                draw(tk, BUF)
                np.add(ACC, BUF, out=ACC)
            np.divide(ACC, S, out=ACC)
            return ACC
        draw(t, BUF)
        return BUF

    ff = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", f"{FPSN}/{FPSD}", "-i", "-",
          "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f32,
          "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
          "-c:v", "libx264", "-preset", "veryfast", "-threads", "2", "-crf", "14", "-r", f"{FPSN}/{FPSD}", "-colorspace", "bt709", "-color_primaries", "bt709",
          "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", f"{T_TOTAL:.4f}", out_mp4]
    enc = subprocess.Popen(ff, stdin=subprocess.PIPE)
    for n in range(NFR):
        for _try in range(900):                # other apps may hold the whole commit limit for a moment: wait and redo THIS frame
            try:
                fr = render(n)
                break
            except MemoryError:
                time.sleep(1.0)
        else:
            print("OUT OF MEMORY at frame", n); sys.exit(5)
        fr += 0.5
        np.clip(fr, 0, 255, out=fr)
        OUT8[:] = fr
        enc.stdin.write(OUT8.data)
        if n % 300 == 0:
            print(f"frame {n}/{NFR}", flush=True)
    enc.stdin.close()
    if enc.wait() != 0:
        print("ENCODE FAILED"); sys.exit(4)
    os.remove(f32)
    rep["output"] = out_mp4
    json.dump(rep, open(os.path.join(out_dir, "ba-report.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("built", out_mp4, f"{T_TOTAL:.2f}s", NFR, "frames")
    if "--no-copy" not in flags:
        os.makedirs(EXPORTS, exist_ok=True)
        dst = os.path.join(EXPORTS, f"{job}.review-ba.mp4")
        shutil.copyfile(out_mp4, dst)
        print("copy", dst)


if __name__ == "__main__":
    main()
