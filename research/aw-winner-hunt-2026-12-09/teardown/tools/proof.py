"""Outside proof vs hit rate (teardown follow-up, 9 Dec 2026).

Primary input: work/proof_hand.tsv. It holds the outside proof LOGGED in a file before each Short, hand-sorted from
the helpers' work/proof_A.tsv + work/proof_B.tsv after reading the cited lines, in three kinds:
  moment_max        another channel's Short or clip of the same moment (moment_kind says how close)
  longform_src_max  a long-form or full interview holding it (often AW's own source)
  topic_max         the same topic, a different moment
Secondary input: work/proof_existed_17nov.tsv, an outside telling that EXISTED before the Short, as listed later in
research/aw-mj-2026-11-17/pass2/BEATS.md Table A (views read 14-17 Nov).
Joined with work/tagged_shorts.tsv (views 9 Dec, hit = 500K+, F/U, child on camera). Matured = posted before 30 Nov.
Run: python -I tools/proof.py > work/proof_tables.md
"""
import csv, os, sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(HERE, 'work')
YOUNG = '2026-11-30'
BASE, K = 0.24, 4  # shrink toward the MJ lane base, as in TEARDOWN.md


def tsv(name):
    return list(csv.DictReader(open(os.path.join(W, name), encoding='utf-8'), delimiter='\t'))


def num(x):
    s = str(x or '').replace(',', '').strip()
    return int(float(s)) if s else 0


tag = {r['id']: r for r in tsv('tagged_shorts.tsv')}
hand = {r['id']: r for r in tsv('proof_hand.tsv')}
existed = {r['id']: r for r in tsv('proof_existed_17nov.tsv')}
targets = tsv('proof_targets.tsv')
assert len(hand) == len(targets) == 88, (len(hand), len(targets))


def tier(v):
    return '10M+' if v >= 10_000_000 else '5M-10M' if v >= 5_000_000 else '1M-5M' if v >= 1_000_000 else 'under 1M'


rows = []
for t in targets:
    tg, h, ex = tag[t['id']], hand[t['id']], existed.get(t['id'])
    f = tg['first_or_followup']
    r = dict(id=t['id'], date=tg['date'], lane=tg['lane'], title=tg['title'], views=int(tg['views_9dec']),
             hit=tg['hit'] == '1', kid=tg['kid_speaks'] == '1', young=tg['date'] >= YOUNG,
             fu='F' if f == 'F' else ('U' if f.startswith('U') else '?'), h=h)
    r['fchild'] = r['fu'] == 'F' and r['kid']
    mv, lv, tv = num(h['moment_max']), num(h['longform_src_max']), num(h['topic_max'])
    r['mv'], r['lv'], r['tv'] = mv, lv, tv
    if h['matched'] != 'Y':
        cat = 'not matched to any file'
    elif h['logged_before'] == 'unclear':
        cat = 'logged the same day, order unclear'
    elif h['logged_before'] != 'Y' and not (mv or lv or tv):
        cat = 'matched, nothing logged before'
    elif not mv:
        cat = 'only long-form / source / topic logged'
    else:
        cat = 'same moment ' + tier(mv)
    r['cat'] = cat
    r['any_max'] = max(mv, lv, tv) if h['logged_before'] == 'Y' else 0
    # 17 Nov inventory (secondary)
    if ex is None:
        r['ex'] = 'not in the 17 Nov inventory'
    else:
        dv, uv = num(ex['best_outside_views']), num(ex.get('undated_views'))
        r['ex'] = ('dated ' + tier(dv)) if dv >= 1_000_000 else ('undated 1M+ only' if uv >= 1_000_000 else 'dated, under 1M')
    rows.append(r)


def cell(rs):
    n = len(rs); k = sum(r['hit'] for r in rs)
    return f'{k}/{n}' + (f' ({100 * k / n:.0f} %)' if n else '')


def shr(rs):
    n = len(rs); k = sum(r['hit'] for r in rs)
    return f'{100 * (k + K * BASE) / (n + K):.0f} %' if n else ''


CAT = ['not matched to any file', 'matched, nothing logged before', 'logged the same day, order unclear',
       'only long-form / source / topic logged', 'same moment under 1M', 'same moment 1M-5M', 'same moment 5M-10M',
       'same moment 10M+']
EXC = ['not in the 17 Nov inventory', 'undated 1M+ only', 'dated, under 1M', 'dated 1M-5M', 'dated 5M-10M', 'dated 10M+']


def table(title, key, pool, order):
    print(f'\n### {title}')
    print('| outside proof | all | first telling | follow-up | first telling + his child on camera |')
    print('|---|---|---|---|---|')
    for c in order:
        rs = [r for r in pool if r[key] == c]
        if rs:
            print(f"| {c} | {cell(rs)} | {cell([r for r in rs if r['fu'] == 'F'])} | {cell([r for r in rs if r['fu'] == 'U'])} | "
                  f"{cell([r for r in rs if r['fchild']])} |")
    for lo, lab in [(1_000_000, '1M+'), (5_000_000, '5M+'), (10_000_000, '10M+')]:
        rs = [r for r in pool if r[key].startswith(('same moment', 'dated ')) and not r[key].endswith(('under 1M',)) and
              (r['mv'] if key == 'cat' else num(existed[r['id']]['best_outside_views'])) >= lo]
        pre = 'same moment' if key == 'cat' else 'dated, any level (E/T/C),'
        print(f"| **{pre} {lab} (cumulative)** | {cell(rs)} | {cell([r for r in rs if r['fu'] == 'F'])} | "
              f"{cell([r for r in rs if r['fu'] == 'U'])} | {cell([r for r in rs if r['fchild']])} |")
    print(f"| total | {cell(pool)} | {cell([r for r in pool if r['fu'] == 'F'])} | {cell([r for r in pool if r['fu'] == 'U'])} | "
          f"{cell([r for r in pool if r['fchild']])} |")


mat = [r for r in rows if not r['young']]
print('## Coverage (88 MJ / HP / Speed Shorts of 2026)')
for lane in ('MJ', 'HP', 'Speed'):
    for lab, sel in [('Apr-Jul', lambda r: r['date'] < '2026-08-01'), ('Aug-Nov matured', lambda r: '2026-08-01' <= r['date'] < YOUNG),
                     ('young (30 Nov+)', lambda r: r['young'])]:
        rs = [r for r in rows if r['lane'] == lane and sel(r)]
        if not rs:
            continue
        c = {}
        for r in rs:
            c[r['cat']] = c.get(r['cat'], 0) + 1
        print(f"- {lane}, {lab}: {len(rs)} Shorts; matched {sum(r['h']['matched'] == 'Y' for r in rs)}. " +
              '; '.join(f'{k}: {v}' for k, v in sorted(c.items())))

for lab, lo, hi in [('Aug-Nov', '2026-08-01', YOUNG), ('Aug-Oct', '2026-08-01', '2026-11-01'), ('Nov', '2026-11-01', YOUNG)]:
    table(f'A. Proof LOGGED before the Short: MJ, matured, {lab}', 'cat', [r for r in mat if r['lane'] == 'MJ' and lo <= r['date'] < hi], CAT)

table('A-all. Same, MJ + HP + Speed, matured, Aug-Nov', 'cat', [r for r in mat if r['date'] >= '2026-08-01'], CAT)

print('\n### A-any. Any logged figure (same moment, long-form/source or topic), MJ matured Aug-Nov')
pool = [r for r in mat if r['lane'] == 'MJ' and r['date'] >= '2026-08-01']
print('| largest logged figure of any kind | all | first telling | follow-up |')
print('|---|---|---|---|')
for lo, hi, lab in [(0, 1, 'nothing logged / not matched / unclear'), (1, 1_000_000, 'under 1M'), (1_000_000, 5_000_000, '1M-5M'),
                    (5_000_000, 10**12, '5M+')]:
    rs = [r for r in pool if lo <= r['any_max'] < hi]
    print(f"| {lab} | {cell(rs)} | {cell([r for r in rs if r['fu'] == 'F'])} | {cell([r for r in rs if r['fu'] == 'U'])} |")

for lab, lo in [('Apr-16 Nov', '2026-01-01'), ('Aug-16 Nov', '2026-08-01')]:
    table(f'B. An outside telling EXISTED before (17 Nov inventory, views read 14-17 Nov): MJ posted {lab}', 'ex',
          [r for r in mat if r['lane'] == 'MJ' and lo <= r['date'] < '2026-11-17'], EXC)

print('\n### IG figures logged before the Short (matured, Aug-Nov, every lane)')
print('| posted | lane | title | hit | IG as logged |')
print('|---|---|---|---|---|')
for r in mat:
    if r['date'] >= '2026-08-01' and r['h']['ig'] and r['h']['ig'].lower() not in ('none', 'nothing'):
        print(f"| {r['date']} | {r['lane']} | {r['title'][:46]} | {'HIT' if r['hit'] else ''} | {r['h']['ig']} |")

print('\n## The pick the hub wants to lift: first telling + his child on camera, and the proof cells (MJ, matured, Aug-Nov)')
print(f'shrunk = (hits + {K * BASE:.2f}) / (n + {K}); a cell needs about 6/6 or 7/7 to reach 70 % shrunk')
print('| cell | raw | shrunk | the Shorts |')
print('|---|---|---|---|')
pool = [r for r in mat if r['lane'] == 'MJ' and r['date'] >= '2026-08-01']
same1m = lambda r: r['cat'] in ('same moment 1M-5M', 'same moment 5M-10M', 'same moment 10M+')
defs = [('first telling + child, all', lambda r: r['fchild']),
        ('first telling + child, same-moment proof 1M+ logged before', lambda r: r['fchild'] and same1m(r)),
        ('first telling + child, no same-moment 1M+ logged', lambda r: r['fchild'] and not same1m(r)),
        ('first telling + child, a dated 1M+ telling existed (17 Nov list)', lambda r: r['fchild'] and r['ex'] in EXC[3:]),
        ('any MJ, same-moment proof 1M+ logged before', same1m),
        ('any MJ, same-moment proof 5M+ logged before', lambda r: r['mv'] >= 5_000_000 and r['cat'].startswith('same')),
        ('first telling, same-moment 1M+ logged', lambda r: r['fu'] == 'F' and same1m(r)),
        ('follow-up, same-moment 1M+ logged', lambda r: r['fu'] == 'U' and same1m(r)),
        ('any MJ, a dated 1M+ telling existed (17 Nov list)', lambda r: r['ex'] in EXC[3:])]
for lab, fn in defs:
    rs = [r for r in pool if fn(r)]
    print(f"| {lab} | {cell(rs)} | {shr(rs)} | " + '; '.join(('**HIT** ' if r['hit'] else '') + r['title'][:40] for r in rs) + ' |')

print('\n## Row list, Aug-Dec (MJ / HP / Speed)')
print('| posted | lane | title | F/U | child | views 9 Dec | | logged-before category | same-moment figure (kind) | long-form / source | topic | IG | where | logged |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in rows:
    if r['date'] < '2026-08-01':
        continue
    h = r['h']
    mom = '{:,} ({})'.format(r['mv'], h['moment_kind']) if r['mv'] else ''
    lf = '{:,}'.format(r['lv']) if r['lv'] else ''
    tp = '{:,}'.format(r['tv']) if r['tv'] else ''
    flag = 'young' if r['young'] else ('HIT' if r['hit'] else '')
    kid = 'Y' if r['kid'] else ''
    print(f"| {r['date']} | {r['lane']} | {r['title'][:46]} | {r['fu']} | {kid} | {r['views']:,} | {flag} | {r['cat']} | "
          f"{mom} | {lf} | {tp} | {h['ig']} | {h['where'][:70]} | {h['log_date']} |")
