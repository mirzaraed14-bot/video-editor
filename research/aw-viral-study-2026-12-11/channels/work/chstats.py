# whole-channel counts from the API lists (no watching): rates, months, days, length, title traits, gaps. Window 5 Oct-4 Dec.
import json,re,collections,statistics as st,sys
sys.stdout.reconfigure(encoding='utf8')
A='research/aw-viral-study-2026-12-11/channels/work/api/up_%s.json'
C=dict(ILB='UCr9yohIF9x1mAv7apTYtuyw',Nexxo='UCY-2QRPXfHfcDDugOUr7A8Q',HallOfGame='UCp97k_gFlQn9EZHenRNYOqw',Peakz='UC5QESDRf1F0v1Ig8KHpCVCQ',dns='UCLottc09gyZHxaEsyuM6EIg',Bolt='UCy2vByAZhHucf8wV1Lr8hKw',superterr='UCSi-z9EErLA-MCq9nn0DRsQ',MusicMedia='UCWQrSQ0wJ3oZshXsZcl_Srg',FilmCafe='UCYIFe9uo0Sh-EF7JaTsoDVA',FlairShow='UCi-G8k4nbPV0N1e-4b2WQKw',BZ='UCK5yqpxTVphUJ2PiX00CcKw')
def load(c):
    d=json.load(open(A%c,encoding='utf8'));return [x for x in next(v for v in d.values() if isinstance(v,list)) if 0<x['sec']<=180]
H=lambda x:x['views']>=5e5
f=lambda v:f"{sum(map(H,v))}/{len(v)}" if v else '-'
emo=re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF]')
for k,c in C.items():
    s=[x for x in load(c) if '2026-10-05'<=x['pub']<='2026-12-04'];allw=load(c)
    if not s: continue
    print(f"\n## {k}: 500K {f(s)}  1M {sum(x['views']>=1e6 for x in s)}/{len(s)}  median {int(st.median(x['views'] for x in s)):,}")
    print(' by half-month:',' '.join(f"{a[5:]}:{f([x for x in s if a<=x['pub']<=b])}" for a,b in [('2026-10-05','2026-10-19'),('2026-10-20','2026-11-03'),('2026-11-04','2026-11-18'),('2026-11-19','2026-12-04')]))
    by=collections.defaultdict(list)
    for x in s: by[x['pub']].append(x)
    cn=collections.Counter(len(v) for v in by.values());two=[v for v in by.values() if len(v)>=2];th=[v for v in by.values() if len(v)>=3]
    print(' posting days',len(by),'of 61; per day',dict(sorted(cn.items())),f"; 2+ days all hit {sum(all(map(H,v)) for v in two)}/{len(two)}; 3+ days all hit {sum(all(map(H,v)) for v in th)}/{len(th)}")
    # best run of consecutive Shorts all hitting, and rolling 3
    o=sorted(s,key=lambda x:(x['pub'],x['id']));run=b=0
    for x in o:
        run=run+1 if H(x) else 0;b=max(b,run)
    r3=[all(map(H,o[i:i+3])) for i in range(len(o)-2)];print(f" longest run of hits {b}; any 3 posts in a row all hit {sum(r3)}/{len(r3)}")
    L=[(0,19),(20,29),(30,39),(40,49),(50,60),(61,180)];print(' length:',' '.join(f"{a}-{b2}s {f([x for x in s if a<=x['sec']<=b2])}" for a,b2 in L if any(a<=x['sec']<=b2 for x in s)))
    T=dict(question=lambda t:'?' in t,quote=lambda t:'"' in t or '“' in t,starts_He_She_They=lambda t:bool(re.match(r'\W*(He|She|They|His|Her|Their|This)\b',t,re.I)),CAPSword=lambda t:bool(re.search(r"\b[A-Z]{4,}\b",t)),number=lambda t:bool(re.search(r'\d',t)),at_the_end=lambda t:'end' in t.lower().split(),emoji_first=lambda t:bool(emo.match(t)),emoji=lambda t:bool(emo.search(t)))
    print(' titles:',' '.join(f"{n} {f([x for x in s if g(x['title'])])} vs {f([x for x in s if not g(x['title'])])}" for n,g in T.items()))
    print(' title words median hit/miss',st.median(len(x['title'].split()) for x in s if H(x)) if any(map(H,s)) else '-',st.median(len(x['title'].split()) for x in s if not H(x)) if any(not H(x) for x in s) else '-')
    w=collections.Counter()
    for x in s:
        for q in set(re.findall(r"[A-Za-z']{4,}",x['title'].lower())): w[q]+=1
    print(' common title words:',', '.join(f"{q} {n} ({f([x for x in s if q in x['title'].lower()])})" for q,n in w.most_common(12)))
