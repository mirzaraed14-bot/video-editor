# ctc_pick.py <wav16k> <t0> <t1> "<text A>" "<text B>" ... : wav2vec2 CTC loss of each candidate text on the same span (lower = better fit). CPU, silent. Also prints the greedy letters.
import sys, torch, torchaudio, wave, array
wav,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
f=wave.open(wav);sr=f.getframerate();a=array.array('h',f.readframes(f.getnframes()))
x=torch.tensor(a[int(t0*sr):int(t1*sr)],dtype=torch.float32)[None]/32768
b=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H;m=b.get_model().eval();L=b.get_labels()
with torch.inference_mode(): e,_=m(x)
lp=torch.log_softmax(e,-1)[0]
ids=lp.argmax(-1).tolist();out=[];p=None
for k,i in enumerate(ids):
    if i!=p and i!=0: out.append((L[i],round(t0+k*0.02,2)))
    p=i
print('greedy:',''.join(c for c,_ in out));print(out)
for t in sys.argv[4:]:
    y=torch.tensor([L.index(c) for c in t.upper().replace(' ','|')])
    l=torch.nn.functional.ctc_loss(lp[:,None],y[None],torch.tensor([lp.shape[0]]),torch.tensor([len(y)]),blank=0,reduction='sum')
    print(f"{l.item():8.2f}  {t}")
