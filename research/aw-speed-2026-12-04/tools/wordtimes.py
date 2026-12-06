# wordtimes.py <words.json> <from_s> <to_s> : print words with start/end, one line per ~10 words (read-only helper, aw-speed-dec4).
import sys, json
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8")); a, b = float(sys.argv[2]), float(sys.argv[3])
ws = [w for w in d["words"] if w.get("start") is not None and a <= w["start"] <= b]
line = []
for w in ws:
    line.append(f'{w["w"]}[{w["start"]:.2f}-{w["end"]:.2f}]')
    if len(line) == 8: print(" ".join(line)); line = []
if line: print(" ".join(line))
