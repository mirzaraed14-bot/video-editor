import sys, json, ctypes
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)  # BELOW_NORMAL
from faster_whisper import WhisperModel
wav, out, off = sys.argv[1], sys.argv[2], float(sys.argv[3])
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=True)
segs, info = m.transcribe(wav, language="en", beam_size=5, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
words, segments = [], []
for s in segs:
    segments.append({"start": round(s.start + off, 2), "end": round(s.end + off, 2), "text": s.text.strip()})
    for w in (s.words or []):
        words.append({"w": w.word.strip(), "start": round(w.start + off, 2), "end": round(w.end + off, 2), "p": round(w.probability, 3)})
json.dump({"src": wav, "model": "faster-whisper medium.en cpu int8, no previous-text conditioning", "offset": off, "words": words, "segments": segments},
          open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
open(out.replace(".words.json", ".txt"), "w", encoding="utf-8").write("\n".join("%8.2f %8.2f  %s" % (s["start"], s["end"], s["text"]) for s in segments))
print("done", wav, len(words))
