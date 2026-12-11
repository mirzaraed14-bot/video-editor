import csv,json,random,collections
from count import R
K=json.load(open('work/open_key.json')); U={x['id']:x for x in json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))}
T={r['code']:r for r in csv.DictReader(open('tags/openings.tsv',encoding='utf-8-sig'),delimiter='\t')}
old,fresh=[],[]
for t,c in K.items():
    r=T[t]
    if c in R: old.append((c,R[c]['w'],R[c]['g'],r,R[c]['v'],R[c]['t']))
    else: x=U.get(c); fresh.append((c,int(x['views'])>=5e5 if x else None,'fresh',r,int(x['views']) if x else 0,x['title'] if x else '?'))
y=lambda L,w:(sum(a[3]['to_face']=='YES' for a in L if a[1] is w),sum(a[1] is w for a in L))
old=[a for a in old if a[0]!='S72']
print('OLD 72 re-tagged: winners %d/%d losers %d/%d'%(y(old,True)+y(old,False)))
for g in('MJ-late','MJ-early','other'): G=[a for a in old if a[2]==g]; print('  ',g,'W %d/%d L %d/%d'%(y(G,True)+y(G,False)))
print('FRESH: winners %d/%d losers %d/%d'%(y(fresh,True)+y(fresh,False)),'no uploads row:',sum(a[1] is None for a in fresh))
print('all YES:'); 
for a in sorted(old+fresh,key=lambda a:-a[4]):
    if a[3]['to_face']=='YES': print('  ','W' if a[1] else 'L',a[0],f"{a[4]:,}",a[2],a[5][:48],'|',a[3]['kind'],'|',a[3]['why'])
for k in('first_voice','first_face'):
    for v in sorted({a[3][k] for a in old+fresh}):
        f=lambda L,w:sum(a[3][k]==v for a in L if a[1] is w); print(k,v,'old W',f(old,True),'L',f(old,False),'| fresh L',f(fresh,False))
import re
mj=lambda t:bool(re.search(r"michael jackson|michael’s|\bmj\b|jaafar|murray|neverland|jackson",t,re.I))
print('fresh losers: MJ',sum(mj(a[5]) for a in fresh),'of',len(fresh)); print([a[5][:40] for a in fresh if mj(a[5])])
# stratified permutation on the 72
L=[(a[2],bool(a[1]),a[3]['to_face']=='YES') for a in old]; obs=sum(w and y for _,w,y in L); random.seed(2); h=0
for _ in range(20000):
    n=0
    for g in('MJ-late','MJ-early','other'):
        w=[a[1] for a in L if a[0]==g]; yy=[a[2] for a in L if a[0]==g]; random.shuffle(w); n+=sum(p and q for p,q in zip(w,yy))
    h+=n>=obs
print('p one-sided, 72 in era groups',h/20000)
import statistics as st
ff=lambda L,w:(sum(a[3]['to_face']=='YES' for a in L if a[1] is w and a[3]['first_face'] in('STAR','FAMILY')),sum(a[1] is w for a in L))
print('asked + star/family face: old W %d/%d L %d/%d'%(ff(old,True)+ff(old,False)))
# does to_face agree with the first tagger and with me?
for a in old:
    r=R[a[0]]; first=(r['first_voice']=='INTERVIEWER' and r['first_face'] in('FAMILY','SUBJECT'))
    if first!=(a[3]['to_face']=='YES'): print('differs',a[0],'first pass',first,'second',a[3]['to_face'],a[5][:36],'|',a[3]['why'])
