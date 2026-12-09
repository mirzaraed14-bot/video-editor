# Search every saved yt_api cache read (latest read per video wins) by title regex; print the biggest Shorts.
# Usage: python -I -X utf8 grep_index.py <cache_dir> <since YYYY-MM-DD> <min_views> <title regex> [<second regex that must ALSO match>]
import json, glob, os, re, sys
cache, since, minv, pat = sys.argv[1], sys.argv[2], int(sys.argv[3]), re.compile(sys.argv[4], re.I)
pat2 = re.compile(sys.argv[5], re.I) if len(sys.argv) > 5 else None
idx = {}
for f in glob.glob(os.path.join(cache, '*.json')):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    mt = os.path.getmtime(f)
    for it in (d.get('items') or []) if isinstance(d, dict) else []:
        s = it.get('snippet'); st = it.get('statistics'); cd = it.get('contentDetails')
        if not (isinstance(it.get('id'), str) and s and st and cd): continue
        m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', cd.get('duration', '') or '')
        sec = (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 0
        rec = (int(st.get('viewCount', 0) or 0), s.get('publishedAt', '')[:10], sec, s.get('channelTitle', ''), s.get('title', ''), mt)
        if it['id'] not in idx or idx[it['id']][5] < mt: idx[it['id']] = rec
out = [(v, p, sec, ch, t, i) for i, (v, p, sec, ch, t, mt) in idx.items()
       if p >= since and v >= minv and 0 < sec <= 180 and pat.search(t) and (not pat2 or pat2.search(t))]
for v, p, sec, ch, t, i in sorted(out, reverse=True)[:60]:
    print('%10d %s %3ds %-22s %s %s' % (v, p, sec, ch[:22], i, t[:95]))
print(len(out), 'matches')
