# refine_edl.py: word-level ET->goop EDL. Each ET word's own audio (+-30 ms) is correlated against goop around each
# candidate offset (+-0.45 s); best normalised score wins. Consecutive words with the same offset (+-15 ms) form a piece.
# Then ET is REASSEMBLED from goop with those pieces (edit points at the midpoint of the ET gap) and checked end to end.
import sys, json, re, numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve
R = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-rdj-doomsday-2026-12-10/'
def rd(p):
    sr, x = wavfile.read(p); x = x.astype(np.float64)
    return sr, x / (np.abs(x).max() + 1e-9)
sr, et = rd(R + 'src/etF8xH7_YJg_et-doom.wav')
chunks = [(1260, 'src/rTeQVm19__4_goop-2100.wav'), (1380, 'src/rTeQVm19__4_goop-2300.wav'), (1500, 'src/rTeQVm19__4_goop-2500.wav')]
g = np.zeros(int(360 * sr) + sr)
for s0, p in chunks:
    _, x = rd(R + p); i = int((s0 - 1260) * sr); g[i:i + len(x)] = x
T0 = 1260.0
def load(f):
    d = json.load(open(f, encoding='utf-8'))
    if isinstance(d, dict): d = d.get('words') or [x for s in d.get('segments', []) for x in s.get('words', [])]
    return [dict(w=x['w'], s=x['start'], e=x['end']) for x in d if isinstance(x, dict) and x.get('start') is not None]
E = load(R + 'src/etF8xH7_YJg_et-doom.wav.words.json')
C = [1285.106, 1285.473, 1308.163, 1379.700, 1380.568, 1382.370, 1382.937, 1383.905, 1388.576, 1521.175, 1521.542,
     1526.847, 1536.824, 1538.493, 1538.993, 1539.594, 1539.861]
def score(a, b, off):
    w = et[int(a * sr):int(b * sr)]; w = w - w.mean(); L = len(w)
    lo = int((a + off - 0.45 - T0) * sr); hi = int((b + off + 0.45 - T0) * sr)
    seg = g[max(lo, 0):hi]
    c = fftconvolve(seg, w[::-1], 'valid')
    cs = np.concatenate([[0.0], np.cumsum(seg ** 2)]); en = np.sqrt(np.maximum(cs[L:] - cs[:-L], 1e-12))
    n = c / (en[:len(c)] * np.linalg.norm(w) + 1e-9); k = int(n.argmax())
    return float(n[k]), (max(lo, 0) + k) / sr + T0 - a
rows = []
for x in E:
    a, b = max(x['s'] - 0.03, 0), min(x['e'] + 0.03, len(et) / sr)
    if b - a < 0.12: a, b = a - 0.04, b + 0.04
    best = max((score(a, b, o) for o in C), key=lambda r: r[0])
    rows.append(dict(w=x['w'], s=x['s'], e=x['e'], sc=best[0], off=best[1]))
pieces = []
for r in rows:
    if pieces and abs(r['off'] - pieces[-1]['off']) < 0.015: pieces[-1]['ws'].append(r)
    else: pieces.append(dict(off=r['off'], ws=[r]))
# merge a single weak word into a neighbour when its own score is poor
# edit points: midpoint of the ET gap between pieces; first starts at 0, last ends at ET end
for i, p in enumerate(pieces):
    p['et_in'] = 0.0 if i == 0 else (pieces[i - 1]['ws'][-1]['e'] + p['ws'][0]['s']) / 2
for i, p in enumerate(pieces):
    p['et_out'] = len(et) / sr if i == len(pieces) - 1 else pieces[i + 1]['et_in']
fm = lambda t: f"{int(t // 60)}:{t % 60:06.3f}"
out = []
for i, p in enumerate(pieces, 1):
    gi, go = p['et_in'] + p['off'], p['et_out'] + p['off']
    ck = max(s0 for s0, _ in chunks if s0 <= gi)
    mn = min(r['sc'] for r in p['ws'])
    txt = ' '.join(r['w'] for r in p['ws'])
    out.append(dict(n=i, et_in=round(p['et_in'], 3), et_out=round(p['et_out'], 3), goop_in=round(gi, 3), goop_out=round(go, 3),
                    chunk=ck, file_in=round(gi - ck, 3), file_out=round(go - ck, 3), min_word_score=round(mn, 2), words=txt))
    print(f"{i:2d} ET {p['et_in']:6.3f}-{p['et_out']:6.3f} goop {fm(gi)}-{fm(go)} chunk {ck} file {gi-ck:7.3f}-{go-ck:7.3f} min {mn:.2f} | {txt}")
json.dump(out, open(R + 'proof/et-doom/et_edl.json', 'w'), indent=1)
# reassemble ET from goop and check
rb = np.zeros_like(et)
for p in pieces:
    a, b = int(p['et_in'] * sr), int(p['et_out'] * sr); gi = int((p['et_in'] + p['off'] - T0) * sr)
    rb[a:b] = g[gi:gi + (b - a)]
wavfile.write(R + 'proof/et-doom/rebuild.wav', sr, (rb * 32767 * 0.9).astype(np.int16))
W = int(0.25 * sr); bad = []
for i in range(0, len(et) - W, W):
    a, b = et[i:i + W], rb[i:i + W]
    if np.sqrt((a ** 2).mean()) < 0.01: continue
    cc = float(np.dot(a - a.mean(), b - b.mean()) / (np.linalg.norm(a - a.mean()) * np.linalg.norm(b - b.mean()) + 1e-9))
    if cc < 0.9: bad.append((round(i / sr, 2), round(cc, 2)))
print('rebuild length', len(rb) / sr, 'ET length', len(et) / sr, '| 0.25 s windows under 0.90:', bad)
