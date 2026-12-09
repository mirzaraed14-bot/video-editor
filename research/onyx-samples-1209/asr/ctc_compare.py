"""ctc_compare.py <media> <t0> <t1> "<cand1>" "<cand2>" ... : wav2vec2 (torchaudio WAV2VEC2_ASR_BASE_960H, the WhisperX English aligner)
CTC loss of each candidate transcript over the same slice. Lower = the audio fits that text better. Run with the whisperx venv python."""
import os, sys, glob, subprocess, tempfile
for d in glob.glob(os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages', 'torch', 'lib')):
    os.add_dll_directory(os.path.abspath(d))
import torch, torchaudio, numpy as np
src, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
r = subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-to',str(t1),'-i',src,'-map','0:a:0','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True)
x = torch.from_numpy(np.frombuffer(r.stdout,dtype=np.float32).copy())[None]
b = torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H
m = b.get_model().eval(); labels = b.get_labels(); idx = {c:i for i,c in enumerate(labels)}
with torch.inference_mode():
    em, _ = m(x); lp = torch.log_softmax(em, -1)[0]
greedy = ''.join(labels[i] for i in lp.argmax(-1).tolist())
import itertools; g = ''.join(k for k,_ in itertools.groupby(greedy)).replace('-','').replace('|',' ')
print('greedy:', g)
for cand in sys.argv[4:]:
    t = '|'.join(cand.upper().replace("'", "'").split())
    tgt = torch.tensor([idx[c] for c in t if c in idx])
    loss = torch.nn.functional.ctc_loss(lp[:,None,:], tgt[None], torch.tensor([lp.shape[0]]), torch.tensor([len(tgt)]), blank=0, reduction='sum')
    print(f'{loss.item():9.2f}  per-char {loss.item()/len(tgt):6.3f}  "{cand}"')
