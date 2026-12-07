"""side-by-side pairs: reference | ours (1920x1080, audio = ours). usage: python pairs.py [names...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
REF = os.path.join(X.ROOT, 'research', 'aw-style-upgrade-2026-12-05', 'refs', 'yt')
P = {
    'E14': (('_FsJJGlT4uo.mkv', 37.8, 39.9), 'E14_spotlight_pin_27.20-29.30.mp4', 'JOHNNY HARRIS  8.54M  tracked pin label (38-45 s)'),
    'E07': (('Wn5wh7kz4AA.mkv', 39.6, 43.3), 'E07_photo_alive_24.90-28.60.mp4', 'WHOLESOME WENDY  3.34M  real photo (41.3 s), LOOSE'),
    'E09': (('Wn5wh7kz4AA.mkv', 27.0, 30.6), 'E09_notifications_13.90-17.50.mp4', 'WHOLESOME WENDY  3.34M  phone receipt (26-37 s), LOOSE'),
    'E03b': (('kCD532ylVGc.mkv', 18.7, 23.6), 'E03b_redacted_row_2.40-7.30.mp4', 'CLEO ABRAM  4.35M  redacted list (19-20.5 s)'),
}
for k in (sys.argv[1:] or P):
    (rf, a, b), ours, lab = P[k]
    src = os.path.join(X.OUT, ours)
    if not os.path.exists(src):
        print('missing', src); continue
    X.fxh.pair((os.path.join(REF, rf), a, b), src, os.path.join(X.OUT, '%s_PAIR.mp4' % k), lab, 'OURS')
    print('pair', k)
