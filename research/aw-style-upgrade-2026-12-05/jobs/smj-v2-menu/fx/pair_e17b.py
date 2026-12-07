import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
ref = os.path.join(X.ROOT, 'research', 'aw-style-upgrade-2026-12-05', 'refs', 'yt', 'Pfxp6mysc90.mkv')
X.fxh.pair((ref, 48.65, 50.65), os.path.join(X.OUT, 'E17b_light_leak_capped_20.90-22.90.mp4'), os.path.join(X.OUT, 'E17b_light_leak_capped_PAIR.mp4'),
           'BOLT MOTIVATION  21.9M  (YouTube Short, 49.5 s)', 'OURS (white-out capped 0.40): archive -> Speed, 21.88')
print('ok')
