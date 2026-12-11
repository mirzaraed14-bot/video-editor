"""(c) Rising check. PRE-REGISTERED before looking at any baseline (10 Dec 2026, ~20:55 PKT):
  candidate = a Short (<=180 s) in the pool published in the last 72 h (>= 2026-12-07T15:15Z) with >= 100,000 views;
  RISING if its views >= 3x the MEDIAN views of the same channel's previous 15 Shorts (<=180 s, published before it),
  read from the channel's Shorts-only uploads playlist (UUSH...). The candidate is < 72 h old while the baseline Shorts
  had more time, so the ratio is conservative. Baselines with < 5 prior Shorts are reported but not judged.
Usage: python rising.py fetch   (pulls playlists + stats through the API door, 1 unit each)
       python rising.py report  (prints the table from the saved JSON)"""
import csv, json, os, subprocess, sys, statistics, re

HERE = os.path.dirname(os.path.abspath(__file__))
API = os.path.join(HERE, 'api')
RIS = os.path.join(API, 'rising')
REPO = os.path.abspath(os.path.join(HERE, '../../../../..'))
DOOR = [sys.executable, '-X', 'utf8', '-I', os.path.join(REPO, 'research/deep-research-2026-11-14/yt_api.py'), 'gta6-faceless']

rows = list(csv.DictReader(open(os.path.join(API, 'pool_tagged.tsv'), encoding='utf-8'), delimiter='\t'))
cands = [r for r in rows if r['published'] >= '2026-12-07T15:15' and int(r['views']) >= 100000]


def call(args, out):
    with open(out, 'w', encoding='utf-8') as fh, open(os.path.join(API, 'calls.err'), 'a', encoding='utf-8') as err:
        rc = subprocess.call(DOOR + args, stdout=fh, stderr=err, cwd=REPO)
    if rc != 0:
        raise SystemExit(f'door exit {rc} on {args[0]}')


def dur(s):
    m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s or '')
    d, h, mi, se = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se


if sys.argv[1] == 'fetch':
    os.makedirs(RIS, exist_ok=True)
    for cid in dict.fromkeys(r['cid'] for r in cands):
        pl = os.path.join(RIS, f'pl_{cid}.json')
        st = os.path.join(RIS, f'st_{cid}.json')
        if not os.path.exists(pl) or os.path.getsize(pl) < 100:
            call(['playlistItems', 'part=contentDetails', f'playlistId=UUSH{cid[2:]}', 'maxResults=50'], pl)
        if not os.path.exists(st) or os.path.getsize(st) < 100:
            ids = [it['contentDetails']['videoId'] for it in json.load(open(pl, encoding='utf-8')).get('items', [])]
            if ids:
                call(['videos', 'part=snippet,statistics,contentDetails', 'id=' + ','.join(ids[:50])], st)
    print('fetched', len(set(r['cid'] for r in cands)), 'channels')
else:
    out = []
    for r in cands:
        st = os.path.join(RIS, f'st_{r["cid"]}.json')
        items = json.load(open(st, encoding='utf-8')).get('items', []) if os.path.exists(st) else []
        prior = sorted([it for it in items if it['snippet']['publishedAt'] < r['published'] and dur(it['contentDetails']['duration']) <= 180
                        and 'viewCount' in it['statistics']], key=lambda it: it['snippet']['publishedAt'], reverse=True)[:15]
        pv = [int(it['statistics']['viewCount']) for it in prior]
        med = statistics.median(pv) if pv else None
        ratio = (int(r['views']) / med) if med else None
        verdict = 'n/a (<5 prior)' if len(pv) < 5 else ('RISING' if ratio >= 3 else 'normal')
        out.append((r, len(pv), med, ratio, verdict))
    out.sort(key=lambda x: -(x[3] or 0))
    print('views\tpublished\tid\tchannel\tsubs\ttopic\tn_prior\tprior_median\tratio\tverdict\ttitle')
    for r, n, med, ratio, v in out:
        print(f"{r['views']}\t{r['published'][:16]}\t{r['id']}\t{r['channel']}\t{r['subs']}\t{r['topic']}\t{n}\t{med}\t"
              f"{'' if ratio is None else round(ratio, 1)}\t{v}\t{r['title'][:70]}")
