import json,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))
os.makedirs('work/yt',exist_ok=True)
ids=[x['id'] for x in d if x['date']>='2026-01' ]
def get(a):
    i,n=a; p=f'work/yt/{i}_{n}.jpg'
    if os.path.exists(p): return 1
    try:
        b=urllib.request.urlopen(f'https://i.ytimg.com/vi/{i}/hq{n}.jpg',timeout=20).read(); open(p,'wb').write(b); return 1
    except Exception as e: return 0
with ThreadPoolExecutor(4) as ex: r=list(ex.map(get,[(i,n) for i in ids for n in (1,2,3)]))
print(sum(r),len(r))
