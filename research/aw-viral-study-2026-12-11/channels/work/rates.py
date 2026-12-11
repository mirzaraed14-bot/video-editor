import json,glob,sys,statistics as st
rows=[]
for f in glob.glob('research/aw-viral-study-2026-12-11/channels/work/api/up_*.json'):
    d=json.load(open(f,encoding='utf8')); r=next(v for v in d.values() if isinstance(v,list))
    s=[x for x in r if 0<x['sec']<=180]
    def c(a,b):
        v=[x for x in s if a<=x['pub']<=b]; n=len(v)
        if not n: return '0'
        return f"{sum(x['views']>=5e5 for x in v)}/{n} ({100*sum(x['views']>=5e5 for x in v)//n}%) 1M {sum(x['views']>=1e6 for x in v)}/{n}"
    m=[x for x in s if '2026-10-05'<=x['pub']<='2026-12-04']
    if not m: print(d['channel'],'none');continue
    rows.append((sum(x['views']>=5e5 for x in m)/len(m),d['channel'],d['subs'],c('2026-09-01','2026-12-04'),c('2026-10-05','2026-12-04'),int(st.median(x['views'] for x in m)),st.median(x['sec'] for x in m),round(len(m)/61*7,1)))
for r in sorted(rows,reverse=True): print(*r[1:],sep=' | ')
