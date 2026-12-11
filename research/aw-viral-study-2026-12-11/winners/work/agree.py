import csv,collections
from count import R
M={}
L=open('tags/mine.txt',encoding='utf-8').read().split('\n'); h=L[0].split()
for l in L[1:]:
    if l.strip(): v=l.split(); M[v[0]]=dict(zip(h,v))
print(len(M))
for k in h[1:]:
    ok=[c for c in M if M[c][k]==R[c][k]]; bad=[f"{c}:{M[c][k][:6]}/{R[c][k][:6]}" for c in M if M[c][k]!=R[c][k]]
    print(f"{k:12s} {len(ok)}/{len(M)} {100*len(ok)//len(M)}%  ",' '.join(bad[:14]))
