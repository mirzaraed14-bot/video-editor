import torch,torchaudio,wave,numpy as np
torch.set_num_threads(4)
b=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; m=b.get_model().eval(); lab=b.get_labels(); ix={c:i for i,c in enumerate(lab)}
def al(wav,off,a,z,text):
    w=wave.open(wav); w.setpos(int((a-off)*16000)); x=torch.tensor(np.frombuffer(w.readframes(int((z-a)*16000)),dtype=np.int16).astype(np.float32)/32768)[None]
    with torch.inference_mode(): e,_=m(x)
    lp=torch.log_softmax(e,-1); raw=''.join(lab[i] for i in torch.unique_consecutive(lp[0].argmax(-1)).tolist() if i)
    T=text.upper(); t=torch.tensor([[ix[c] for c in T.replace(' ','|')]])
    al_,sc=torchaudio.functional.forced_align(lp,t,blank=0); sp=torchaudio.functional.merge_tokens(al_[0],sc[0].exp()); f=(z-a)/lp.shape[1]
    out=[];i=0
    for wd in T.split(' '):
        s=sp[i:i+len(wd)]; out.append(f"{wd}[{a+s[0].start*f:.2f}-{a+s[-1].end*f:.2f} {np.mean([q.score for q in s]):.2f}]"); i+=len(wd)+1
    print('raw:',raw,'\n  ',' '.join(out))
P='asr/sun122.wav'
al(P,122,124.9,128.3,"SO HE STARTED ACTING LIKE HIS STOMACH WAS HURTING AND WE JUST TOOK OFF RUNNING")
