import json, sys
# usage: span.py words.json clipname a b   (clipname '-' for flat words list)
p, clip, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
d = json.load(open(p, encoding='utf-8'))
if isinstance(d, dict) and 'clips' in d:
    W = next(c for c in d['clips'] if c['clip'].startswith(clip))['words']
elif isinstance(d, dict) and 'words' in d:
    W = d['words']
elif isinstance(d, dict) and 'segments' in d:
    W = [w for s in d['segments'] for w in s.get('words', [])]
else:
    W = d
line, t0 = [], None
for w in W:
    s = w.get('start'); e = w.get('end'); t = w.get('w', w.get('word', w.get('text')))
    if s is None or s < a or s > b: continue
    if t0 is None: t0 = s
    line.append(t.strip())
    if len(line) >= 12 or t.strip().endswith(('.', '?', '!')):
        print(f"{t0:8.2f}-{e:8.2f} {' '.join(line)}"); line, t0 = [], None
if line: print(f"{t0:8.2f}- {' '.join(line)}")
