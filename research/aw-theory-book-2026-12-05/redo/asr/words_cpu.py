# words_cpu.py <wav> <out.words.json>: faster-whisper small.en on CPU (int8, 4 threads, below-normal priority), word timestamps.
# Used on 5 Dec 2026 because the GPU run was refused by the memory guard (commit headroom 6.4 GB, Premiere open). Reading copy:
# re-time the kept lines with medium.en + alignment before any build.
import sys, json, ctypes
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)  # BELOW_NORMAL
from faster_whisper import WhisperModel
wav, out = sys.argv[1], sys.argv[2]
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=True)
segs, info = m.transcribe(wav, language="en", beam_size=5, word_timestamps=True, vad_filter=False, condition_on_previous_text=True)
S, W = [], []
for s in segs:
    S.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text})
    for w in (s.words or []):
        W.append({"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "p": round(w.probability, 3)})
json.dump({"src": wav, "model": "small.en cpu int8", "words": W, "segments": S}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
with open(out.replace(".words.json", ".txt"), "w", encoding="utf-8") as f:
    for s in S: f.write("%8.2f %8.2f  %s\n" % (s["start"], s["end"], s["text"].strip()))
print("done", wav, len(W), flush=True)
