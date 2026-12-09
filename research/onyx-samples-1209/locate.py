# locate a phrase in an episode words.json: python -I locate.py <words.json> "phrase words" [phrase2 ...]
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
ws=[w for c in d['clips'] for w in c['words']]
key=[k for k in ('w','word','text') if k in ws[0]][0]
norm=lambda s: re.sub(r"[^a-z0-9']","",s.lower())
toks=[norm(w[key]) for w in ws]
for ph in sys.argv[2:]:
    p=[norm(x) for x in ph.split() if norm(x)]
    hits=[i for i in range(len(toks)-len(p)+1) if toks[i:i+len(p)]==p]
    print(ph,'->',[ (round(ws[i].get('start') or 0,2)) for i in hits][:10])
