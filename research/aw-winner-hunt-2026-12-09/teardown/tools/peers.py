"""PEERS: Chris Story's Michael Jackson Shorts against AW's, Sep-Nov 2026 (teardown follow-up, 9 Dec 2026).

Inputs (all read 9 Dec):
  work/peers/chrisstory_sep_dec.tsv   Chris Story uploads 31 Aug-9 Dec (playlistItems + videos, label aw-hunt-teardown)
  research/aw-theory-book-2026-12-05/tables/chrisstory.tsv   their earlier uploads (5 Dec pull), for template repeats
  work/tagged_shorts.tsv              AW's Shorts with TEARDOWN's tags (views 9 Dec)
Nothing was watched: Chris Story's story kind and template tags are read from titles only.
Run: python -I tools/peers.py > work/peers_tables.md
"""
import csv, os, re, statistics, sys
from collections import defaultdict
from datetime import date, datetime

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(HERE, 'work')
START, YOUNG = '2026-09-01', '2026-11-30'
MJ = re.compile(r'michael|jackson|\bmj\b|moonwalk', re.I)

# Chris Story MJ Shorts, Sep-Nov: (title key, story kind, template)
# kind: kindness = MJ does something kind for a fan, stranger or animal; life = a fact or scene from his own life
#       (shopping, lessons, a photo, a meeting); fan-voice = told in the first person by a fan; crossover = another star.
# template: repeat = the same title frame as one of their EARLIER MJ Shorts with a new object (Closed a Store ->
#           Closed a McDonald's); new = no earlier frame.
CS_TAG = {
    'Protected the Fan': ('kindness', 'repeat', 'Held the Fan 24 Jun; Stopped the Concert 4 Aug'),
    'Went Back to School': ('life', 'new', ''),
    'Secret Diving Lesson': ('life', 'new', ''),
    'Called Him Backstage': ('kindness', 'new', ''),
    'Remembered My Dream': ('fan-voice', 'new', ''),
    'Helped Me Save My Sister': ('fan-voice', 'new', ''),
    'Closed a McDonald': ('life', 'repeat', 'Closed a Store / Cinema / Restaurant / Gym'),
    'Secret Riding Lesson': ('life', 'repeat', 'Secret Diving Lesson 10 Sep'),
    'Replanted Every Crushed Flower': ('kindness', 'new', ''),
    'Taught Him How To Dance': ('kindness', 'new', ''),
    'Kindest Secret': ('kindness', 'new', ''),
    'Outside The Window': ('life', 'repeat', "Hotel Window 1 Jul"),
    'Saved Six Cats': ('kindness', 'repeat', 'Saved a Bug / a Boy / His Fans'),
    'Ran Onstage To Hug': ('fan-voice', 'new', ''),
    'Saved 20,000 Fans': ('kindness', 'repeat', 'Saved His Fans 21 Jul'),
    'Closed The Toy Store': ('life', 'repeat', 'Closed a Store / Cinema / Restaurant / Gym / McDonald\'s'),
    'Removed The Front Row': ('kindness', 'new', ''),
    'Favorite Fan': ('kindness', 'repeat', "Biggest Fan 30 May; Craziest Fan 15 Jun"),
    'Saved A Drowning Boy': ('kindness', 'repeat', 'Saved a Boy 4 Jun'),
    'Met The Real Queen': ('life', 'new', ''),
    'Funniest Pajama Photo': ('life', 'new', "their Diana 'Funniest Family Photo' 13 Oct"),
    'IShowSpeed Saw Michael Jackson Again': ('crossover', 'new', ''),
}
FAMILY = re.compile(r"\b(mother|mom|father|dad|daddy|son|daughter|kids|children|sister|brother|siblings|family|wife|"
                    r"paris|prince|blanket|katherine|joe|janet|la ?toya|jermaine|lisa marie)\b", re.I)
SAD = set('💔😢😭')


def feats(title):
    words = re.findall(r"[A-Za-z’'\*]+", title)
    caps = [w for w in words if len(w) >= 3 and w.isupper() and w not in ('MJ',)]
    return dict(
        why=bool(re.match(r'\s*(why|how|what)\b', title, re.I)),
        caps=bool(caps),
        family=bool(FAMILY.search(title)),
        first_person=bool(re.search(r"\b(I|Me|My)\b", title)),
        sad=any(c in SAD for c in title),
        q=title.strip().endswith(('?', '?!')) or '?!' in title,
    )


def rd(path):
    L = open(path, encoding='utf-8').read().splitlines()
    if L[0].startswith('#'):
        L = L[1:]
    return list(csv.DictReader(L, delimiter='\t'))


cs_all = rd(os.path.join(W, 'peers', 'chrisstory_sep_dec.tsv'))
cs = []
for r in cs_all:
    d = r['pub'][:10]
    r['date'] = d
    r['views'] = int(r['views']); r['sec'] = int(r['sec'])
    r['mj'] = bool(MJ.search(r['title']))
    if r['mj'] and START <= d < YOUNG:
        key = [k for k in CS_TAG if k.lower() in r['title'].lower()]
        assert len(key) == 1, (r['title'], key)
        r['kind'], r['tmpl'], r['tmpl_note'] = CS_TAG[key[0]]
        r.update(feats(r['title']))
        cs.append(r)
assert len(cs) == len(CS_TAG), (len(cs), len(CS_TAG))

aw_all = rd(os.path.join(W, 'tagged_shorts.tsv'))
aw = []
for r in aw_all:
    r['views'] = int(r['views_9dec']); r['sec'] = int(r['sec'])
    if r['lane'] == 'MJ' and START <= r['date'] < YOUNG:
        f = r['first_or_followup']
        r['fu'] = 'F' if f == 'F' else ('U' if f.startswith('U') else '?')
        r.update(feats(r['title']))
        aw.append(r)


def rate(rs, thr):
    k = sum(r['views'] >= thr for r in rs)
    return f'{k}/{len(rs)}' + (f' ({100 * k / len(rs):.0f} %)' if rs else '')


def row(label, rs):
    med = f"{statistics.median(r['views'] for r in rs):,.0f}" if rs else ''
    return f"| {label} | {len(rs)} | {rate(rs, 500_000)} | {rate(rs, 1_000_000)} | {med} |"


H = '| group | n | 500K+ | 1M+ | median views |\n|---|---|---|---|---|'
print('# PEERS tables (views read 9 Dec; Shorts posted 1 Sep-29 Nov; MJ = title matches michael|jackson|mj|moonwalk)\n')
print('## 1. Hit rates, same threshold, same window\n' + H)
for lab, a, b in [('Sep', '2026-09-01', '2026-10-01'), ('Oct', '2026-10-01', '2026-11-01'), ('Nov (to 29th)', '2026-11-01', YOUNG),
                  ('Sep-Nov', START, YOUNG)]:
    print(row(f'Chris Story, {lab}', [r for r in cs if a <= r['date'] < b]))
    print(row(f'AW, {lab}', [r for r in aw if a <= r['date'] < b]))

print('\n## 2. Chris Story by story kind and template (title reading only)\n' + H)
for k in ('kindness', 'life', 'fan-voice', 'crossover'):
    print(row(f'kind: {k}', [r for r in cs if r['kind'] == k]))
for t in ('repeat', 'new'):
    print(row(f'template: {t}', [r for r in cs if r['tmpl'] == t]))

print('\n## 3. AW by TEARDOWN tags, same window\n' + H)
for lab, fn in [('first telling', lambda r: r['fu'] == 'F'), ('follow-up of an earlier AW Short', lambda r: r['fu'] == 'U'),
                ('his child speaks on camera', lambda r: r['kid_speaks'] == '1'),
                ('first telling + child', lambda r: r['fu'] == 'F' and r['kid_speaks'] == '1')]:
    print(row(lab, [r for r in aw if fn(r)]))

print('\n## 4. Length\n| channel | n | median s | min-max s | 500K+ at <= 25 s | 500K+ at 26-35 s | 500K+ at > 35 s |\n|---|---|---|---|---|---|---|')
for lab, rs in [('Chris Story', cs), ('AW', aw)]:
    s = [r['sec'] for r in rs]
    b = lambda lo, hi: rate([r for r in rs if lo <= r['sec'] <= hi], 500_000)
    print(f"| {lab} | {len(rs)} | {statistics.median(s):.0f} | {min(s)}-{max(s)} | {b(0, 25)} | {b(26, 35)} | {b(36, 999)} |")

print('\n## 5. Title style (computed from the title text)\n| feature | Chris Story: share | Chris Story 500K+ with / without | AW: share | AW 500K+ with / without |\n|---|---|---|---|---|')
for f, lab in [('family', 'names a family member (mother, son, daughter, Paris...)'), ('sad', 'sad emoji (💔 😢 😭)'),
               ('caps', 'an ALL-CAPS word'), ('why', "starts 'Why / How / What'"), ('first_person', "first person (I / Me / My)"),
               ('q', 'a question mark')]:
    def part(rs):
        w = [r for r in rs if r[f]]; wo = [r for r in rs if not r[f]]
        return f"{len(w)}/{len(rs)}", f"{rate(w, 500_000)} / {rate(wo, 500_000)}"
    a1, a2 = part(cs); b1, b2 = part(aw)
    print(f'| {lab} | {a1} | {a2} | {b1} | {b2} |')

print('\n## 6. Cadence\n| channel | uploads, all topics | MJ Shorts | MJ share | median days between MJ Shorts |\n|---|---|---|---|---|')
for lab, allr, rs, dkey in [('Chris Story', [r for r in cs_all if START <= r['pub'][:10] < YOUNG], cs, 'date'),
                            ('AW', [r for r in aw_all if START <= r['date'] < YOUNG], aw, 'date')]:
    ds = sorted(date.fromisoformat(r[dkey]) for r in rs)
    gaps = [(b - a).days for a, b in zip(ds, ds[1:])]
    print(f'| {lab} | {len(allr)} | {len(rs)} | {100 * len(rs) / len(allr):.0f} % | {statistics.median(gaps):.1f} |')

print('\n## 7. Week by week (ISO weeks; views 9 Dec; **bold** = 500K+)\n| week of | Chris Story MJ Shorts | AW MJ Shorts |\n|---|---|---|')
wk = defaultdict(lambda: ([], []))
for i, rs in enumerate((cs, aw)):
    for r in rs:
        d = date.fromisoformat(r['date']); y, w_, _ = d.isocalendar()
        wk[(y, w_)][i].append(r)
fmt = lambda r: (f"**{r['title'][:44]} {r['views'] / 1e6:.2f}M**" if r['views'] >= 500_000 else f"{r['title'][:44]} {r['views'] / 1e3:.0f}K")
for (y, w_) in sorted(wk):
    monday = date.fromisocalendar(y, w_, 1)
    a, b = wk[(y, w_)]
    print(f"| {monday:%d %b} | {'; '.join(fmt(r) for r in sorted(a, key=lambda r: r['date'])) or '-'} | "
          f"{'; '.join(fmt(r) for r in sorted(b, key=lambda r: r['date'])) or '-'} |")

print('\n## 8. Chris Story MJ rows\n| posted | s | views 9 Dec | kind | template | title | earlier frame |\n|---|---|---|---|---|---|---|')
for r in cs:
    print(f"| {r['date']} | {r['sec']} | {r['views']:,} | {r['kind']} | {r['tmpl']} | {r['title']} | {r['tmpl_note']} |")

print('\n## 9. Chris Story non-MJ Shorts, same window (is it the channel or the topic?)\n' + H)
non = [r for r in cs_all if START <= r['pub'][:10] < YOUNG and not MJ.search(r['title'])]
for lab, a, b in [('Sep', '2026-09-01', '2026-10-01'), ('Oct', '2026-10-01', '2026-11-01'), ('Nov', '2026-11-01', YOUNG), ('Sep-Nov', START, YOUNG)]:
    print(row(f'non-MJ, {lab}', [r for r in non if a <= r['pub'][:10] < b]))
dec = [r for r in cs_all if r['pub'][:10] >= '2026-12-01']
print(f"\nDec (young): {len(dec)} uploads, 0 MJ; descriptions: "
      f"{sum('3D animation' in r['desc'] for r in dec)} of {len(dec)} say 'Original 3D animation made in Blender'. "
      f"Sep-Nov descriptions saying it: {sum('3D animation' in r['desc'] for r in cs_all if r['pub'][:10] < '2026-12-01')}.")

# --- added after advisor call 1: does the MJ lift come from the one-act frame or from the subject? ---
FAMOUS = re.compile(r"ronaldo|diana|speed|beckham|messi|kanye|dicaprio|shrek", re.I)
print('\n## 10. Chris Story by subject, same window (every title in the window reads as one act or one scene)\n' + H)
print(row('MJ named', cs))
print(row('another famous name (Ronaldo, Diana, Speed, Beckham, Messi, Kanye, DiCaprio, Shrek\'s voice actor)',
          [r for r in non if FAMOUS.search(r['title'])]))
print(row('no famous name', [r for r in non if not FAMOUS.search(r['title'])]))
for nm in ('ronaldo', 'diana', 'speed'):
    print(row(f'  of which {nm}', [r for r in non if re.search(nm, r['title'], re.I)]))
print('\n## 11. Hand counts used in PEERS.md, computed\n' + H)
warm = lambda r: any(c in r['title'] for c in '🥹💖😄')
print(row('AW Sep-Nov, warm emoji (🥹 💖 😄)', [r for r in aw if warm(r)]))
print(row('AW Sep-Nov, no warm emoji', [r for r in aw if not warm(r)]))
print(row('Chris Story template repeats, Sep-Oct', [r for r in cs if r['tmpl'] == 'repeat' and r['date'] < '2026-11-01']))
print(row('Chris Story template repeats, Nov', [r for r in cs if r['tmpl'] == 'repeat' and r['date'] >= '2026-11-01']))
print(f"\nYoungest MJ Short in the window: Chris Story {max(r['date'] for r in cs)}, AW {max(r['date'] for r in aw)}.")
