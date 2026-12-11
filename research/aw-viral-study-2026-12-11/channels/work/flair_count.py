# recounts every FlairShow number used in FLAIRSHOW.md from work/flair_all.json (views read 11 Dec 2026)
import json,sys,re,statistics as st
sys.stdout.reconfigure(encoding='utf8')
d=[r for r in json.load(open('work/flair_all.json',encoding='utf8')) if r['sec']<=180]
d.sort(key=lambda r:(r['pub'],r['id']))
H=500000
def s(n,L):
    v=[r['views'] for r in L]
    print(f"{n}: {sum(x>=H for x in v)}/{len(v)} hit, 1M+ {sum(x>=1e6 for x in v)}, median {st.median(v) if v else 0:,.0f}")
roast=lambda r: re.search(r'roast',r['title'],re.I) is not None
print('shorts',len(d),d[0]['pub'],d[-1]['pub'],'roast titles first',[r['pub'] for r in d if roast(r)][:2])
W=[r for r in d if '2026-09-01'<=r['pub']<='2026-12-04']
R=[r for r in W if roast(r)]; N=[r for r in W if not roast(r)]
s('all window',W); s('roast',R); s('non roast',N); s('Jan-Aug',[r for r in d if r['pub']<'2026-09-01'])
for lo,hi in((10,13),(14,18),(19,26),(27,60)): s(f'roast {lo}-{hi}s',[r for r in R if lo<=r['sec']<=hi])
print('--- roasts'); 
for r in [r for r in d if roast(r)]: print(r['pub'],r['id'],r['sec'],f"{r['views']:,}",r['title'],'|',r['desc'][:110].replace('\n',' '))
print('--- non-roast since Sep, top and bottom')
X=sorted([r for r in d if r['pub']>='2026-09-01' and not roast(r)],key=lambda r:-r['views'])
for r in X: print(r['pub'],r['id'],r['sec'],f"{r['views']:,}",r['title'])
