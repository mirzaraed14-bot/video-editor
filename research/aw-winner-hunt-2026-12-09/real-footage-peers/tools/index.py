# Build a per-video index from every saved yt_api cache file (latest read wins), then rank channels by their
# 500K+ rate on topic Shorts (MJ / Speed / Harry Potter / GTA 6) posted in the window.
# Usage: python -I -X utf8 index.py <cache_dir> <out_dir> <since YYYY-MM-DD>
import json, glob, os, re, sys, collections
cache, out, since = sys.argv[1], sys.argv[2], sys.argv[3]
idx = {}
for f in glob.glob(os.path.join(cache, '*.json')):
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    mt = os.path.getmtime(f)
    for it in (d.get('items') or []) if isinstance(d, dict) else []:
        if not isinstance(it.get('id'), str) or 'statistics' not in it or 'contentDetails' not in it:
            continue
        s = it.get('snippet')
        if not s:
            continue
        rec = dict(id=it['id'], views=int(it['statistics'].get('viewCount', 0) or 0), pub=s.get('publishedAt', '')[:10],
                   dur=it['contentDetails'].get('duration', ''), ch=s.get('channelTitle', ''), chid=s.get('channelId', ''),
                   title=s.get('title', ''), read=mt)
        if it['id'] not in idx or idx[it['id']]['read'] < mt:
            idx[it['id']] = rec
def secs(d):
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d or '')
    return (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 0
TOP = {
    'MJ': r'michael jackson|\bMJ\b|neverland|moonwalk',
    'SPEED': r'ishowspeed|\bspeed\b',
    'HP': r'harry potter|hogwarts|\bsnape\b|rickman|radcliffe|emma watson|rupert grint|\bdraco\b|tom felton|dumbledore|hermione|voldemort|maggie smith|hagrid',
    'GTA6': r'gta ?6|gta ?vi\b|grand theft auto (6|vi)',
}
rows = []
for r in idx.values():
    if r['pub'] < since or secs(r['dur']) == 0 or secs(r['dur']) > 180:
        continue
    tops = [k for k, p in TOP.items() if re.search(p, r['title'], re.I)]
    if tops:
        r['topic'] = '+'.join(tops); r['sec'] = secs(r['dur']); rows.append(r)
json.dump(rows, open(os.path.join(out, 'topic_shorts.json'), 'w', encoding='utf-8'), ensure_ascii=False)
by = collections.defaultdict(list)
for r in rows:
    by[(r['ch'], r['chid'])].append(r)
print('index', len(idx), '| topic shorts since', since, len(rows))
print('n\thits\trate\tmedian\ttopics\tchannel\tchid')
res = []
for (ch, cid), L in by.items():
    if len(L) < 4:
        continue
    h = sum(x['views'] >= 500000 for x in L); v = sorted(x['views'] for x in L)
    t = collections.Counter(x['topic'] for x in L)
    res.append((h / len(L), len(L), h, v[len(v) // 2], dict(t), ch, cid))
for r in sorted(res, key=lambda x: (-x[0], -x[1]))[:45]:
    print('%d\t%d\t%.0f%%\t%d\t%s\t%s\t%s' % (r[1], r[2], 100 * r[0], r[3], r[4], r[5], r[6]))
