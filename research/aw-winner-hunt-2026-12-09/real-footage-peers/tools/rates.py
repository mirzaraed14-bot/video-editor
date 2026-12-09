# Per-channel 500K+ rates from work/api/up_*.json: all Shorts since 25 Oct, and MATURE ones (posted <= cutoff, so >= 7 days old).
# Usage: python -I -X utf8 rates.py <dir> <cutoff YYYY-MM-DD>
import json, glob, os, re, sys
d, cut = sys.argv[1], sys.argv[2]
TOP = r'michael jackson|\bMJ\b|neverland|ishowspeed|\bspeed\b|harry potter|hogwarts|snape|rickman|radcliffe|emma watson|grint|draco|felton|dumbledore|hermione|voldemort|hagrid|gta ?6|gta ?vi\b|#harrypotter|#gta6|#ishowspeed'
print('%-22s %9s %9s %9s %9s' % ('channel', 'all', 'mature', 'rate', 'topic-mat'))
out = []
for f in sorted(glob.glob(os.path.join(d, 'up_*.json'))):
    j = json.load(open(f, encoding='utf-8'))
    sh = [r for r in j['uploads'] if 0 < r['sec'] <= 180]
    mat = [r for r in sh if r['pub'] <= cut]
    tm = [r for r in mat if re.search(TOP, r['title'], re.I)]
    h = lambda L: sum(r['views'] >= 500000 for r in L)
    rate = h(mat) / len(mat) if mat else 0
    out.append((rate, j['channel'], '%d/%d' % (h(sh), len(sh)), '%d/%d' % (h(mat), len(mat)), '%d/%d' % (h(tm), len(tm)), j['complete']))
for r in sorted(out, reverse=True):
    print('%-22s %9s %9s %8.0f%% %9s %s' % (r[1][:22], r[2], r[3], 100 * r[0], r[4], '' if r[5] else '(list cut short)'))
