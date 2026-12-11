# slope test: views added per day between a first read at 46-115 h and a later read 20-100 h after it, at most 200 h old
import json
G=json.load(open('work/growth_api.json',encoding='utf-8')); out=[]
for i,g in G.items():
    c=g['curve']; best=None
    for a in c:
        for b in c:
            if 46<=a[0]<=118 and 20<=b[0]-a[0]<=100 and b[0]<=200:
                d=b[0]-a[0]; k=abs(d-48)+abs(a[0]-72)*.5
                if best is None or k<best[0]: best=(k,a,b)
    if best:
        _,a,b=best; out.append((c[-1][1]>=5e5,round((b[1]-a[1])/(b[0]-a[0])*24),a,b,c[-1],g['pub'][:10],g['title'][:46]))
out.sort(key=lambda x:-x[1])
for o in out: print('W' if o[0] else 'L',f"{o[1]:>8,}/day",o[2],'->',o[3],'now',o[4],o[5],o[6])
print(sum(o[0] for o in out),'winners',sum(not o[0] for o in out),'losers')
json.dump(out,open('work/growth_test.json','w'),ensure_ascii=False)
