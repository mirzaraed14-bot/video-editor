# word-level re-hear of short windows. Usage: fw_words.py <model> <wav>:<start>:<end> ...
import torch, sys, subprocess, os, tempfile
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cuda", compute_type="int8_float16")
for spec in sys.argv[2:]:
    p, s, e = spec.rsplit(":", 2)
    tmp = os.path.join(tempfile.gettempdir(), "fww_%d.wav" % os.getpid())
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", s, "-to", e, "-i", p, "-ac", "1", "-ar", "16000", tmp], check=True)
    for beam, temp in ((5, 0.0), (1, 0.0)):
        segs, _ = m.transcribe(tmp, language="en", vad_filter=False, word_timestamps=True, beam_size=beam, temperature=temp, condition_on_previous_text=False)
        ws = [f"{w.word.strip()}({float(s)+w.start:.2f},{w.probability:.2f})" for sg in segs for w in (sg.words or [])]
        print(f"[{os.path.basename(p)} {s}-{e} beam{beam}]", " ".join(ws))
