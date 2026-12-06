# words_full.py <wav> <out.json>: medium.en + word alignment, whole file, times in file seconds (aw-theory-book redo, 5 Dec 2026)
import sys, json, whisperx
wav, out = sys.argv[1], sys.argv[2]
dev = "cuda"
model = whisperx.load_model("medium.en", dev, compute_type="int8_float16", language="en")
align_model, meta = whisperx.load_align_model(language_code="en", device=dev)
audio = whisperx.load_audio(wav)
res = model.transcribe(audio, batch_size=1, language="en")
al = whisperx.align(res["segments"], align_model, meta, audio, dev, return_char_alignments=False)
words = [{"w": w.get("word"), "start": round(w["start"], 3) if "start" in w else None, "end": round(w["end"], 3) if "end" in w else None, "p": round(w.get("score", 0), 3)} for s in al["segments"] for w in s.get("words", [])]
segs = [{"start": round(s["start"], 2), "end": round(s["end"], 2), "text": s["text"]} for s in al["segments"]]
json.dump({"src": wav, "model": "medium.en", "words": words, "segments": segs}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
with open(out.replace(".words.json", ".txt"), "w", encoding="utf-8") as f:
    for s in segs: f.write("%8.2f %8.2f  %s\n" % (s["start"], s["end"], s["text"].strip()))
print("done", wav, len(words), flush=True)
