import sys, numpy as np, wave
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32); return a
p=rd(sys.argv[1]); r=rd(sys.argv[2]); sr=16000
n=1<<int(np.ceil(np.log2(len(p)+len(r))))
c=np.fft.irfft(np.fft.rfft(r,n)*np.conj(np.fft.rfft(p,n)),n)
lag=int(np.argmax(c)); lag = lag if lag<n//2 else lag-n
print("pull t=0 is ref t=%.4f s"%(lag/sr), "peak/mean %.1f"%(c.max()/np.abs(c).mean()))
