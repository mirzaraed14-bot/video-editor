#!/usr/bin/env python3
"""weekly_rates.py: 1M+ rate by upload week, 31 Aug - 28 Nov 2026, for the channels closest to AW (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/weekly_rates.py

Reads tables/<label>.tsv. Writes tables/weekly_rates.md. Matured Shorts only (7+ days old at 2026-12-05 11:00 UTC).
Cell = Shorts at 1M+ / Shorts posted, median views. Weeks start on Monday (UTC).
"""
import datetime
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
LABELS = ["aw", "wendy", "musicmedia", "chrisstory", "sly", "worstplayer", "bolt", "peakz", "ilovebasketball", "hallofgame", "maygoescrazy", "zack"]
START = datetime.datetime(2026, 8, 31)
weeks = [START + datetime.timedelta(days=7 * i) for i in range(13)]


def load(lab):
    rows = []
    with open(os.path.join(ROOT, "tables", lab + ".tsv"), encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            if int(p[2]) <= 180 and (NOW - t).total_seconds() / 86400.0 >= 7:
                rows.append((t, int(p[3])))
    return rows


out = ["# 1M+ rate by upload week, 31 Aug - 28 Nov 2026 (source tables/<label>.tsv; matured Shorts only)", "",
       "Cell = Shorts at 1M+ / Shorts posted, median views. Week = Monday to Sunday, UTC; the last week ends 28 Nov (7+ days old at the pull).", "",
       "| week of | " + " | ".join(LABELS) + " |", "|---|" + "---|" * len(LABELS)]
data = {lab: load(lab) for lab in LABELS}
for w in weeks:
    cells = []
    for lab in LABELS:
        v = [x for t, x in data[lab] if w <= t < w + datetime.timedelta(days=7)]
        cells.append("%d/%d, %s" % (sum(x >= 1e6 for x in v), len(v), "{:,}".format(int(statistics.median(v)))) if v else "-")
    out.append("| %s | %s |" % (w.strftime("%d %b"), " | ".join(cells)))
with open(os.path.join(ROOT, "tables", "weekly_rates.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
