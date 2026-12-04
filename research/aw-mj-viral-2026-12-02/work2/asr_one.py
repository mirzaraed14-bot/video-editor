import os,sys,json
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),'lib'))
from faster_whisper import WhisperModel
wav,out=sys.argv[1],sys.argv[2]
m=WhisperModel('medium.en',device='cuda',compute_type='float16')
segs,_=m.transcribe(wav,beam_size=5,word_timestamps=True,vad_filter=True)
words=[];lines=[]
for s in segs:
    lines.append("%8.2f %8.2f %s"%(s.start,s.end,s.text.strip()))
    for w in (s.words or []): words.append({"w":w.word,"s":round(w.start,2),"e":round(w.end,2),"p":round(w.probability,2)})
open(out+".txt","w",encoding="utf-8").write("\n".join(lines)+"\n")
json.dump(words,open(out+".words.json","w",encoding="utf-8"))
print(len(lines),"lines")
