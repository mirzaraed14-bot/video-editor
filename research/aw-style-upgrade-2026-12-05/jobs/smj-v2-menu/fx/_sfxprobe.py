import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X, numpy as np
for nm in ['Camera Clicks.mp3','Shutter 5Dm4.mp3','Analogue Camera Snap 1.wav','Shutter Zenit.mp3','Analog Shutter.wav']:
    p=os.path.join(X.SFX,nm); a=X.fxh._decode(p,af='highpass=f=200').mean(1)
    k=int(0.003*48000); e=np.sqrt(np.convolve(a*a,np.ones(k)/k,'same')); pk=e.max()
    idx=[];i=0
    while i<len(e):
        if e[i]>pk*0.12:
            idx.append(i); i+=int(0.15*48000)
        else: i+=1
    print(nm,'peak env %.1f'%(20*np.log10(pk)),[(round(j/48000,3), round(20*np.log10(e[j:j+4800].max()/pk),1)) for j in idx][:40])
