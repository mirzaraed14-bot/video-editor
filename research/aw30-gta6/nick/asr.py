import sys,os,json,time,subprocess,glob
os.chdir(r"X:/Claude Projects/video-editor-client/video-editor/research/aw30-gta6/nick")
LOCK=r"X:/Claude Projects/video-editor-client/video-editor/projects/.asr-lock"
from faster_whisper import WhisperModel
model=None
done=False
while True:
    clips=sorted(glob.glob("clips/*.mp4"))
    todo=[c for c in clips if not os.path.exists("asr/"+os.path.basename(c)[:-4]+".json")]
    dl=open("dl.log").read() if os.path.exists("dl.log") else ""
    if not todo:
        if "DONE" in dl or "BLOCK" in dl: break
        time.sleep(15); continue
    c=todo[0]; b=os.path.basename(c)[:-4]
    # acquire lock
    t0=time.time()
    while True:
        try: os.mkdir(LOCK); break
        except FileExistsError:
            if time.time()-t0>1200: print("LOCK TIMEOUT",b,flush=True); sys.exit(2)
            time.sleep(30)
    try:
        if model is None: model=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
        segs,info=model.transcribe(c,language="en",word_timestamps=True,vad_filter=True,beam_size=3,condition_on_previous_text=False)
        out=[]
        for s in segs:
            out.append({"start":s.start,"end":s.end,"text":s.text.strip(),"words":[{"w":w.word,"s":w.start,"e":w.end,"p":round(w.probability,2)} for w in (s.words or [])]})
        json.dump(out,open("asr/"+b+".json","w"))
        open("asr/"+b+".txt","w").write("\n".join(f"{o['start']:.2f}-{o['end']:.2f} {o['text']}" for o in out)+"\n")
        print("ASR ok",b,len(out),flush=True)
    finally:
        os.rmdir(LOCK)
