# Verbatim sequence text from words.json spans, by script (never retyped).
# python -I seqtext.py <spec.json> [show]
# spec: {show: {"src": {alias: words.json path}, "versions": {name: [ {"beat":..., "src":alias, "spans":[[t0,t1,"SPEAKER"],...], "cuts":[[a,b],...], "note":...}, ...]}}}
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
spec=json.load(open(sys.argv[1],encoding='utf-8'))
only=sys.argv[2] if len(sys.argv)>2 else None
cache={}
def words(p):
    if p not in cache:
        d=json.load(open(p,encoding='utf-8')); cache[p]=[w for c in d['clips'] for w in c['words'] if w.get('start') is not None]
    return cache[p]
def fmt(t):
    m,s=divmod(t,60); h,m=divmod(int(m),60)
    return (f"{h}:{m:02d}:{s:05.2f}" if h else f"{int(m)}:{s:05.2f}")
for show,sv in spec.items():
    if only and show!=only: continue
    for vname,beats in sv['versions'].items():
        print(f"\n### {show} / {vname}")
        tot=0.0; held=0.0
        for b in beats:
            ws=words(sv['src'][b['src']])
            parts=[]; dur=0.0
            for t0,t1,spk in b['spans']:
                sel=[w for w in ws if w['start']>=t0-0.005 and w['end']<=t1+0.005]
                cuts=b.get('cuts',[])
                kept=[w for w in sel if not any(a-0.005<=w['start'] and w['end']<=c+0.005 for a,c in cuts)]
                txt=' '.join(w['w'] for w in kept)
                for a,c in b.get('fix',{}).items(): txt=txt.replace(a,c)
                parts.append(f"{spk}: \"{txt}\"")
                d=t1-t0-sum(min(c,t1)-max(a,t0) for a,c in cuts if c>t0 and a<t1)
                dur+=d
            tight=b.get('tighten',0.0)
            tot+=dur-tight
            spans=' + '.join(f"{fmt(t0)}-{fmt(t1)}" for t0,t1,_ in b['spans'])
            print(f"- **{b['beat']}** [{b['src']} {spans}] ({dur-tight:.1f} s)")
            for p in parts: print(f"  {p}")
            if b.get('note'): print(f"  _{b['note']}_")
        print(f"  = about {tot:.1f} s")
