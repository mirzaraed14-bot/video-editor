import json,re,statistics as st,datetime as dt
from collections import defaultdict
U=json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf8'))
def sec(d):
    m=re.match(r'P(?:\d+D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d or ''); return sum(int(x or 0)*y for x,y in zip(m.groups(),(3600,60,1))) if m else 0
for u in U: u['s']=sec(u['dur'])
S=[u for u in U if 0<u['s']<=180 and u['date'][:10]<='2026-12-02']
print('Shorts at least 7 days old on 9 Dec:',len(S),'oldest',min(u['date'] for u in S))
def cell(x): return f"{sum(v>=5e5 for v in x)}/{len(x)} median {int(st.median(x)):,}" if x else '-'
for lo,hi in (('2026-04-01','2026-07-31'),('2026-08-01','2026-12-02')):
    P=[u for u in S if lo<=u['date'][:10]<=hi]; print('\n##',lo,hi,'all',cell([u['views'] for u in P]))
    for a,b in ((0,30),(31,40),(41,50),(51,60),(61,180)): print('  length',a,'-',b,cell([u['views'] for u in P if a<=u['s']<=b]))
    D=defaultdict(list)
    for u in P: D[u['date'][:10]].append(u['views'])
    for k in (1,2,3,4): 
        v=[x for l in D.values() if len(l)==k for x in l]
        if v: print('  days with',k,'posts:',cell(v))
    w=[]
    for u in P:
        wl=len(re.findall(r"[A-Za-z0-9'*]+",u['title'])); w.append((wl,u['views']))
    for a,b in ((1,5),(6,8),(9,20)): print('  title words',a,'-',b,cell([v for n,v in w if a<=n<=b]))
# stayed to watch: Studio figure read at least 7 days after posting, joined to 9 Dec views
R='''2026-11-03|ELECTROCUTED|74.2|78.0
2026-11-01|GANGSTER|72.9|101.2
2026-10-31|Doctor Accuses|78.1|93.0
2026-10-31|Patrick Stewart|74.0|67.9
2026-10-30|Harry Kane|66.1|73.0
2026-10-29|Still CRIES|73.1|97.9
2026-10-29|Told His Sister|74.0|82.0
2026-10-28|Derek Lunsford|65.9|84.1
2026-10-27|Couldn't Save|74.1|97.6
2026-10-26|HATED His|74.3|92.3
2026-10-25|Leave His Body|67.5|100.2
2026-10-22|Found Out|74.8|83.5
2026-10-20|Refused To See|76.2|88.2
2026-10-18|Daughter Attempted|72.9|98.9
2026-10-16|Flying Car|58.9|73.7
2026-10-14|Dad's Skin|68.5|94.0
2026-10-13|CBum|69.6|55.9
2026-10-11|Levrone|64.9|88.0
2026-10-10|Ninja|56.5|66.8
2026-10-06|Fitzwater|78.0|89.8
2026-10-04|For His Parents|67.6|88.6
2026-10-02|Kanye|67.1|81.8
2026-09-12|Know Their MOM|71.2|94.6
2026-09-05|BANNED|77.6|
2026-09-02|Winkler|63.1|63
2026-08-31|Lil Wayne|73.6|88
2026-08-27|Biles|80.7|65
2026-08-09|Dad Is|74.5|96
2026-08-07|Batalon|83.9|81
2026-08-11|Messi|74.0|100
2026-08-18|Phone Call|71.5|61
2026-08-16|A COW|83.4|78
2026-08-15|Daughter Had|78.6|81
2026-08-08|Stan Lee|73.4|85
2026-06-28|Biggest Misunderstanding|75.6|103
2026-08-02|Predicted|73.4|89'''
N=lambda s:s.replace('’',"'").lower()
T=[]
for l in R.split('\n'):
    d,k,a,b=l.split('|'); d0=dt.date.fromisoformat(d)
    c=[u for u in U if N(k) in N(u['title']) and abs((dt.date.fromisoformat(u['date'][:10])-d0).days)<=3]
    if len(c)!=1: print('NO MATCH',d,k,[x['title'] for x in c] or [(u['date'][:10],u['title']) for u in U if abs((dt.date.fromisoformat(u['date'][:10])-d0).days)<=2]); continue
    T.append((float(a),float(b) if b else None,c[0]['views'],c[0]['title'],c[0]['s']))
print('\n## stayed to watch, n',len(T))
for a,b in ((0,60),(60,70),(70,75),(75,80),(80,100)): print('  stayed',a,'-',b,'%:',cell([v for s,_,v,_,_ in T if a<=s<b]))
print('  75%+',cell([t[2] for t in T if t[0]>=75]),'| under 75',cell([t[2] for t in T if t[0]<75]))
print('  hits stayed',sorted(t[0] for t in T if t[2]>=5e5),'\n  misses stayed',sorted(t[0] for t in T if t[2]<5e5))
for a,b in ((0,80),(80,90),(90,130)): print('  average % watched',a,'-',b,cell([t[2] for t in T if t[1] and a<=t[1]<b]))
print('  hits %watched',sorted(t[1] for t in T if t[2]>=5e5 and t[1]),'misses',sorted(t[1] for t in T if t[2]<5e5 and t[1]))
def rank(x): 
    o=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x)
    for i,j in enumerate(o): r[j]=i
    return r
def rho(a,b):
    a,b=rank(a),rank(b); n=len(a); return 1-6*sum((x-y)**2 for x,y in zip(a,b))/(n*(n*n-1))
print('  rank correlation stayed vs views',round(rho([t[0] for t in T],[t[2] for t in T]),2),' %watched vs views',round(rho([t[1] for t in T if t[1]],[t[2] for t in T if t[1]]),2))
MJ=[t for t in T if 'jackson' in t[3].lower() or 'mj' in t[3].lower()]
print('\n  Michael Jackson rows only n',len(MJ))
for a,b in ((60,70),(70,75),(75,100)): print('    stayed',a,'-',b,cell([t[2] for t in MJ if a<=t[0]<b]))
print('    rank correlation stayed vs views',round(rho([t[0] for t in MJ],[t[2] for t in MJ]),2),'%watched vs views',round(rho([t[1] for t in MJ if t[1]],[t[2] for t in MJ if t[1]]),2))
for t in sorted(T,key=lambda t:-t[2]): print('   ',t[0],t[1],f"{t[2]:,}",t[3][:60])
# sensitivity: every logged row, whatever its age when read
R2=R+"""
2026-11-10|Son Saw|73.5|90.4
2026-11-09|Justin Bieber|70.7|83.2
2026-11-08|Burnt Hair|77.8|86.4
2026-11-07|Ronaldo|49.1|54.5
2026-11-05|BETRAYED|76.0|79.0
2026-11-05|Owen Hart|65.7|80.5
2026-11-04|Princess Diana|73.7|80.6"""
Q=[]
for l in R2.split('\n'):
    d,k,a,b=l.split('|'); d0=dt.date.fromisoformat(d)
    c=[u for u in U if N(k) in N(u['title']) and abs((dt.date.fromisoformat(u['date'][:10])-d0).days)<=3]
    if len(c)!=1: print('NO MATCH',d,k,[x['title'] for x in c]); continue
    Q.append((float(a),float(b) if b else None,c[0]['views'],c[0]['title']))
from math import comb
def fisher(a,b,c,d):
    n=a+b+c+d; r=a+b; k=a+c
    return sum(comb(k,x)*comb(n-k,r-x) for x in range(a,min(r,k)+1))/comb(n,r)
def two(X,t,lab):
    h=lambda Z:(sum(z[2]>=5e5 for z in Z),len(Z))
    a=h([x for x in X if x[0]>=t]); b=h([x for x in X if x[0]<t]); print(f'   {lab} stayed {t}%+ {a[0]}/{a[1]} vs under {b[0]}/{b[1]}  one-sided p {fisher(a[0],a[1]-a[0],b[0],b[1]-b[0]):.3f}')
print('\n## every logged row, n',len(Q))
for t in (60,70,75,80): two(Q,t,'all')
QM=[q for q in Q if 'jackson' in q[3].lower()]; print('   MJ n',len(QM)); two(QM,75,'MJ'); two(QM,70,'MJ')
QN=[q for q in Q if 'jackson' not in q[3].lower()]; two(QN,75,'not MJ'); two(QN,70,'not MJ 70')
print('   rank links: all',round(rho([q[0] for q in Q],[q[2] for q in Q]),2),'MJ',round(rho([q[0] for q in QM],[q[2] for q in QM]),2))
W=[q for q in Q if q[1]]
for a,b in ((0,80),(80,90),(90,130)): print('   % watched',a,'-',b,cell([q[2] for q in W if a<=q[1]<b]))
# comments and likes, last 50
A=json.load(open('../aw_last50_2026-12-11_1550PKT.json',encoding='utf8'))
A=A.get('items',A) 
P=[(int(x['statistics'].get('viewCount',0)),int(x['statistics'].get('likeCount',0)),int(x['statistics'].get('commentCount',0)),x['snippet']['title'],x['snippet']['publishedAt'][:10]) for x in A]
P=[p for p in P if p[4]<='2026-12-04']
print('\n## last-50 list, matured',len(P),P[-1][4],'to',P[0][4],'hits',sum(p[0]>=5e5 for p in P))
for nm,i in (('likes per 100 views',1),('comments per 1,000 views',2)):
    m=100 if i==1 else 1000
    h=[p[i]*m/p[0] for p in P if p[0]>=5e5]; q=[p[i]*m/p[0] for p in P if p[0]<5e5]
    print('  ',nm,'hits',[round(x,2) for x in h],'| misses median',round(st.median(q),2),'range',round(min(q),2),round(max(q),2))
