import pickle,re,sys
L=pickle.load(open('research/aw-next-three-2026-12-11/tscan.pkl','rb'))
fp,tp=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 60
seen=set();c=0
for f,a,b,t in L:
    if re.search(fp,f,re.I) and re.search(tp,t,re.I):
        k=re.sub('[^a-z]','',t.lower())[:60]
        if k in seen: continue
        seen.add(k); c+=1
        if c<=n:
            print(f"{'/'.join(f.split('/')[-4:])} @{a if a is not None else '-'} :: {t[:260]}")
print('total',c)
