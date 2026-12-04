import os,sys,json
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),'lib'))
from faster_whisper import WhisperModel
wav,off=sys.argv[1],float(sys.argv[2])
m=WhisperModel('medium.en',device='cuda',compute_type='float16')
segs,_=m.transcribe(wav,beam_size=5,word_timestamps=True,vad_filter=False,condition_on_previous_text=False,no_speech_threshold=0.9,temperature=0)
for s in segs:
    print("%8.2f %8.2f %s"%(s.start+off,s.end+off,s.text.strip()))
    print("      ", " ".join("%s[%.2f]"%(w.word.strip(),w.start+off) for w in (s.words or []) ))
