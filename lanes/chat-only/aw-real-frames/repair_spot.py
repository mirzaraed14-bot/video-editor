# repair_spot.py <real held shot> <topaz shot> <out .mov> <a-b:x0,y0,x1,y1> [more spots]   (needs numpy)
# Puts the REAL footage back on frames a..b (counted from the shot's first frame) inside one box of the 1080x1920 picture, soft edges (80 px) and 4 frames of easing each side. For a spot that fails the eye:
# fingers wiped off a mouth, a hand that dissolves for a frame. Keep the box on the hand, never over the eyes. S19 of Speed's teacher: 24-31:300,740,960,1920.
import sys,subprocess,numpy as np
W,H=1080,1920; n=W*H*6; src,top,out=sys.argv[1:4]; sp=[]
for q in sys.argv[4:]:
    f,b=q.split(':'); a0,b0=map(int,f.split('-')); x0,y0,x1,y1=map(int,b.split(',')); r=lambda v,c0,c1,L: np.minimum(1 if c0<=0 else np.clip((v-c0)/80.,0,1),1 if c1>=L else np.clip((c1-v)/80.,0,1))*np.ones(L)
    m=r(np.arange(H),y0,y1,H)[:,None]*r(np.arange(W),x0,x1,W)[None,:]; sp.append((a0,b0,(m*m*(3-2*m)).astype(np.float32)[:,:,None]))
rd=lambda p: subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',p,'-an','-f','rawvideo','-pix_fmt','rgb48le','-'],stdout=subprocess.PIPE,bufsize=n)
a,z=rd(src),rd(top); o=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s','%dx%d'%(W,H),'-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-c:v','prores_ks','-profile:v','3','-pix_fmt','yuv422p10le','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
k=hit=0; f=lambda b: np.frombuffer(b,np.uint16).reshape(H,W,3).astype(np.float32)
while True:
    y=z.stdout.read(n); x=a.stdout.read(n)
    if len(y)<n: break
    w=[(max(0.,min(1.,(k-s+4)/4,(e+4-k)/4)),m) for s,e,m in sp]; w=[(v,m) for v,m in w if v>0]
    if w and len(x)==n: m=np.max([v*m for v,m in w],axis=0); y=(f(y)*(1-m)+f(x)*m+.5).astype(np.uint16).tobytes(); hit+=1
    o.stdin.write(y); k+=1
o.stdin.close(); assert o.wait()==0; print(out,k,'frames,',hit,'touched')
