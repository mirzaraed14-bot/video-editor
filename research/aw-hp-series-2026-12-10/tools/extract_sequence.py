"""extract_sequence.py (v7, round 2): print each beat's words from the word-level transcripts, then the same line with the few
corrections that the outlets' own burned-in captions prove. Nothing is typed free-hand: every correction is (heard -> caption).
G = Pubity P_ScBaeAcWo (Rupert Grint). A = ET On Set FT4jGlAESi0 (Alastair Stout; the trio). A word is kept when it starts in [in-0.02, out]."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
def load(p, off):
    return [(w['w'], w['start'] + off, w['end'] + off) for w in json.load(open(p, encoding='utf-8'))['words'] if w.get('start') is not None]
MODELS = ('medium.en', 'small.en', 'medium')
G = {m: load(f'asr/P_Sc_full.wav.{m}.words.json', 0) for m in MODELS}
A = {m: load(f'asr/FT4_51.8-73.2.wav.{m}.words.json', 51.8) for m in MODELS}
# The aligner puts the "it." of "fun doing it." at 70.06, inside silence (69.74-70.04 is at the -43 dB room floor). The sound is at
# 69.50-69.70 (20 ms energy read, 11 Dec), so the word is moved back to where it is said.
A = {m: [(w, 69.55, 69.70) if w.strip('.,').lower() == 'it' and 69.6 < s < 70.13 else (w, s, e) for w, s, e in ws] for m, ws in A.items()}
# The same read puts the gap between "exactly," and "but" at 11.66-11.70; the aligner has "but" at 11.58, so it is moved to 11.72.
G = {m: [(w, 11.72, e) if w.lower() in ('but', 'it') and 11.5 < s < 11.66 else (w, s, e) for w, s, e in ws] for m, ws in G.items()}
def span(ws, a, b): return ' '.join(w[0] for w in ws if a - 0.02 <= w[1] <= b)
# beat, who, source, in, out, [(heard in medium.en, what the outlet's caption shows)]
BEATS = [
 ('1', 'Pubity interviewer, then Rupert Grint ("Yes.")', G, 6.14, 8.80, []),
 ('2', 'Pubity interviewer', G, 8.80, 10.50, []),
 ('3', 'Rupert Grint', G, 10.50, 11.68, []),
 ('4', 'Alastair Stout', A, 58.36, 69.90, [("you're one Weasley", "you're Ron Weasley")]),
 ('5', 'Rupert Grint', G, 27.35, 30.00, []),
 ("6", "ET interviewer, then the three kids", A, 70.04, 73.34, [("Yeah!", "Yeah! Absolutely.")]),
 ('3-long', 'Rupert Grint (the whole answer)', G, 10.50, 15.85, [('band.', 'baton, just giving words of support.')]),
 ('ET-Grint', 'Rupert Grint to ET', A, 51.9, 58.30, [("who's playing around", "who's playing Ron,")]),
]
for n, who, src, a, b, fix in BEATS:
    print(f'## {n} | {who} | {a:.2f}-{b:.2f} | {b - a:.2f} s')
    for m in MODELS: print(f'   heard {m:10s} "{span(src[m], a, b)}"')
    t = span(src['medium.en'], a, b)
    for x, y in fix:
        assert x in t, (n, x, t); t = t.replace(x, y)
    print(f'   FINAL{" (corrected from the caption: " + "; ".join(f"{x} -> {y}" for x, y in fix) + ")" if fix else ""} "{t}"')
