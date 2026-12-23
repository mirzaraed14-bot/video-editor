"""aw-mj22 search helper: one search (100 units) + one videos call (1 unit) -> api/<tag>.json + printed table.
usage: python -I srch.py <tag> <q> [publishedAfter] [order]"""
import json, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
API = '../../deep-research-2026-11-14/yt_api.py'
def call(ep, **p):
    r = subprocess.run([sys.executable, '-I', API, 'aw-mj22', ep] + ['%s=%s' % kv for kv in p.items()], capture_output=True, text=True, encoding='utf-8')
    sys.stderr.write(r.stderr)
    if r.returncode: raise SystemExit(r.stderr)
    return json.loads(r.stdout)
tag, q = sys.argv[1], sys.argv[2]
pa = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None
order = sys.argv[4] if len(sys.argv) > 4 else 'viewCount'
p = dict(part='snippet', type='video', q=q, videoDuration='short', order=order, maxResults=50)
if pa: p['publishedAfter'] = pa
s = call('search', **p)
ids = [it['id']['videoId'] for it in s.get('items', [])]
v = call('videos', part='snippet,statistics,contentDetails', id=','.join(ids)) if ids else {'items': []}
json.dump({'params': p, 'search': s, 'videos': v}, open('api/%s.json' % tag, 'w', encoding='utf-8'))
rows = sorted(v['items'], key=lambda x: -int(x['statistics'].get('viewCount', 0)))
for x in rows[:30]:
    print('%10s  %s  %-8s %-22s %s  %s' % (x['statistics'].get('viewCount', 0), x['snippet']['publishedAt'][:10], x['contentDetails']['duration'], x['snippet']['channelTitle'][:22], x['id'], x['snippet']['title'][:90]))
