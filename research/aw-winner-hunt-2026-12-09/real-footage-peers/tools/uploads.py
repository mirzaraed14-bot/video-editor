# Full upload list of each channel since a date, via the free endpoints only (channels, playlistItems, videos: 1 unit each).
# Usage (repo root): python -I -X utf8 uploads.py <since YYYY-MM-DD> <maxpages> <chid> [<chid> ...]
# Writes work/api/up_<chid>.json = list of {id, pub, sec, views, title} for every upload since <since>.
import json, os, re, subprocess, sys
API = ['python', '-I', 'research/deep-research-2026-11-14/yt_api.py', 'aw-hunt-hp-speed']
OUT = 'research/aw-winner-hunt-2026-12-09/real-footage-peers/work/api'
since, maxpages, chids = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
units = 0
def call(endpoint, **kw):
    global units
    p = subprocess.run(API + [endpoint] + ['%s=%s' % kv for kv in kw.items()], capture_output=True, text=True, encoding='utf-8')
    if p.returncode != 0:
        sys.stderr.write(p.stderr); sys.exit('API stop: %s' % endpoint)
    if '(0 units)' not in p.stderr:
        units += 1
    return json.loads(p.stdout)
def secs(d):
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d or '')
    return (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 0
ch = call('channels', part='contentDetails,snippet,statistics', id=','.join(chids))
for c in ch.get('items', []):
    up = c['contentDetails']['relatedPlaylists']['uploads']; ids = []; token = None
    for _ in range(maxpages):
        kw = dict(part='contentDetails', playlistId=up, maxResults=50)
        if token: kw['pageToken'] = token
        pl = call('playlistItems', **kw)
        items = pl.get('items', [])
        ids += [(i['contentDetails']['videoId'], i['contentDetails'].get('videoPublishedAt', '')[:10]) for i in items]
        token = pl.get('nextPageToken')
        if not token or (items and min(i['contentDetails'].get('videoPublishedAt', '9') for i in items)[:10] < since):
            break
    keep = [v for v, p in ids if p >= since]
    rows = []
    for k in range(0, len(keep), 50):
        vd = call('videos', part='snippet,statistics,contentDetails', id=','.join(keep[k:k + 50]))
        for it in vd.get('items', []):
            rows.append(dict(id=it['id'], pub=it['snippet']['publishedAt'][:10], sec=secs(it['contentDetails'].get('duration')),
                             views=int(it['statistics'].get('viewCount', 0) or 0), title=it['snippet']['title']))
    reached = (not ids) or min(p for v, p in ids) < since
    json.dump(dict(channel=c['snippet']['title'], chid=c['id'], subs=c['statistics'].get('subscriberCount'),
                   since=since, complete=reached, uploads=rows), open(os.path.join(OUT, 'up_%s.json' % c['id']), 'w', encoding='utf-8'), ensure_ascii=False)
    sh = [r for r in rows if 0 < r['sec'] <= 180]
    print('%-24s uploads %3d shorts %3d hits %3d complete=%s' % (c['snippet']['title'][:24], len(rows), len(sh), sum(r['views'] >= 500000 for r in sh), reached))
print('units', units)
