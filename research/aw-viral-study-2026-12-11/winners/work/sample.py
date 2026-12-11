import json,random,re
T={x['id']:x for x in json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))}
now=json.load(open('work/views_1211.json'))
b=json.load(open('work/cur.json',encoding='utf-8'))
path={}
for i,l in b.items():
    z=max(l,key=lambda z:z[1])
    if z[1]>.85: path[i]=z[3]
path['Jd7STI2SpWM']='X:/Claude Projects/video-editor-client/video-editor/projects/mj-the-dad-he-never-had/sources/Jd7STI2SpWM/Jd7STI2SpWM.mp4'
json.dump({i:dict(title=T[i]['title'],date=T[i]['date'],path=p) for i,p in sorted(path.items(),key=lambda z:T[z[0]]['date'])},open('MASTERS-ON-DISK.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
def mj(t): return bool(re.search(r"Michael Jackson|MJ|Jaafar|Conrad Murray|Murray Blamed|Joe Jackson",t)) 
def sec(x):
    m=re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?',x['dur']); return int(m[1] or 0)*60+int(m[2] or 0)
S=[]
for x in T.values():
    if not '2026-01'<=x['date']<='2026-11-29' or sec(x)>90: continue
    v=int(x['views']); w=v>=500000; t=x['title']; m=mj(t) and 'Oliver Tree' not in t
    if t.startswith('Michael') or m: g='MJ-late' if x['date']>='2026-08' else 'MJ-early'
    else: g='other'
    S.append(dict(id=x['id'],g=g,w=w,v=v,date=x['date'],t=t,sec=sec(x),path=path.get(x['id'])))
import collections
print(collections.Counter((s['g'],s['w'],bool(s['path'])) for s in S))
matched={'m-SplMaOj3U','N6Hzx7hA_iU','AVvKYPOTXBw','3jkiDud8tZk','p8fIsS5PhJ4','h7ze3Ckj830','I883j8Wu1kw','1FbTxHkgqW4','eA67ZgBQfmE','j4yidTH_r9M','UYmFAdQQr40','c7mNfLVbrHM'}
use=[s for s in S if (s['w'] or (s['path'] and s['g'].startswith('MJ')) or s['id'] in matched)]
neb=dict(id='K9mWBa6bxes',g='MJ-dec',w=None,v=now['K9mWBa6bxes'],date='2026-12-08',t="Why Michael Jackson ACTUALLY Built Neverland",sec=35,path=path['K9mWBa6bxes'])
use.append(neb)
random.seed(1211); order=use[:]; random.shuffle(order)
for n,s in enumerate(order,1): s['code']=f'S{n:02d}'
order.append(dict(id='--OkHNSCjt0',g='MJ-early',w=False,v=int(T['--OkHNSCjt0']['views']),date=T['--OkHNSCjt0']['date'],t=T['--OkHNSCjt0']['title'],sec=31,path=path['--OkHNSCjt0'],code='S90'))
F='E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders/'
AP={'QUBA-89NAn4':'Paris Life.mov','YTv-6vHP3G8':'Wacko Final YT.mov','j4yidTH_r9M':'Hailie FInal Yt.mov','CtVdFw5ky_o':'skin daddy.mov','uXrHk6U1g80':'propofol.mov','kSqBcv7nifs':'../Caption Exports/conrad.mov','UYmFAdQQr40':'../Caption Exports/henry.mov','wxyMtqYeTZw':'../Caption Exports/klein.mov','ndXLV9e9p6A':'../Caption Exports/sad.mov'}
import glob
for s in order:
    if s['id'] in AP: s['apath']=F+AP[s['id']]
    if not s['path']:
        g=glob.glob('pulls/'+s['id']+'.m*'); s['path']=g[0] if g else None
json.dump(order,open('work/sample.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
print(len(order),collections.Counter((s['g'],s['w']) for s in order),'with file',sum(bool(s['path']) for s in order))
for s in sorted(order,key=lambda s:(s['g'],s['date'])): print(s['code'],s['g'],'W' if s['w'] else 'L',s['id'],s['date'],s['v'],s['t'][:50],'' if s['path'] else 'NEED PULL')
for s in S:
    if s['g']=='MJ-early' and not s['w'] and not s['path']: print('loser not on disk',s['date'],s['v'],s['t'])
