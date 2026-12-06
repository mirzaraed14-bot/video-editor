#!/usr/bin/env python3
"""aw_lane_runs.py: does a Short do worse when it leaves the lane the channel has just been posting in? (theory book, 5 Dec 2026)

    python -I research/aw-theory-book-2026-12-05/tools/aw_lane_runs.py

Reads tables/aw_tagged.tsv (lane tags from title keywords, tools/aw_lanes.py). Writes tables/aw_lane_runs.md.
For every matured 2026 Short: 'home' = its lane is the most common lane among the 10 Shorts posted before it; 'away' = it is not.
Also: Shorts of the channel's biggest lane of the year (MJ) vs every other lane, by period; and how many lanes each run of 13 Shorts covers.
"""
import collections
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
with open(os.path.join(ROOT, "tables", "aw_tagged.tsv"), encoding="utf-8") as f:
    head = f.readline().rstrip("\n").split("\t")
    for line in f:
        d = dict(zip(head, line.rstrip("\n").split("\t")))
        d["views"] = int(d["views"])
        rows.append(d)
rows.sort(key=lambda r: r["publishedAt_utc"])


def stat(rr):
    v = [r["views"] for r in rr]
    if not v:
        return "0 | - | - | -"
    return "%d | %d (%.0f%%) | %d (%.0f%%) | %s" % (len(v), sum(x >= 1e6 for x in v), 100.0 * sum(x >= 1e6 for x in v) / len(v),
                                                 sum(x >= 5e5 for x in v), 100.0 * sum(x >= 5e5 for x in v) / len(v), "{:,}".format(int(statistics.median(v))))


out = ["# AW: home lane vs away lane (source tables/aw_tagged.tsv; lanes from title keywords)", "",
       "'Home' = the Short's lane is the most common lane among the 10 Shorts posted before it. 'Away' = it is not. Matured Shorts only (7+ days old at the pull).", "",
       "| period | group | n | 1M+ | 500K+ | median |", "|---|---|---|---|---|---|"]
for name, lo, hi in (("2026 Jan-Jul", "2026-01-01", "2026-08-01"), ("2026 Aug - 28 Nov", "2026-08-01", "2026-12-31"), ("2026 all", "2026-01-01", "2026-12-31"),
                     ("2025", "2025-01-01", "2026-01-01"), ("2024", "2024-01-01", "2025-01-01")):
    home, away = [], []
    for i, r in enumerate(rows):
        if not (lo <= r["publishedAt_utc"] < hi) or r["matured"] != "yes" or i < 10:
            continue
        prev = collections.Counter(x["lane"] for x in rows[i - 10:i])
        top = prev.most_common(1)[0][0]
        (home if r["lane"] == top else away).append(r)
    out.append("| %s | home | %s |" % (name, stat(home)))
    out.append("| %s | away | %s |" % (name, stat(away)))
out += ["", "## MJ lane vs every other lane (matured), 2026", "", "| period | group | n | 1M+ | 500K+ | median |", "|---|---|---|---|---|---|"]
for name, lo, hi in (("2026 Jan-Apr", "2026-01-01", "2026-05-01"), ("2026 May-Jul", "2026-05-01", "2026-08-01"), ("2026 Aug-Sep", "2026-08-01", "2026-10-01"),
                     ("2026 Oct - 28 Nov", "2026-10-01", "2026-12-31")):
    rr = [r for r in rows if lo <= r["publishedAt_utc"] < hi and r["matured"] == "yes"]
    out.append("| %s | MJ | %s |" % (name, stat([r for r in rr if r["lane"] == "MJ"])))
    out.append("| %s | not MJ | %s |" % (name, stat([r for r in rr if r["lane"] != "MJ"])))
out += ["", "## How many lanes each block of 13 Shorts covers (newest block first; all Shorts, matured or not)", "",
        "| block (first - last upload) | lanes | lane counts | 1M+ | 500K+ | median |", "|---|---|---|---|---|---|"]
r26 = [r for r in rows if r["publishedAt_utc"] >= "2026-01-01"]
for k in range(len(r26), 12, -13):
    blk = r26[k - 13:k]
    c = collections.Counter(x["lane"] for x in blk)
    v = [x["views"] for x in blk]
    out.append("| %s - %s | %d | %s | %d | %d | %s |" % (blk[0]["publishedAt_utc"][:10], blk[-1]["publishedAt_utc"][:10], len(c),
                                                     ", ".join("%s %d" % kv for kv in c.most_common()), sum(x >= 1e6 for x in v), sum(x >= 5e5 for x in v),
                                                     "{:,}".format(int(statistics.median(v)))))
with open(os.path.join(ROOT, "tables", "aw_lane_runs.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("ok", len(out))
