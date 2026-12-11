import json,re,collections,statistics as st
U=json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))
def v(x): return int(x.get('views') or 0)
def sec(d):
    m=re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d) if isinstance(d,str) else None
    return sum(int(g or 0)*k for g,k in zip(m.groups(),(3600,60,1))) if m else float(d or 0)
Y=[x for x in U if '2026-01-01'<=x['date'][:10]<='2026-11-29' and sec(x['dur'])<=180]
mj=lambda t:bool(re.search(r"michael jackson|michael’s|\bmj\b|jaafar|murray|neverland|jackson",t,re.I))
M={}
for x in Y:
    a=M.setdefault(x['date'][:7],{'MJ':[],'oth':[]}); a['MJ' if mj(x['title']) else 'oth'].append(v(x))
f=lambda l:f"{sum(i>=5e5 for i in l)}/{len(l)} median {int(st.median(l)):,}" if l else '-'
for k in sorted(M): print(k,'MJ',f(M[k]['MJ']),'| other',f(M[k]['oth']))
print('winners',sum(v(x)>=5e5 for x in Y),'of',len(Y))
T={'starts Why':lambda t:t.startswith('Why'),'starts How/What/This':lambda t:re.match('How|What|This Is',t),'has ?':lambda t:'?' in t,
'family word':lambda t:re.search(r"\bson\b|daughter|mother|\bmom\b|father|\bdad|sister|brother|sibling|famil|kids|parents|nephew|uncle",t,re.I),
'harm word':lambda t:re.search(r"cruel|humiliat|painful|destroy|broke|bull|abus|ab\*sed|disrespect|dis respect|fraud|lying|killer|k\*ller|s\*\*cide|forced|fake|betray|accus",t,re.I)}
for nm,g in T.items():
    for lo,hi,nn in(('2026-04','2026-08','Apr-Jul'),('2026-08','2026-12','Aug-Nov')):
        P=[x for x in Y if lo<=x['date'][:7]<hi and mj(x['title'])]
        a=[x for x in P if g(x['title'])]; b=[x for x in P if not g(x['title'])]
        print(f"{nm:20s} {nn}: with {sum(v(x)>=5e5 for x in a)}/{len(a)}  without {sum(v(x)>=5e5 for x in b)}/{len(b)}")
import random
print('\n--- family named in title, all MJ Shorts ---')
fam=T['family word']; P=[x for x in Y if x['date'][:7]>='2026-04' and mj(x['title'])]
era=lambda x:'E' if x['date'][:7]<'2026-08' else 'L'
for e in 'EL':
    for w in (1,0): print(e,'W' if w else 'L','FAM:',[x['title'].replace('Michael Jackson','MJ')[:44] for x in P if era(x)==e and (v(x)>=5e5)==bool(w) and fam(x['title'])])
    print(e,'winners with no family word:',[x['title'][:44] for x in P if era(x)==e and v(x)>=5e5 and not fam(x['title'])])
def stat(lab): return sum(l and bool(fam(x['title'])) for l,x in zip(lab,P))
obs=stat([v(x)>=5e5 for x in P]); random.seed(1); hit=0; N=20000
I={e:[i for i,x in enumerate(P) if era(x)==e] for e in 'EL'}; base=[v(x)>=5e5 for x in P]
for _ in range(N):
    l=base[:]
    for e in I:
        s=[base[i] for i in I[e]]; random.shuffle(s)
        for i,q in zip(I[e],s): l[i]=q
    hit+=stat(l)>=obs
print('MJ shorts',len(P),'winners',sum(base),'with family',obs,'one-sided p',hit/N)
