import json
T={x['id']:x for x in json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))}
b=json.load(open('work/cur.json',encoding='utf-8'))
n=h=0
for i in sorted(b,key=lambda i:T[i]['date']):
    z=max(b[i],key=lambda z:z[1]); hit=int(T[i]['views'])>=5e5
    if z[1]>0.85:
        n+=1; h+=hit; print('HIT' if hit else '   ',i,T[i]['date'],T[i]['title'][:40],z[1],z[3].split('/')[-1],z[4],T[i]['dur'])
print(n,'matched',h,'winners')
