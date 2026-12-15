"""14 Dec 2026, aw-mj14: (1) our MJ Shorts, views on 9 Dec vs now; (2) peer channels' last-30-day MJ uploads.
Free endpoints only (videos / playlistItems / channels, 1 unit each) through yt_api.py label aw-mj14. Run from this folder."""
import json, subprocess, sys, datetime, os
sys.stdout.reconfigure(encoding='utf-8')
API = '../deep-research-2026-11-14/yt_api.py'
def call(ep, **p):
    r = subprocess.run([sys.executable, '-I', API, 'aw-mj14', ep] + ['%s=%s' % kv for kv in p.items()], capture_output=True, text=True, encoding='utf-8')
    if r.returncode: raise SystemExit(r.stderr)
    return json.loads(r.stdout)
NOW = datetime.datetime(2026, 12, 14, 12, 45, tzinfo=datetime.timezone.utc)
# ---- 1. our MJ Shorts
old = json.load(open('../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json', encoding='utf-8'))
up = json.load(open('api/aw_v.json', encoding='utf-8'))['items']
mj = lambda t: 'Michael Jackson' in t or "Michael Jackson's" in t
ids = [v['id'] for v in old if mj(v['title']) and v['date'] >= '2026-08-01' and v['dur'].startswith('PT') and 'M' not in v['dur'][2:].split('S')[0] or (mj(v['title']) and v['date'] >= '2026-08-01' and v['dur'] in ('PT1M', 'PT1M5S'))]
for v in up:
    if mj(v['snippet']['title']) and v['id'] not in ids: ids.append(v['id'])
fresh = {}
for i in range(0, len(ids), 50):
    for v in call('videos', part='snippet,statistics,contentDetails', id=','.join(ids[i:i+50]))['items']: fresh[v['id']] = v
json.dump(fresh, open('api/aw_mj_now.json', 'w', encoding='utf-8'))
o9 = {v['id']: v['views'] for v in old}
rows = []
for i in ids:
    v = fresh.get(i)
    if not v: continue
    pub = datetime.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))
    rows.append((v['snippet']['publishedAt'][:10], (NOW - pub).days, o9.get(i), int(v['statistics']['viewCount']), i, v['snippet']['title']))
rows.sort(reverse=True)
with open('aw_mj_diff.tsv', 'w', encoding='utf-8') as f:
    f.write('posted\tage_days\tviews_9dec\tviews_14dec_1745pkt\tgain\tgain_pct\tid\ttitle\n')
    for r in rows:
        g = (r[3] - r[2]) if r[2] is not None else ''
        gp = ('%.0f%%' % (100.0 * g / r[2])) if r[2] else ''
        f.write('%s\t%d\t%s\t%d\t%s\t%s\t%s\t%s\n' % (r[0], r[1], r[2] if r[2] is not None else '', r[3], g, gp, r[4], r[5]))
print('our MJ Shorts:', len(rows))
# ---- 2. peers
peers = json.load(open('../aw-winner-hunt-2026-12-09/mj-family/api/peers_videos.json', encoding='utf-8'))
CH = {}
for v in peers: CH[v['snippet']['channelId']] = v['snippet']['channelTitle']
srch = json.load(open('api/v_all.json', encoding='utf-8'))
for name in ['RapKindaFire', 'LackReal', 'Soulfulpop', 'Seven Story', 'BoltMotivation', 'History Window TV', 'Celeb Shift', 'J Bollywood Timeline', 'Soul Lounge Studio', 'Yurie 29', 'MJAR']:
    for v in srch.values():
        if v['snippet']['channelTitle'].startswith(name): CH[v['snippet']['channelId']] = v['snippet']['channelTitle']; break
cut = '2026-11-14'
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
json.dump({'channels': CH, 'videos': stats}, open('api/peers_30d.json', 'w', encoding='utf-8'))
fam = ('Paris', 'Prince', 'Bigi', 'Blanket', 'Janet', 'La Toya', 'Latoya', 'Jermaine', 'Marlon', 'Jackie', 'Tito', 'Randy', 'Katherine', 'Joe ', 'brother', 'Brother', 'sister', 'Sister', 'daughter', 'Daughter', ' son', ' Son', 'kids', 'Kids', 'father', 'Father', 'dad', 'Dad', 'mother', 'Mother', 'family', 'Family', 'Jaafar', 'nephew')
with open('peers_30d.tsv', 'w', encoding='utf-8') as f:
    f.write('views\tposted\tdur\tchannel\tid\tfamily_word\ttitle\n')
    for v in sorted(stats.values(), key=lambda v: -int(v['statistics'].get('viewCount', 0))):
        t = v['snippet']['title']
        if not ('Michael' in t or 'MJ' in t or 'Jackson' in t): continue
        f.write('%s\t%s\t%s\t%s\t%s\t%s\t%s\n' % (v['statistics'].get('viewCount', 0), v['snippet']['publishedAt'][:10], v['contentDetails']['duration'], v['snippet']['channelTitle'], v['id'], 'Y' if any(w in t for w in fam) else '', t))
print('peer channels', len(CH), 'videos 30d', len(stats))
