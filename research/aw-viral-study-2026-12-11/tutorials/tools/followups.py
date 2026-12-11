import json,sys,datetime as dt
name=sys.argv[1]; k=int(sys.argv[2]); nx=int(sys.argv[3])
R=[r for r in json.load(open(f'api/up_{name}.json',encoding='utf8')) if 0<r['sec']<=180]
R.sort(key=lambda r:r['date'])
M=[r for r in R if r['date'][:10]<='2026-12-04']
for h in sorted(sorted(M,key=lambda r:-r['views'])[:k],key=lambda r:r['date']):
    i=R.index(h); print(f"\nHIT {h['date'][:10]} {h['sec']}s {h['views']:,} {h['title'][:80]}")
    for r in R[i+1:i+1+nx]: print(f"   {r['date'][:10]} {r['sec']}s {r['views']:,} {r['title'][:80]}")
