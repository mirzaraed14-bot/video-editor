# seq_words.py: print each beat's kept words verbatim from the transcripts (aw-mj-speed, 10 Dec 2026). Never retype a line.
import json,sys
sys.stdout.reconfigure(encoding="utf-8")
JP="research/aw-mj-speed-2026-12-10/asr/jp_moon.wav.en.json"   # file t; YouTube t = 3610 + file t (section starts 1:00:10)
CHD="projects/aw-mj-scan-2026-11-13/transcript/words.json"      # clip paris_chd.mp4; file t = YouTube t (4313.5 s vs PT1H11M54S)
jp=[{"w":w["w"].strip(),"s":w["s"],"e":w["e"]} for s in json.load(open(JP,encoding="utf-8"))["segments"] for w in s["words"]]
chd=[{"w":w["w"],"s":w["start"],"e":w["end"]} for w in [c for c in json.load(open(CHD,encoding="utf-8"))["clips"] if c["clip"]=="paris_chd.mp4"][0]["words"] if w.get("start") is not None]
def hms(t): return "%d:%02d:%05.2f"%(t//3600,(t%3600)//60,t%60)
def take(ws,a,b): return [w for w in ws if w["s"]>=a-0.005 and w["e"]<=b+0.005]
BEATS=[ # (id, source, spans in file time). v0.3 (21:25): old beat 2 dropped (wide shot); beat 1 loses the 0.86 s pause
 # inside "and ... was" (silencedetect 36.89-37.74); "wrong show" starts at its own setup "I'm doing a rock show".
 ("1","JP",[(34.14,36.94),(37.69,39.48)]),
 ("2","JP",[(89.66,92.70)]),
 ("3","JP",[(99.10,103.02)]),
 ("4","CHD",[(3791.40,3797.65)]),
 ("5","CHD",[(3770.76,3771.54),(3775.30,3782.05),(3783.44,3785.80)]),
]
def take(ws,a,b):  # a word belongs to the span it STARTS in (large-v3 stretches "and" across the pause after it)
    return [w for w in ws if a-0.005<=w["s"]<b]
for bid,src,spans in BEATS:
    ws=jp if src=="JP" else chd; off=3610 if src=="JP" else 0
    parts=[]; dur=0
    for a,b in spans:
        k=take(ws,a,b); parts.append(" ".join(w["w"] for w in k)); dur+=b-a
    yt=" + ".join("%s-%s"%(hms(a+off),hms(b+off)) for a,b in spans)
    print(f"{bid} | {src} | file {' + '.join('%.2f-%.2f'%s for s in spans)} | YT {yt} | {dur:.2f} s | \"{' [cut] '.join(parts)}\"")
