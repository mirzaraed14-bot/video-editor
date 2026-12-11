# f0.py <wav 16k mono> <label:start-end> ... : median pitch + spectral shape per span (silent; numbers only)
import sys,wave,numpy as np
w=wave.open(sys.argv[1]);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
for a in sys.argv[2:]:
    lab,r=a.split(':');s,e=map(float,r.split('-'));y=x[int(s*sr):int(e*sr)];N=1024;f=[];spec=[]
    for i in range(0,len(y)-N,160):
        z=y[i:i+N]*np.hanning(N)
        if np.sqrt((z**2).mean())<0.008: continue
        ac=np.correlate(z,z,'full')[N-1:];ac/=ac[0]+1e-9
        lo,hi=int(sr/300),int(sr/65);k=lo+ac[lo:hi].argmax()
        if ac[k]>0.5: f.append(sr/k); spec.append(np.abs(np.fft.rfft(z)))
    if not f: print(lab,'no voiced');continue
    S=np.mean(spec,0);fr=np.fft.rfftfreq(N,1/sr);b=[(100,400),(400,1000),(1000,2000),(2000,3500),(3500,6000)]
    t=S.sum();print(f"{lab:14s} n={len(f):4d} F0 med {np.median(f):5.0f} Hz p10 {np.percentile(f,10):4.0f} p90 {np.percentile(f,90):4.0f} | bands",' '.join(f"{S[(fr>=p)&(fr<q)].sum()/t*100:4.0f}" for p,q in b))
