import json,sys
sys.stdout.reconfigure(encoding='utf8')
A='research/aw-viral-study-2026-12-11/channels/work/api/up_%s.json'
C=dict(nexxo='UCY-2QRPXfHfcDDugOUr7A8Q',peakz='UC5QESDRf1F0v1Ig8KHpCVCQ',hog='UCp97k_gFlQn9EZHenRNYOqw',ilb='UCr9yohIF9x1mAv7apTYtuyw',flair='UCi-G8k4nbPV0N1e-4b2WQKw',mm='UCWQrSQ0wJ3oZshXsZcl_Srg',film='UCYIFe9uo0Sh-EF7JaTsoDVA',terr='UCSi-z9EErLA-MCq9nn0DRsQ',bolt='UCy2vByAZhHucf8wV1Lr8hKw')
for k,c in C.items():
    d=json.load(open(A%c,encoding='utf8')); r=next(v for v in d.values() if isinstance(v,list))
    s=[x for x in r if '2026-10-12'<=x['pub']<='2026-12-03' and 0<x['sec']<=180]
    s.sort(key=lambda x:-x['views'])
    h=[x for x in s if x['views']>=5e5]; m=[x for x in s if x['views']<5e5]
    nh,nm={'ilb':(7,9),'bolt':(0,14),'mm':(7,7)}.get(k,(7,7))
    print('##',k,len(h),'/',len(s))
    for x in h[:nh]: print('H',x['pub'][5:],x['id'],x['sec'],f"{x['views']/1e6:.2f}M",x['title'][:75])
    for x in m[-nm:]: print('m',x['pub'][5:],x['id'],x['sec'],f"{x['views']/1e3:.0f}K",x['title'][:75])
