import subprocess, sys, re, numpy as np
sys.path.insert(0,'fx')
src=open('fx/e10_paparazzi.py',encoding='utf-8').read()
ns={}
exec(src[src.index('K = {'):src.index('CLIPS =')], {}, ns)
K=ns['K']; A=ns['A_FLASHES']; B=ns['B_FLASHES']
def fr(clip, idx):
    raw=subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf','select=eq(n\,%d)'%idx,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(1920,1080,3).astype(np.float32)
def em(im,e):
    cx,cy,rx,ry=e; yy,xx=np.mgrid[0:1920,0:1080]
    m=(((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1)
    l=0.2126*im[...,0]+0.7152*im[...,1]+0.0722*im[...,2]
    return l[m].mean()
for clip,t0,FL in (('clips/E10a_paparazzi_19.60-22.20.mp4',19.6,A),('clips/E10b_paparazzi_27.20-29.30.mp4',27.2,B)):
    base=int(round(t0*60)); res=[]
    for (t,x,y,kd,p,db,ks) in FL:
        n=int(round(t*60))-base; es=[e for k in ks for e in K[k]]
        a=fr(clip,n); b=fr(clip,n-3)
        worst=max((em(a,e)/em(b,e)-1)*100 for e in es)
        res.append((n+base,kd,round(worst,1)))
    print(clip[-30:],res)
