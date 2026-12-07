# words_span.py <words.json> <offset> <from> <to> [--inline]
# Prints the WhisperX words whose start lies in [<from>, <to>) (source-clip seconds) from a section words.json whose times are
# section-relative; <offset> = the section's start in the source clip (e.g. 120 for a 2:00-4:00 section).
# Untimed words (WhisperX gives digits no time) are kept when they sit between two kept words.
# aw-gambon-felton, 8 Dec 2026. The sequence text is copied from this output, never retyped.
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
path, off, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
inline = "--inline" in sys.argv
W = json.load(open(path, encoding="utf-8"))["words"]
idx = [i for i, w in enumerate(W) if w.get("start") is not None and a - 1e-6 <= w["start"] + off < b]
if not idx:
    print("(no words)"); sys.exit()
span = W[idx[0]: idx[-1] + 1]
if inline:
    print(" ".join(f"{w['w']}[{w['start']+off:.2f}-{w['end']+off:.2f}]" if w.get("start") is not None else f"{w['w']}[?]" for w in span))
else:
    print(f"{W[idx[0]]['start']+off:.2f}-{W[idx[-1]]['end']+off:.2f}: " + " ".join(w["w"] for w in span))
