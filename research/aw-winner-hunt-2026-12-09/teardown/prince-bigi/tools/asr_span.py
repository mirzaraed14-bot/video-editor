"""(copy for the teardown Prince/Bigi lane, 9 Dec) CPU medium.en span ASR under the machine-wide .asr-lock (silent; no GPU, so no gpu.lock: Speed has GPU priority).
Run with the whisperx venv python. Copied pattern from research/aw-mj-2026-11-23/api/asr.py."""
import ctypes, json, os, subprocess, sys, time
REPO = r"X:\Claude Projects\video-editor-client\video-editor"
LOCK = os.path.join(REPO, 'projects', '_onyx-batch9-2026-11', 'reactions', '.asr-lock')
OUT = os.path.join(REPO, 'research', 'aw-winner-hunt-2026-12-09', 'teardown', 'prince-bigi', 'asr')
H = r"E:\Bullshit Folder\Henry"
KI = os.path.join(H, "Prince Jackson Opens Up_ Michael Jackson’s Legacy, the Michael Movie _ Moments Fans Never Knew.mp4")
SU = os.path.join(REPO, 'projects', 'mj-son-red-armband', 'sources', 'uNF0GMRPO1w', 'uNF0GMRPO1w.mp4')
WIN = [
 ('sunrise_roof', SU, 128.0, 170.0),
 ('kiis_human', KI, 905.0, 945.0),
]
def free_gb():
    class MS(ctypes.Structure):
        _fields_ = [('l', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in ('tp','ap','tpf','apf','tv','av','aev')]
    m = MS(); m.l = ctypes.sizeof(MS); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.ap / 2**30
if free_gb() < 4.0: sys.exit('free RAM %.1f GB < 4: not running' % free_gb())
os.makedirs(OUT, exist_ok=True)
wavs = []
for n, f, a, b in WIN:
    w = os.path.join(OUT, n + '.16k.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', f, '-vn', '-ac', '1', '-ar', '16000', w], check=True)
    wavs.append((n, w, a))
t = time.time()
while True:
    try: os.makedirs(LOCK); break
    except FileExistsError:
        if time.time() - t > 900: sys.exit('.asr-lock held > 900 s')
        time.sleep(5)
try:
    open(os.path.join(LOCK, 'owner'), 'w').write('aw-hunt teardown prince-bigi CPU medium %s' % time.strftime('%F %T'))
    for d in __import__('glob').glob(os.path.join(os.path.dirname(sys.executable), '..', 'Lib', 'site-packages', 'torch', 'lib')):
        os.add_dll_directory(os.path.abspath(d))
    from faster_whisper import WhisperModel
    m = WhisperModel('medium.en', device='cpu', compute_type='int8', cpu_threads=4)
    for n, w, a in wavs:
        segs, _ = m.transcribe(w, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
        words, lines = [], []
        for s in segs:
            lines.append('%8.2f %8.2f %s' % (s.start + a, s.end + a, s.text.strip()))
            for x in (s.words or []): words.append({'w': x.word.strip(), 's': round(x.start + a, 3), 'e': round(x.end + a, 3), 'p': round(x.probability, 3)})
        json.dump(words, open(os.path.join(OUT, n + '.medium.words.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        open(os.path.join(OUT, n + '.medium.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
        print('== ' + n); print('\n'.join(lines), flush=True)
finally:
    try: os.remove(os.path.join(LOCK, 'owner'))
    except OSError: pass
    os.rmdir(LOCK)
