"""extract_sequence.py: print each beat's words straight from the word-level transcripts (never retyped).
A word is kept when its start lies inside [in-0.05, out]. Emma = MaximoTV XJOQtaR1Y8g (pieces at 0/120/240 s).
Arabella = ET F10Zl6Gp3gc, from every read we have (ET source transcript + the three clip reads, +20.9 s)."""
import json, sys
def load(path, off):
    d = json.load(open(path, encoding='utf-8'))
    return [(w['w'], w['start'] + off, w['end'] + off) for w in d['words'] if w.get('start') is not None]
emma = load('asr/XJ_s0-120.wav.words.json', 0) + load('asr/XJ_s120-240.wav.words.json', 120) + load('asr/XJ_s240-284.wav.words.json', 240)
ara = {
  'ET source (medium.en)': load('../aw-hp-newcast-2026-12-09/asr/F10Zl6Gp3gc.wav.words.json', 0),
  'clip medium.en': load('asr/F10_arabella_20.9-34.2.wav.words.json', 20.9),
  'clip medium': load('asr/F10_arabella_20.9-34.2.wav.medium.words.json', 20.9),
  'clip small.en': load('asr/F10_arabella_20.9-34.2.wav.small.en.words.json', 20.9),
}
def span(ws, a, b):
    k = [w for w in ws if a - 0.05 <= w[1] <= b]
    return ' '.join(w[0] for w in k), (k[0][1], k[-1][2]) if k else (None, None)
beats = [(1,'E',206.03,207.03),(2,'E',26.32,27.42),(3,'E',37.60,44.67),(4,'E',45.83,49.99),(5,'A',24.93,33.72),
         (6,'E',151.21,152.37),(7,'E',155.99,163.84),
         ('strict-a','E',132.23,134.83),('strict-b','E',136.03,138.32),('alt-end','E',241.53,244.25)]
md = '--md' in sys.argv
URL = {'E': 'https://www.youtube.com/watch?v=XJOQtaR1Y8g&t={}s', 'A': 'https://www.youtube.com/shorts/F10Zl6Gp3gc'}
for n, who, a, b in beats:
    if md:
        if who == 'E':
            t, _ = span(emma, a, b); print(f'| {n} | Emma Watson | {URL["E"].format(int(a))} | {a:.2f}-{b:.2f} | "{t}" |')
        else:
            t, _ = span(ara['ET source (medium.en)'], a, b); print(f'| {n} | Arabella Stanton | {URL["A"]} (at 0:{int(a):02d}) | {a:.2f}-{b:.2f} | "{t}" |')
        continue
    if who == 'E':
        t, (s, e) = span(emma, a, b); print(f'{n}\tEmma\t{a:.2f}-{b:.2f}\t(words {s:.2f}-{e:.2f})\t"{t}"')
    else:
        for name, ws in ara.items():
            t, (s, e) = span(ws, a, b); print(f'{n}\tArabella [{name}]\t{a:.2f}-{b:.2f}\t(words {s:.2f}-{e:.2f})\t"{t}"')
