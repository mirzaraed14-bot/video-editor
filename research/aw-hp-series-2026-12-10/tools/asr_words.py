# asr_words.py <wav> [<wav> ...] : WhisperX medium.en (word check only) + wav2vec2 words for each wav -> <wav>.words.json + .lines.txt. ONE job, run only under tools/asr_run.sh (the .asr-lock + gpu.lock).
import sys, json, whisperx
dev = "cuda"
import os
MODEL = os.environ.get("ASR_MODEL", "medium.en")
model = whisperx.load_model(MODEL, dev, compute_type="int8_float16", language="en")
align_model, meta = whisperx.load_align_model(language_code="en", device=dev)
for wav in sys.argv[1:]:
    audio = whisperx.load_audio(wav)
    res = model.transcribe(audio, batch_size=4, language="en")
    al = whisperx.align(res["segments"], align_model, meta, audio, dev, return_char_alignments=False)
    words = [{"w": w.get("word"), "start": round(w["start"], 3) if "start" in w else None, "end": round(w["end"], 3) if "end" in w else None} for s in al["segments"] for w in s.get("words", [])]
    segs = [{"start": round(s["start"], 2), "end": round(s["end"], 2), "text": s["text"]} for s in al["segments"]]
    json.dump({"src": wav, "words": words, "segments": segs}, open(wav + (".words.json" if MODEL == "medium.en" else "." + MODEL + ".words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    open(wav + (".lines.txt" if MODEL == "medium.en" else "." + MODEL + ".lines.txt"), "w", encoding="utf-8").write("\n".join(f"{s['start']:7.2f}-{s['end']:7.2f}\t{s['text'].strip()}" for s in segs))
    print("done", wav, len(words), flush=True)
