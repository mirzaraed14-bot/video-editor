"""GPU keyword scan (medium.en, float16) of on-disk files for a news-anchor death line and Katherine's 50-shows telling. Silent: ffmpeg to wav only."""
import os, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
OUT = r"X:\Claude Projects\video-editor-client\video-editor\research\aw-mj-viral-2026-12-02\work2\asr\scan"
B = r"E:\Bullshit Folder"
FILES = [
 ('charlie_died', B + r"\Charlie\DIED.mp4", 0, None),
 ('latoya_2020_p1', B + r"\Henry\La Toya Jackson on 20-20 - September 11, 2009 - Part 1 of 3.mp4", 0, None),
 ('tito_flashback', B + r"\Henry\Tito Jackson Blames Michael Jackson's Doctor for Not Paying Attention (Flashback).mp4", 0, None),
 ('lk_joe_0720', B + r"\Henry\Larry King Live- Joe Jackson denies abuse on Michael - 07-20-09.mp4", 0, None),
 ('kat_2010_p1', B + r"\Henry\Katherine Jackson Interview 2010 Part 1.mp4", 0, None),
 ('joe_finally', B + r"\Lonely\Joe Jackson FINALLY Speaks- Michael's Last Years, The Trial & What Really Happened.mp4", 0, None),
 ('kat_60mau', B + r"\Drake\Katherine Jackson on Michael's Changing Face and the Scandals _ 60 Minutes Australia.mp4", 0, None),
 ('tmz_investigates', B + r"\KIDS\We Exposed Who Really Killed Michael Jackson _ TMZ Investigates.mp4", 0, None),
 ('memorial_0_900', B + r"\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4", 0, 900),
]
import torch  # loads torch\lib CUDA DLLs (cublas64_12) for ctranslate2
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),'lib'))
from faster_whisper import WhisperModel
m = WhisperModel('medium.en', device='cuda', compute_type='float16')
for n, f, a, dur in FILES:
    txt = os.path.join(OUT, n + '.txt')
    if os.path.exists(txt): print('skip', n); continue
    w = os.path.join(OUT, n + '.16k.wav')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a)] + (['-t', str(dur)] if dur else []) + ['-i', f, '-vn', '-ac', '1', '-ar', '16000', w]
    subprocess.run(cmd, check=True)
    t = time.time()
    segs, _ = m.transcribe(w, language='en', beam_size=5, condition_on_previous_text=False, vad_filter=True)
    lines = ['%8.2f %8.2f %s' % (s.start + a, s.end + a, s.text.strip()) for s in segs]
    open(txt, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    os.remove(w)
    print('==', n, len(lines), 'lines', round(time.time() - t), 's', flush=True)
