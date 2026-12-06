# Silent check 2: narrow lines in the long-term average spectrum (a hum shows as fixed lines at mains multiples),
# and held tones again with a lower bar (10 dB) for the "30 years" stretch. numpy only. Nothing is played.
import sys, wave, json, math
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
SR=16000
def load(p):
    w=wave.open(p,"rb"); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768.0; w.close(); return a
def ltas(p, N=16384, HOP=4096):
    a=load(p); win=np.hanning(N)
    P=np.mean([np.abs(np.fft.rfft(a[i:i+N]*win))**2 for i in range(0,len(a)-N,HOP)],axis=0)
    db=10*np.log10(P+1e-12); f=np.fft.rfftfreq(N,1/SR); out=[]
    K=int(40/(SR/N))
    for k in range(np.searchsorted(f,45), np.searchsorted(f,1000)):
        if db[k]>db[k-1] and db[k]>=db[k+1]:
            nb=np.median(np.r_[db[k-K:k-3],db[k+4:k+K+1]])
            if db[k]-nb>8: out.append((round(float(f[k]),1), round(float(db[k]-nb),1)))
    return out
res={}
for p in sys.argv[1:]:
    L=ltas(p); res[p]=L
    print(p, "narrow lines 45-1000 Hz (Hz, dB over neighbours):", L)
json.dump(res, open("tone/ltas_check_beat3.json","w",encoding="utf-8"), indent=1)
