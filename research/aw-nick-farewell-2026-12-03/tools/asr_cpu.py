# asr_cpu.py <wav> [model] : LOCATE pass only (faster-whisper int8 CPU, low RAM). Words re-checked later with large-v3.
import sys, os, json, time
LOCK = r"X:/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
t0 = time.time()
while True:
    try: os.mkdir(LOCK); open(LOCK + "/owner", "w").write(f"{os.getpid()} aw-nick-farewell cpu-asr {time.ctime()}"); break
    except FileExistsError:
        if time.time() - t0 > 1800: print("LOCK WAIT > 30 min"); sys.exit(4)
        time.sleep(15)
try:
    from faster_whisper import WhisperModel
    wav = sys.argv[1]; name = sys.argv[2] if len(sys.argv) > 2 else "small.en"
    m = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=6)
    segs, info = m.transcribe(wav, language="en", word_timestamps=True, vad_filter=True, beam_size=3, condition_on_previous_text=False)
    out = []
    for s in segs:
        out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(), "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for w in (s.words or [])]})
    json.dump(out, open(wav + f".{name}.json", "w", encoding="utf-8"), ensure_ascii=False)
    open(wav + f".{name}.txt", "w", encoding="utf-8").write("\n".join(f"{o['start']:8.2f}-{o['end']:8.2f}\t{o['text']}" for o in out) + "\n")
    print("done", wav, len(out), round(time.time() - t0), "s")
finally:
    try: os.remove(LOCK + "/owner"); os.rmdir(LOCK)
    except Exception as e: print("lock release", e)
