"""SOP rule 1 measure (SOP.md, 9 Dec 2026): sum the A1 (dialogue) seconds per media file in a Premiere readback.tsv.
Usage: python -I source_share.py <readback.tsv> [track=A1]
One YouTube video is often split into several mezzanines (gambon: gff_A120 + gff_A228 + gff_r5split = one Felton
interview, 76.5 %). Map every file to its YouTube id and speaker by hand, add the parts up, and FAIL at 80 % or more
for one video, or when fewer than 2 people speak."""
import csv, sys, collections, os
sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1]
track = sys.argv[2] if len(sys.argv) > 2 else "A1"
tot = collections.Counter()
n = 0
for r in csv.reader(open(path, encoding="utf-8"), delimiter="\t"):
    if not r or r[0] != track:
        continue
    if "disabled" in r:
        continue
    media = [c for c in r if c.lower().endswith((".mov", ".wav", ".mkv", ".mp4", ".mxf", ".m4a", ".mp3"))]
    key = os.path.basename(media[0]) if media else "?"
    try:
        d = float(r[3]) - float(r[2])
    except ValueError:
        continue
    tot[key] += d
    n += 1
s = sum(tot.values())
print(f"{path}: {track} clips {n}, total {s:.3f} s")
for k, v in tot.most_common():
    print(f"  {v:7.3f} s  {100 * v / s:5.1f} %  {k}")
