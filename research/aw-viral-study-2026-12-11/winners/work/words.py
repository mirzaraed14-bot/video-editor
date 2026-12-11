import json,sys,os
S={s['id']:s for s in json.load(open('work/sample.json',encoding='utf-8'))}; C={s['code']:s for s in S.values()}
for a in sys.argv[1:]:
    s=S.get(a) or C[a]; d='frames/'+s['code']; c=json.load(open(d+'/cuts.json'))
    print(f"\n## {s['code']} {s['id']} {s['date']} {s['v']:,} {s['t'][:60]} | {c['dur']}s {c['fps']:.0f}fps cuts {c['n_cuts']} ({c['cuts_per_10s']}/10s)")
    print(open(d+'/words.txt',encoding='utf-8').read() if os.path.exists(d+'/words.txt') else '(no sound)')
