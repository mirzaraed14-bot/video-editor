import json,sys
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel
w=r"X:\Claude Projects\video-editor-client\video-editor\research\aw-mj-viral-2026-12-02\work2\asr\o2press_bscf.16k.wav"
for name in ['small.en','base.en']:
    m=WhisperModel(name,device='cpu',compute_type='int8',cpu_threads=4)
    segs,_=m.transcribe(w,language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
    out=[]
    for s in segs:
        for x in (s.words or []):
            if x.start>30: out.append(f"{x.word.strip()}[{x.start:.2f},{x.probability:.2f}]")
    print(name,':',' '.join(out))
