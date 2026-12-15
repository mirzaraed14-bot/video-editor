# fw_words.py <wav> : faster-whisper medium.en, NO VAD, word timestamps -> <wav>.fw.json + .fw.txt (run under bin/asr_run2.sh locks)
import torch, sys, json
from faster_whisper import WhisperModel
wav=sys.argv[1]
m=WhisperModel("medium.en", device="cuda", compute_type="int8_float16")
segs,info=m.transcribe(wav, language="en", vad_filter=False, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
out=[];lines=[]
for s in segs:
    ws=[{"w":w.word,"start":round(w.start,2),"end":round(w.end,2),"p":round(w.probability,2)} for w in (s.words or [])]
    out.append({"start":round(s.start,2),"end":round(s.end,2),"text":s.text,"words":ws})
    lines.append(f"{s.start:7.2f}-{s.end:7.2f}\t{s.text.strip()}")
json.dump(out,open(wav+".fw.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
open(wav+".fw.txt","w",encoding="utf-8").write("\n".join(lines))
print("done",len(out))
