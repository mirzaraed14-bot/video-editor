import random,statistics as st
from count import R
random.seed(7)
X=[r for r in R.values() if r['g'] in('MJ-late','MJ-early','other')]
F={}
for k in ['first_face','first_voice','first_line','promise_3s','eras','story','turn','turn_voice','villain','who_hurt','last_voice','ending','end_mood','tears','real_child','broll','newcomer']:
    for v in sorted({r[k] for r in X}): F[f'{k}={v}']=lambda r,k=k,v=v:r[k]==v
num=lambda r,k:float(r[k])
F['voices>=4']=lambda r:num(r,'voices')>=4
F['voices<=2']=lambda r:num(r,'voices')<=2
F['sources>=4']=lambda r:num(r,'sources')>=4
F['dur>=33']=lambda r:r['dur']>=33
F['dur 33-38']=lambda r:33<=r['dur']<=38.6
F['cuts10>=2.5']=lambda r:r['cuts10']>=2.5
F['shots10>=6']=lambda r:r['shots10']>=6
F['cut in first 3s']=lambda r:r['c3']>=1
F['family opens or closes']=lambda r:'FAMILY' in(r['first_face'],r['first_voice'],r['last_voice'])
F['family opens AND closes']=lambda r:r['last_voice']=='FAMILY' and 'FAMILY' in(r['first_face'],r['first_voice'])
F['subject or family opens']=lambda r:r['first_face'] in('FAMILY','SUBJECT') or r['first_voice'] in('FAMILY','SUBJECT')
F['interviewer asks, family/subject answers']=lambda r:r['first_voice']=='INTERVIEWER' and r['first_face'] in('FAMILY','SUBJECT')
F['outsider speaks first']=lambda r:r['first_voice']=='OUTSIDER'
F['blame/defence story']=lambda r:r['story'] in('BLAME','DEFENCE')
E=['MJ-late','MJ-early','other']; res=[]
def stat(f,lab):
    s=0
    for g in E:
        a=[f(r) for r in X if r['g']==g and lab[r['code']]]; b=[f(r) for r in X if r['g']==g and not lab[r['code']]]
        n=len(a)+len(b); s+=sum(a)-len(a)*(sum(a)+sum(b))/n
    return s
base={r['code']:r['w'] for r in X}; perms=[]
for _ in range(2000):
    l={}
    for g in E:
        c=[r['code'] for r in X if r['g']==g]; w=[base[x] for x in c]; random.shuffle(w); l.update(zip(c,w))
    perms.append(l)
for n,f in F.items():
    if not 4<=sum(f(r) for r in X)<=len(X)-4: continue
    s=stat(f,base); p=sum(abs(stat(f,l))>=abs(s)-1e-9 for l in perms)/len(perms)
    o=[]
    for g in E:
        a=[f(r) for r in X if r['g']==g and r['w']]; b=[f(r) for r in X if r['g']==g and not r['w']]; o.append(f'{sum(a)}/{len(a)} v {sum(b)}/{len(b)}')
    res.append((p,n,s,o))
res.sort(); print(len(res),'traits tested; expected below .05 by chance:',round(len(res)*.05,1))
for p,n,s,o in res[:24]: print(f'{p:.3f} {"+" if s>0 else "-"} {n:42s}',' | '.join(o))
