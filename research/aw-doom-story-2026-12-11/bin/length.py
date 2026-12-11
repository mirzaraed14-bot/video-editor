# sums the beats from the ASR word times (pads 0.06 s in, 0.10 s out); pass a version file: lines "tag|in|out|label"
import sys
sys.stdout.reconfigure(encoding="utf-8")
tot=0; src={}
for l in open(sys.argv[1],encoding="utf-8"):
    l=l.strip()
    if not l or l[0]=="#": continue
    tag,a,b,lab=l.split("|"); d=float(b)-float(a)+.16; tot+=d; src[tag]=src.get(tag,0)+d
    print(f"{tag:9}{d:5.1f}  {tot:5.1f}  {lab}")
print("TOTAL",round(tot,1),{k:f"{v/tot:.0%}" for k,v in src.items()})
