import os,sys
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),'lib'))
from faster_whisper import WhisperModel
wav,off,name=sys.argv[1],float(sys.argv[2]),sys.argv[3]
m=WhisperModel(name,device='cuda',compute_type='float16')
segs,_=m.transcribe(wav,beam_size=5,word_timestamps=True,vad_filter=False,condition_on_previous_text=False,temperature=0)
for s in segs:
    print(f"{s.start+off:8.2f} {s.end+off:8.2f} {s.text.strip()}")
    print("      "+" ".join(f"{w.word.strip()}[{w.start+off:.2f}-{w.end+off:.2f} p{w.probability:.2f}]" for w in s.words))
