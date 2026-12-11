"""Generates the tables for DEMAND.md from api/pool_tagged.tsv and the saved search JSON. Prints markdown to stdout
(saved as tables.md). Every number is computed from the saved API answers; nothing typed by hand."""
import csv, json, glob, os, statistics, collections

HERE = os.path.dirname(os.path.abspath(__file__))
API = os.path.join(HERE, 'api')
rows = [r for r in csv.DictReader(open(os.path.join(API, 'pool_tagged.tsv'), encoding='utf-8'), delimiter='\t')]
for r in rows:
    r['v'] = int(r['views'])
on = [r for r in rows if r['topic'] != 'off-topic']
off = [r for r in rows if r['topic'] == 'off-topic']


def fmtn(n):
    return f'{n:,}'


def subs(r):
    return fmtn(int(r['subs'])) if r['subs'] not in ('', 'None') else 'hidden'


print('## (a) table\n')
print('| # | Views | Title | Channel | Subs | Published (UTC) | Topic | Format (source) | Link |')
print('|---|---|---|---|---|---|---|---|---|')
for i, r in enumerate(on[:40], 1):
    t = r['title'].replace('|', '/')[:80]
    print(f"| {i} | {fmtn(r['v'])} | {t} | {r['channel'].strip()} | {subs(r)} | {r['published'][:10]} | {r['topic']} | {r['fmt']} ({r['fmt_src'].split(':')[0]}) | youtu.be/{r['id']} |")

print('\n## (b) clusters, all since 30 Nov\n')


PORT = {'streamer': 'yes', 'cast-actors': 'yes', 'news-industry': 'yes', 'tga-goty': 'yes', 'patch-drama': 'yes', 'real-world': 'yes',
        'update-patch': 'yes', 'taiwan-flag-china': 'yes', 'controversy': 'yes', 'theory-story': 'partial', 'snow-winter': 'yes'}


def cluster_table(rs, label):
    by = collections.defaultdict(list)
    for r in rs:
        by[r['topic']].append(r)
    out = []
    for t, xs in by.items():
        v = sorted((x['v'] for x in xs), reverse=True)
        n500 = sum(x >= 500000 for x in v)
        n1m = sum(x >= 1000000 for x in v)
        fm = collections.Counter(x['fmt'] for x in xs if x['v'] >= 500000)
        best = max(xs, key=lambda x: x['v'])
        small = sum(1 for x in xs if x['v'] >= 500000 and x['subs'] not in ('', 'None') and int(x['subs']) < 100000)
        out.append((n500, v[0], t, len(xs), int(statistics.median(v)), n1m, fm, best, small))
    out.sort(key=lambda x: (-x[0], -x[1]))
    print(f'| Cluster ({label}) | Shorts | Median | Best (channel) | 500K+ | of them from channels <100K subs | 1M+ | Formats of the 500K+ rows | Stitch-portable |')
    print('|---|---|---|---|---|---|---|---|---|')
    for n500, best_v, t, n, med, n1m, fm, b, small in out:
        fs = ', '.join(f'{k} {c}' for k, c in fm.most_common()) or '-'
        print(f"| {t} | {n} | {fmtn(med)} | {fmtn(best_v)} ({b['channel'].strip()}) | {n500} | {small} | {n1m} | {fs} | {PORT.get(t, 'no')} |")


cluster_table(on, 'since 30 Nov')
print('\n## (b2) clusters, published since 5 Dec only\n')
cluster_table([r for r in on if r['published'] >= '2026-12-05'], 'since 5 Dec')

print('\n## per-search distribution (each search = 50 results asked in viewCount order, a sample, not a strict top 50; rows kept = <=180 s, since 30 Nov, on-topic)\n')
print('| Search | q (file) | totalResults (YouTube estimate) | kept | Median | Best | 500K+ | lowest kept row |')
print('|---|---|---|---|---|---|---|---|')
byid = {r['id']: r for r in on}
for f in sorted(glob.glob(os.path.join(API, 's[0-9][0-9]_*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    ids = [it['id']['videoId'] for it in d.get('items', [])]
    kept = [byid[i] for i in ids if i in byid]
    log = os.path.basename(f)
    v = sorted((k['v'] for k in kept), reverse=True)
    if not v:
        continue
    print(f"| {log[:3]} | {log[4:-5]} | {fmtn(d.get('pageInfo', {}).get('totalResults', 0))} | {len(v)} | {fmtn(int(statistics.median(v)))} | {fmtn(v[0])} | {sum(x >= 500000 for x in v)} | {fmtn(v[-1])} |")

print('\n## off-topic rows dropped\n')
for r in off:
    print(f"- youtu.be/{r['id']} {fmtn(r['v'])} {r['channel'].strip()}: {r['title'][:70]} ({r['note']})")

print('\n## small-channel outliers (views / subs >= 50, views >= 500K)\n')
print('| Views | Subs | x subs | Title | Channel | Topic | Format |')
print('|---|---|---|---|---|---|---|')
so = [r for r in on if r['subs'] not in ('', 'None', '0') and r['v'] >= 500000 and r['v'] / int(r['subs']) >= 50]
so.sort(key=lambda r: -r['v'] / int(r['subs']))
for r in so:
    print(f"| {fmtn(r['v'])} | {subs(r)} | {r['v'] // int(r['subs'])} | {r['title'][:70].replace('|', '/')} | {r['channel'].strip()} | {r['topic']} | {r['fmt']} |")

print('\n## lane-relevant rows 100K+ (news / drama / update / streamer / TGA / cast / real-world / taiwan)\n')
lane = ['taiwan-flag-china', 'patch-drama', 'update-patch', 'news-industry', 'real-world', 'cast-actors', 'streamer', 'tga-goty',
        'controversy', 'money-glitch', 'snow-winter', 'theory-story', 'irl-gift-family']
for t in lane:
    xs = [r for r in on if r['topic'] == t and r['v'] >= 100000]
    if not xs:
        continue
    print(f'\n**{t}**\n')
    for r in xs:
        print(f"- {fmtn(r['v'])} · {r['published'][:10]} · {r['title'][:75].replace('|', '/')} · {r['channel'].strip()} ({subs(r)} subs) · {r['fmt']} · youtu.be/{r['id']}" + (f" · {r['note']}" if r['note'] else ''))

print('\n## lane sub-cuts (title regex written AFTER seeing the rows, so descriptive, not a test; odds = (hits + 0.96) / (n + 4), hits = 500K+)\n')
import re
CUTS = [
 ('cast: actor on camera (title: laugh|reveal|typecast|reacts|warm-up|spoke|talking)', lambda r: r['topic'] == 'cast-actors' and re.search(r"laugh|reveal|typecast|reacts|warm-up|spoke|talking", r['title'].lower())),
 ('cast: trivia / text (the rest of cast-actors)', lambda r: r['topic'] == 'cast-actors' and not re.search(r"laugh|reveal|typecast|reacts|warm-up|spoke|talking", r['title'].lower())),
 ('streamer: everyone except Speed / Kai (topic streamer)', lambda r: r['topic'] == 'streamer' and not re.search(r"speed|kai", r['title'].lower())),
 ('streamer: Speed / Kai (topic streamer, title: speed|kai)', lambda r: r['topic'] == 'streamer' and re.search(r"speed|kai", r['title'].lower())),
 ('streamer: all', lambda r: r['topic'] == 'streamer'),
 ('theory-story: all', lambda r: r['topic'] == 'theory-story'),
 ('real-world: all', lambda r: r['topic'] == 'real-world'),
 ('patch-drama: all', lambda r: r['topic'] == 'patch-drama'),
 ('patch-drama: since 5 Dec', lambda r: r['topic'] == 'patch-drama' and r['published'] >= '2026-12-05'),
 ('news-industry: all', lambda r: r['topic'] == 'news-industry'),
 ('taiwan-flag-china: all', lambda r: r['topic'] == 'taiwan-flag-china'),
 ('taiwan-flag-china: without PatchedOut', lambda r: r['topic'] == 'taiwan-flag-china' and r['id'] != 'YsAQjzOXhVM'),
 ('tga-goty: all', lambda r: r['topic'] == 'tga-goty'),
 ('tga-goty: since 5 Dec', lambda r: r['topic'] == 'tga-goty' and r['published'] >= '2026-12-05'),
 ('money-glitch: all', lambda r: r['topic'] == 'money-glitch'),
 ('money-glitch: "after patch" in title', lambda r: r['topic'] == 'money-glitch' and 'patch' in r['title'].lower()),
 ('update-patch: all', lambda r: r['topic'] == 'update-patch'),
 ('update-patch: since 8 Dec', lambda r: r['topic'] == 'update-patch' and r['published'] >= '2026-12-08'),
 ('BAFTA longlist (title)', lambda r: 'bafta' in r['title'].lower()),
 ('snow-winter: all', lambda r: r['topic'] == 'snow-winter'),
]
print('| Cut | Shorts | Median | Best | 500K+ | of them from channels <100K subs | odds of 500K+ |')
print('|---|---|---|---|---|---|---|')
for name, f in CUTS:
    xs = [r for r in on if f(r)]
    v = sorted((x['v'] for x in xs), reverse=True)
    if not v:
        continue
    h = sum(x >= 500000 for x in v)
    sm = sum(1 for x in xs if x['v'] >= 500000 and x['subs'] not in ('', 'None') and int(x['subs']) < 100000)
    print(f"| {name.replace('|', '/')} | {len(v)} | {fmtn(int(statistics.median(v)))} | {fmtn(v[0])} | {h} | {sm} | {(h + 0.96) / (len(v) + 4):.2f} |")

print('\n## 500K+ split by portability\n')
c = collections.Counter(PORT.get(r['topic'], 'no') for r in on if r['v'] >= 500000)
print(f"- on-topic Shorts at 500K+: {sum(c.values())}; stitch-portable clusters: {c['yes']}; partial: {c['partial']}; not portable: {c['no']}")
print(f"- format of all on-topic 500K+ rows: " + ', '.join(f'{k} {v}' for k, v in collections.Counter(r['fmt'] for r in on if r['v'] >= 500000).most_common()))
seen = sum(1 for r in on if r['fmt_src'].startswith('seen'))
big = [r for r in on if r['v'] >= 500000]
print(f"- format source, all {len(on)} rows: seen on the cover frame {seen}; video description {sum(1 for r in on if r['fmt_src'].startswith('description'))}; inferred from channel {sum(1 for r in on if r['fmt_src'].startswith('inferred (channel)'))}; inferred from title {sum(1 for r in on if r['fmt_src'].startswith('inferred (title)') or r['fmt_src'].startswith('inferred;'))}; topic-rule default (unverified) {sum(1 for r in on if r['fmt_src'] == 'inferred (default)')}")
print(f"- format source, the {len(big)} rows at 500K+: seen {sum(1 for r in big if r['fmt_src'].startswith('seen'))}; video description {sum(1 for r in big if r['fmt_src'].startswith('description'))}; channel {sum(1 for r in big if r['fmt_src'].startswith('inferred (channel)'))}; topic-rule default (unverified) {sum(1 for r in big if r['fmt_src'] == 'inferred (default)')}, of which in stitch-portable or partial clusters: {sum(1 for r in big if r['fmt_src'] == 'inferred (default)' and PORT.get(r['topic'], 'no') != 'no')}")

print('\n## rising (rising.py report, pre-registered rule)\n')
rr = list(csv.DictReader(open(os.path.join(API, 'rising', 'rising_report.tsv'), encoding='utf-8'), delimiter='\t'))
print(f"- candidates (pool Shorts published >= 2026-12-07T15:15Z with >= 100,000 views): {len(rr)}; " + ', '.join(f'{k}: {v}' for k, v in collections.Counter(x['verdict'] for x in rr).items()))
print('\n| Ratio | Verdict | Views | Published (UTC) | Title | Channel | Subs | Prior-15 median | Topic | Portable |')
print('|---|---|---|---|---|---|---|---|---|---|')
for x in sorted(rr, key=lambda x: -float(x['ratio'])):
    print(f"| {x['ratio']}x | {x['verdict']} | {fmtn(int(x['views']))} | {x['published']} | {x['title'][:60].replace('|', '/')} | {x['channel'].strip()} | {fmtn(int(x['subs'])) if x['subs'] not in ('', 'None') else 'hidden'} | {fmtn(int(float(x['prior_median'])))} | {x['topic']} | {PORT.get(x['topic'], 'no')} |")

print('\n## PatchedOut (UChYSMEBHTcIps8Y4Mt4MknQ), GTA 6 Shorts since launch, from api/rising/st_UChYSMEBHTcIps8Y4Mt4MknQ.json\n')
d = json.load(open(os.path.join(API, 'rising', 'st_UChYSMEBHTcIps8Y4Mt4MknQ.json'), encoding='utf-8'))
g = sorted((i['snippet']['publishedAt'][:16], int(i['statistics']['viewCount']), i['snippet']['title']) for i in d['items']
           if re.search(r'gta|rockstar|nick eh', i['snippet']['title'].lower()) and i['snippet']['publishedAt'] >= '2026-11-19')
print('| Published (UTC) | Views | Title |')
print('|---|---|---|')
for t, v, ti in g:
    print(f'| {t} | {fmtn(v)} | {ti} |')
old = [v for t, v, ti in g if t < '2026-12-09T20']
print(f"\n- older than a day: {len(old)}; at 500K+: {sum(v >= 500000 for v in old)}; median {fmtn(int(statistics.median(old)))}")
