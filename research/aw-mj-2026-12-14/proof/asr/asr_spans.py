"""Word-level re-ASR of source spans (faster-whisper large-v3, CUDA int8_float16, no VAD). Silent: ffmpeg decodes to a pipe.
usage: <whisperx-venv python> -I asr_spans.py <out.json> <media> <t0> <t1> [<media> <t0> <t1> ...]"""
import os, subprocess, sys, json
import numpy as np, torch
_lib = os.path.join(os.path.dirname(torch.__file__), 'lib'); os.add_dll_directory(_lib)
os.environ['PATH'] = _lib + os.pathsep + os.environ.get('PATH', '')
from faster_whisper import WhisperModel
sys.stdout.reconfigure(encoding='utf-8')
m = WhisperModel('large-v3', device='cuda', compute_type='int8_float16')
out = []
a = sys.argv[2:]
for i in range(0, len(a), 3):
    media, t0, t1 = a[i], float(a[i+1]), float(a[i+2])
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-to', str(t1), '-i', media, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                     capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(x, language='en', beam_size=5, word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
    words = []
    print(f'## {os.path.basename(media)} {t0}-{t1}')
    for s in segs:
        ws = [{'w': w.word.strip(), 'start': round(t0 + w.start, 2), 'end': round(t0 + w.end, 2), 'prob': round(w.probability, 3)} for w in s.words]
        words += ws
        print(f'[{t0+s.start:7.2f}-{t0+s.end:7.2f}] ' + ' '.join(w['w'] for w in ws))
    out.append({'media': media, 't0': t0, 't1': t1, 'words': words})
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
