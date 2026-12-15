"""15 Dec 2026, aw-mj15: (1) our MJ Shorts, 14 Dec vs now; (2) peer channels' last-7-day MJ uploads.
Free endpoints only (videos / playlistItems, 1 unit each) through yt_api.py label aw-mj15. Run from this folder."""
import json, subprocess, sys, datetime
sys.stdout.reconfigure(encoding='utf-8')
API = '../deep-research-2026-11-14/yt_api.py'
def call(ep, **p):
    r = subprocess.run([sys.executable, '-I', API, 'aw-mj15', ep] + ['%s=%s' % kv for kv in p.items()], capture_output=True, text=True, encoding='utf-8')
    if r.returncode: raise SystemExit(r.stderr)
    return json.loads(r.stdout)
NOW = datetime.datetime.now(datetime.timezone.utc)
OLD = '../aw-mj-2026-12-14/'
o14 = json.load(open(OLD + 'api/aw_mj_now.json', encoding='utf-8'))
up = call('playlistItems', part='snippet,contentDetails', playlistId='UUbLhNRQjyvNTqluyjKiJ8jw', maxResults=50)
json.dump(up, open('api/aw_up_15dec.json', 'w', encoding='utf-8'))
ids = list(o14.keys())
for it in up['items']:
    vid = it['contentDetails']['videoId']
    if vid not in ids: ids.append(vid)
fresh = {}
for i in range(0, len(ids), 50):
    for v in call('videos', part='snippet,statistics,contentDetails', id=','.join(ids[i:i+50]))['items']: fresh[v['id']] = v
json.dump(fresh, open('api/aw_now_15dec.json', 'w', encoding='utf-8'))
rows = []
for i, v in fresh.items():
    t = v['snippet']['title']
    pub = datetime.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))
    a = int(o14[i]['statistics']['viewCount']) if i in o14 else None
    rows.append((v['snippet']['publishedAt'][:16], (NOW - pub).total_seconds() / 86400, a, int(v['statistics'].get('viewCount', 0)), i, v['contentDetails']['duration'], t))
rows.sort(reverse=True)
with open('aw_diff_14_15.tsv', 'w', encoding='utf-8') as f:
    f.write('posted\tage_days\tviews_14dec_1745pkt\tviews_now\tgain\tid\tdur\ttitle\n')
    for r in rows:
        g = (r[3] - r[2]) if r[2] is not None else ''
        f.write('%s\t%.1f\t%s\t%d\t%s\t%s\t%s\t%s\n' % (r[0], r[1], r[2] if r[2] is not None else '', r[3], g, r[4], r[5], r[6]))
print('ours:', len(rows), 'read at', NOW.isoformat())
# ---- 2. peers, last 7 days
CH = json.load(open(OLD + 'api/peers_30d.json', encoding='utf-8'))['channels']
cut = '2026-12-08'
vids = []
for cid, name in CH.items():
    try:
        pl = call('playlistItems', part='contentDetails', playlistId='UU' + cid[2:], maxResults=50)
    except SystemExit as e:
        print('skip', name, str(e)[:80]); continue
    for it in pl.get('items', []):
        if it['contentDetails'].get('videoPublishedAt', '') >= cut: vids.append(it['contentDetails']['videoId'])
stats = {}
for i in range(0, len(vids), 50):
    for v in call('videos', part='snippet,statistics,contentDetails', id=','.join(vids[i:i+50]))['items']: stats[v['id']] = v
json.dump({'channels': CH, 'videos': stats, 'read_utc': NOW.isoformat()}, open('api/peers_7d.json', 'w', encoding='utf-8'))
with open('peers_7d.tsv', 'w', encoding='utf-8') as f:
    f.write('views\tposted\tdur\tchannel\tid\ttitle\n')
    for v in sorted(stats.values(), key=lambda v: -int(v['statistics'].get('viewCount', 0))):
        t = v['snippet']['title']
        if not ('Michael' in t or 'MJ' in t or 'Jackson' in t): continue
        f.write('%s\t%s\t%s\t%s\t%s\t%s\n' % (v['statistics'].get('viewCount', 0), v['snippet']['publishedAt'][:16], v['contentDetails']['duration'], v['snippet']['channelTitle'], v['id'], t))
print('peer channels', len(CH), 'videos 7d', len(stats))
