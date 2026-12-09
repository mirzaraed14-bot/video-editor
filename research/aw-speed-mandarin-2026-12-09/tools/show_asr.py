# show_asr.py <wav-base> [t0 t1] : print the zh (prompted), zhnp (no prompt) and en passes side by side, by segment, with
# low-confidence words (p < 0.5) in [brackets]. Read-only.
import sys, json, os
sys.stdout.reconfigure(encoding="utf-8")
b = sys.argv[1]; t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
for lang in ("zh", "zhnp", "en"):
    p = f"{b}.{lang}.json"
    if not os.path.exists(p): print(f"== {lang}: missing"); continue
    d = json.load(open(p, encoding="utf-8"))
    print(f"== {lang} (detected {d['detected']}, {d['model']})")
    for s in d["segments"]:
        if s["end"] < t0 or s["start"] > t1: continue
        ws = "".join((w["w"] if w["p"] >= 0.5 else f"[{w['w'].strip()}]") + ("" if lang.startswith("zh") else "") for w in s["words"])
        print(f"{s['start']:7.2f}-{s['end']:7.2f} lp={s['avg_logprob']:6.2f} ns={s['no_speech_prob']:.2f} | {ws.strip()}")
