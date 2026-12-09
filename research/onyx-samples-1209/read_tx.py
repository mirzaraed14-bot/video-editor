# print a words.json as timed lines: python -I read_tx.py <words.json> [from_s] [to_s]
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
a=float(sys.argv[2]) if len(sys.argv)>2 else 0; b=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
cl=d['clips'] if isinstance(d,dict) and 'clips' in d else [d]
for c in cl:
    ws=c.get('words',[])
    k=[x for x in ws[0].keys()] if ws else []
    key='word' if 'word' in k else ('text' if 'text' in k else k[0])
    line=[];t0=None
    for w in ws:
        s=w.get('start');
        if s is None: s=t0 or 0
        if s<a or s>b: continue
        if t0 is None: t0=s
        line.append(str(w[key]).strip())
        if line[-1].endswith(('.','?','!')) or len(line)>22:
            m,ss=divmod(t0,60); print(f"{int(m):3d}:{ss:05.2f} {' '.join(line)}"); line=[];t0=None
    if line: m,ss=divmod(t0,60); print(f"{int(m):3d}:{ss:05.2f} {' '.join(line)}")
