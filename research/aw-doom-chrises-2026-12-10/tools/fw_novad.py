# faster-whisper medium.en, NO VAD, word timestamps: for dialogue under music (official clips). Usage: fw_novad.py <wav>...
import torch  # loads the CUDA/cuBLAS DLLs that faster-whisper needs on Windows
import sys
from faster_whisper import WhisperModel
m = WhisperModel("medium.en", device="cuda", compute_type="int8_float16")
for p in sys.argv[1:]:
    segs, info = m.transcribe(p, language="en", vad_filter=False, word_timestamps=True, beam_size=5, condition_on_previous_text=False, no_speech_threshold=0.9)
    out = []
    for s in segs:
        out.append(f"{s.start:8.2f}-{s.end:8.2f}\t{s.text.strip()}\t(nsp {s.no_speech_prob:.2f})")
    open(p + ".fw.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("done", p, len(out))
