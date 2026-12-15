"""Silent windowed ASR of the 2009 memorial (Berry Gordy's speech) under gpu.lock. One short hold. Run with the whisperx venv python."""
import os, subprocess, sys, time, json
REPO = r"X:\Claude Projects\video-editor-client\video-editor"
LOCK = os.path.join(REPO, 'projects', '_onyx-batch2-2026-10', '.locks', 'gpu.lock')
OUT = os.path.join(REPO, 'research', 'aw-mj-praise-2026-12-15', 'asr')
SRC = r"E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4"
A, B = 3300.0, 3935.0
wav = os.path.join(OUT, 'memorial_%d-%d.16k.wav' % (A, B))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(A), '-t', str(B - A), '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', wav], check=True)
t = time.time()
while True:
    try:
        os.makedirs(LOCK); break
    except FileExistsError:
        if time.time() - t > 1800: sys.exit('gpu.lock held > 1800 s')
        time.sleep(15)
try:
    open(os.path.join(LOCK, 'owner'), 'w').write('%d %s aw-mj-praise15: memorial Gordy window small.en\n' % (os.getpid(), time.strftime('%Y-%m-%d %H:%M:%S')))
    from faster_whisper import WhisperModel
    try:
        m = WhisperModel('small.en', device='cuda', compute_type='float16')
    except Exception:
        m = WhisperModel('small.en', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(wav, language='en', word_timestamps=True, vad_filter=False, beam_size=5)
    rows, words = [], []
    for s in segs:
        rows.append('%8.2f %8.2f %s' % (A + s.start, A + s.end, s.text.strip()))
        for w in (s.words or []):
            words.append({'w': w.word.strip(), 'start': round(A + w.start, 3), 'end': round(A + w.end, 3)})
    open(os.path.join(OUT, 'memorial_gordy.small.en.txt'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
    json.dump(words, open(os.path.join(OUT, 'memorial_gordy.small.en.words.json'), 'w', encoding='utf-8'))
    print('done', len(rows))
finally:
    try:
        os.remove(os.path.join(LOCK, 'owner')); os.rmdir(LOCK)
    except Exception as e:
        print('lock release problem', e)
