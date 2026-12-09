# print every word with its start-end: python -I words.py <words.json> t0 t1
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8')); a,b=float(sys.argv[2]),float(sys.argv[3])
ws=[w for c in d['clips'] for w in c['words']]
out=[];prev=None
for w in ws:
    s=w.get('start'); e=w.get('end')
    if s is None or s<a or s>b: continue
    gap=f" <{s-prev:.2f}> " if prev is not None and s-prev>0.25 else " "
    out.append(f"{gap}{w['w']}[{s:.2f}-{e:.2f}]"); prev=e
print(''.join(out))
