# asr_fw.py <wav> <lang: zh|en|auto> [model] : faster-whisper segments + word times -> <wav>.<lang>.json + .<lang>.txt. Run ONLY via asr_run.sh (locks).
# aw-speed-mandarin, 9 Dec 2026. Silent: nothing plays. zh uses a simplified-Chinese prompt so the output is simplified characters.
import sys, json, os, glob
# cuBLAS lives in the venv torch/lib (fix from research/aw-mj-2026-12-04/tools/asr_span.py)
import ctypes
for d in glob.glob(os.path.join(os.path.dirname(sys.executable), "..", "Lib", "site-packages", "torch", "lib")):
    d = os.path.abspath(d); os.add_dll_directory(d)
    # add_dll_directory alone did NOT work (9 Dec): CTranslate2 loads cuBLAS by name. Preloading it by FULL path does.
    for dll in ("cublasLt64_12.dll", "cublas64_12.dll"):
        if os.path.exists(os.path.join(d, dll)): ctypes.WinDLL(os.path.join(d, dll))
from faster_whisper import WhisperModel
wav, lang = sys.argv[1], sys.argv[2]
mname = sys.argv[3] if len(sys.argv) > 3 else "large-v3"
m = WhisperModel(mname, device="cuda", compute_type="int8_float16")
kw = dict(beam_size=5, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
# zhnp = zh with NO prompt (advisor: the prompt over-smooths learner Mandarin; compare both passes, flag spans that differ as unclear)
if lang != "auto": kw["language"] = "zh" if lang == "zhnp" else lang
if lang == "zh": kw["initial_prompt"] = "以下是普通话的句子，使用简体中文。"
segs, info = m.transcribe(wav, **kw)
out = []
for s in segs:
    out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(), "avg_logprob": round(s.avg_logprob, 3),
                "no_speech_prob": round(s.no_speech_prob, 3),
                "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for w in (s.words or [])]})
json.dump({"src": wav, "lang": lang, "detected": info.language, "model": mname, "segments": out}, open(f"{wav}.{lang}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
open(f"{wav}.{lang}.txt", "w", encoding="utf-8").write("\n".join(f"{s['start']:7.2f}-{s['end']:7.2f}\t{s['text']}" for s in out))
print("done", wav, lang, info.language, len(out), flush=True)
