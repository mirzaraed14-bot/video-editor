import csv,glob,json,collections,sys
S={s['code']:s for s in json.load(open('work/sample.json',encoding='utf-8'))}
R={}
for f in sorted(glob.glob('tags/[A-Z].tsv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig'),delimiter='\t',quoting=csv.QUOTE_NONE):
        c=r['code'].strip(); assert c in S,c; r={k.split(' ')[0].strip():(v or '').strip() for k,v in r.items() if k}; r.update(S[c]); R[c]=r
for c,r in R.items():
    d=json.load(open(f'frames/{c}/cuts.json')); r['dur']=d['dur']; r['cuts10']=d['cuts_per_10s']; r['c3']=d['cuts_first3s']
    try: r['shots10']=float(r['shots'])/d['dur']*10
    except: r['shots10']=None
if __name__=='__main__':
    print(len(R)); G=['MJ-late','MJ-early','other']
    n={g:(sum(r['g']==g and r['w'] is True for r in R.values()),sum(r['g']==g and r['w'] is False for r in R.values())) for g in G}; print(n)
    cols=['first_face','first_voice','first_line','promise_3s','clear_3s','link','eras','story','turn','turn_voice','villain','who_hurt','last_voice','ending','end_mood','tears','real_child','broll','newcomer']
    for k in cols:
        print('\n'+k); vals=sorted({r[k] for r in R.values()})
        for v in vals:
            o=[]
            for g in G:
                a=sum(r['g']==g and r['w'] is True and r[k]==v for r in R.values()); b=sum(r['g']==g and r['w'] is False and r[k]==v for r in R.values())
                o.append(f"{a}/{n[g][0]} v {b}/{n[g][1]}")
            print(f"  {v:12s}",'   '.join(f"{x:16s}" for x in o))
    import statistics as st
    for k in ['dur','cuts10','shots10','voices','sources','turn_s','c3']:
        o=[]
        for g in G:
            for w in(True,False):
                x=[]
                for r in R.values():
                    if r['g']==g and r['w'] is w:
                        try: x.append(float(r[k]))
                        except: pass
                o.append(f"{g} {'W' if w else 'L'} {st.median(x):.1f} ({min(x):.0f}-{max(x):.0f},n{len(x)})")
        print(k,' | '.join(o))
