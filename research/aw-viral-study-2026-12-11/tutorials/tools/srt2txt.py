import re,sys
# srt -> [m:ss] SPEAKER: merged lines (~25 s blocks)
src,out=sys.argv[1:3]
x=open(src,encoding='utf8').read().replace('\r','')
cues=re.findall(r'(\d\d):(\d\d):(\d\d),\d+ --> .*?\n(.*?)(?=\n\n|\Z)',x,re.S)
L=[];cur=None;spk=''
for h,m,s,t in cues:
    sec=int(h)*3600+int(m)*60+int(s); t=' '.join(t.split()); mm=re.match(r'(SPEAKER_\d+): ?(.*)',t)
    new=False
    if mm: new=mm.group(1)!=spk; spk=mm.group(1); t=mm.group(2)
    if cur is None or new or sec-cur[0]>25: 
        if cur: L.append(cur)
        cur=[sec,spk,t]
    else: cur[2]+=' '+t
L.append(cur)
open(out,'w',encoding='utf8').write('\n'.join(f'[{a//60}:{a%60:02d}] {b[-2:]}: {c}' for a,b,c in L)); print(out,sum(len(c.split()) for _,_,c in L))
