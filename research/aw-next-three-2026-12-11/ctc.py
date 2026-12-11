import torch,torchaudio,wave,numpy as np
torch.set_num_threads(4)
b=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; m=b.get_model().eval(); lab=b.get_labels(); ix={c:i for i,c in enumerate(lab)}
def score(wav,a,z,hyps):
    w=wave.open(wav); w.setpos(int(a*16000)); x=torch.tensor(np.frombuffer(w.readframes(int((z-a)*16000)),dtype=np.int16).astype(np.float32)/32768)[None]
    with torch.inference_mode(): e,_=m(x)
    lp=torch.log_softmax(e,-1)
    g=''.join(lab[i] for i in torch.unique_consecutive(lp[0].argmax(-1)).tolist() if i!=0)
    print(f'\n{wav} {a}-{z}  raw letters heard: {g}')
    r=[]
    for h in hyps:
        t=torch.tensor([[ix[c] for c in h.upper().replace(' ','|')]])
        l=torch.nn.functional.ctc_loss(lp.transpose(0,1),t,torch.tensor([lp.shape[1]]),torch.tensor([t.shape[1]]),blank=0,reduction='sum')
        r.append((l.item(),h))
    for l,h in sorted(r): print(f'  {l:7.2f}  {h}')
D='asr/janetDL_s1428-1466.wav'; E='asr/janetDL_s450-522.wav'
tail='it was the last thing we said to one another'
score(D,12.22,14.3,[p+tail for p in('no ','yeah ','yes ','','well ','and ','that ')])
score(D,12.22,12.75,['no it was','yeah it was','yes it was','it was','that was'])
score(D,17.3,19.75,[f'{p} i love you {q} i love you too dunk' for p in('he said','i said','and i said','you said') for q in('he said','he says','and he said')])
score(D,17.3,17.95,['he said i','i said i','he says i','you said i'])
score(E,35.0,36.05,['this is about your brothers','this by your brothers','is this by your brothers','by your brothers','its about your brothers','this from your brothers','and this by your brothers'])
print('--- row 9 first word only, window opens after "him?"')
for a in(12.30,12.33,12.36): score(D,a,12.62,['no it','yeah it','yes it','it'])
