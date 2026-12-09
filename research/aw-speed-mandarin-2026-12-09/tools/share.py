"""SOP rule 1 share for a planned sequence (no timeline yet): sum DIALOGUE seconds per YouTube id and per underlying stream.
Usage: python -I tools/share.py <beats.tsv>   (tab-separated: label, youtube_id, stream, in_s, out_s, speakers; '#' lines skipped)
FAIL when one id or one stream carries >= 80 %, or fewer than 2 people speak."""
import sys, collections
sys.stdout.reconfigure(encoding="utf-8")
ids, streams, spk, tot = collections.Counter(), collections.Counter(), set(), 0.0
for line in open(sys.argv[1], encoding="utf-8"):
    if not line.strip() or line.startswith("#"): continue
    lab, yid, st, a, b, who = line.rstrip("\n").split("\t")
    d = float(b) - float(a); tot += d; ids[yid] += d; streams[st] += d
    for w in who.split(","): spk.add(w.strip())
print(f"dialogue total {tot:.2f} s; speakers: {', '.join(sorted(spk))}")
ok = len(spk) >= 2
for name, c in (("per YouTube id", ids), ("per underlying stream", streams)):
    print(name)
    for k, v in c.most_common():
        p = 100 * v / tot; ok &= p < 80
        print(f"  {v:6.2f} s  {p:5.1f} %  {k}")
print("RULE 1:", "PASS" if ok else "FAIL")
