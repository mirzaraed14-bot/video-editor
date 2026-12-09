# pitch_id.py <media> label:t0-t1 ... : median voiced F0 (autocorrelation, 40 ms frames, 75-400 Hz) + spectral centroid per span.
import sys,subprocess,numpy as np
sys.stdout.reconfigure(encoding='utf-8')
src=sys.argv[1]; sr=16000
def pcm(a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',src,'-map','0:a:0','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
for arg in sys.argv[2:]:
    lab,rng=arg.split(':'); a,b=map(float,rng.split('-')); x=pcm(a,b)
    n=int(.04*sr); hop=int(.01*sr); f0=[]; cen=[]
    rms_all=np.sqrt(np.mean(x**2))
    for i in range(0,len(x)-n,hop):
        fr=x[i:i+n]*np.hanning(n); e=np.sqrt(np.mean(fr**2))
        if e<rms_all*0.5: continue
        ac=np.correlate(fr,fr,'full')[n-1:]; ac/=ac[0]+1e-9
        lo,hi=int(sr/400),int(sr/75); k=lo+np.argmax(ac[lo:hi])
        if ac[k]>0.45: f0.append(sr/k)
        S=np.abs(np.fft.rfft(fr)); fq=np.fft.rfftfreq(n,1/sr); cen.append((S*fq).sum()/(S.sum()+1e-9))
    f0=np.array(f0)
    print(f"{lab:<28} F0 median {np.median(f0):6.1f} Hz  p25 {np.percentile(f0,25):6.1f}  p75 {np.percentile(f0,75):6.1f}  n={len(f0):4d}  centroid {np.median(cen):6.0f} Hz")
