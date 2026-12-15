import json, sys, subprocess, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/api')
ids = []
for f in sorted(glob.glob('s0*.json')):
    for it in json.load(open(f, encoding='utf-8')).get('items', []):
        vid = it['id'].get('videoId')
        if vid and vid not in ids: ids.append(vid)
print(len(ids), 'unique ids')
out = {}
for i in range(0, len(ids), 50):
    chunk = ','.join(ids[i:i+50])
    r = subprocess.run([sys.executable, '-I', '../../deep-research-2026-11-14/yt_api.py', 'aw-mj14', 'videos', 'part=snippet,statistics,contentDetails', 'id=' + chunk], capture_output=True, text=True, encoding='utf-8')
    for v in json.loads(r.stdout)['items']: out[v['id']] = v
json.dump(out, open('v_all.json', 'w', encoding='utf-8'))
print(len(out), 'stats')
