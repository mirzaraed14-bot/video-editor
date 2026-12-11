import sys, json, whisperx
m = whisperx.load_model("medium.en", "cuda", compute_type="int8_float16", language="en")
for f in sys.argv[1:]:
    r = m.transcribe(whisperx.load_audio(f), batch_size=6, language="en")
    name = f.replace("\\","/").split("/")[-1].rsplit(".",1)[0]
    out = "transcripts/"+name+".ASR.txt"
    def t(s): return f"{int(s//60)}:{int(s%60):02d}"
    open(out,"w",encoding="utf-8").write("\n".join(f"[{t(s['start'])}] {s['text'].strip()}" for s in r["segments"]))
    print("done", out, sum(len(s['text'].split()) for s in r["segments"]), flush=True)
