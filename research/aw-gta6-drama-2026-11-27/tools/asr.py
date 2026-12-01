# asr.py <video>...: WhisperX large-v3 (CUDA) + word alignment, one model load for all files; silent (ffmpeg -> wav only).
import sys,subprocess,os,json,whisperx
d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"asr"); os.makedirs(d,exist_ok=True)
m=whisperx.load_model("large-v3","cuda",compute_type="float16",language="en")
am,meta=whisperx.load_align_model(language_code="en",device="cuda")
for f in sys.argv[1:]:
    n=os.path.splitext(os.path.basename(f))[0]; w=f"{d}/{n}.wav"
    if os.path.exists(f"{d}/{n}.txt"): continue
    subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-vn","-ac","1","-ar","16000",w],check=True)
    a=whisperx.load_audio(w); r=m.transcribe(a,batch_size=8)
    r=whisperx.align(r["segments"],am,meta,a,"cuda")
    with open(f"{d}/{n}.txt","w",encoding="utf-8") as o:
        for s in r["segments"]:
            o.write(f"{s['start']:7.2f}-{s['end']:7.2f} {s['text'].strip()}\n")
    json.dump(r["segments"],open(f"{d}/{n}.json","w",encoding="utf-8"))
    print("done",n,flush=True)
