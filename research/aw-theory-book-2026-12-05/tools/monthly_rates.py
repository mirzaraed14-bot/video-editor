#!/usr/bin/env python3
"""monthly_rates.py: 1M+ rate by upload month for every pulled channel (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/monthly_rates.py

Reads tables/<label>.tsv. Writes tables/monthly_rates.md. Matured Shorts only (7+ days old at 2026-12-05 11:00 UTC,
180 s or less). Each cell: 1M+ count / Shorts posted (rate), median views. November 2026 covers 1-28 Nov only.
A second block does the same for Shorts whose title names Michael Jackson, on the channels that post him.
"""
import datetime
import glob
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
MONTHS = ["2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]
MJ = r"michael|jackson|\bmj\b|moonwalk"


def load(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            if int(p[2]) <= 180 and (NOW - t).total_seconds() / 86400.0 >= 7:
                rows.append(dict(m=t.strftime("%Y-%m"), v=int(p[3]), title=p[6]))
    return rows


def cell(rr):
    if not rr:
        return "-"
    v = [r["v"] for r in rr]
    k = sum(x >= 1e6 for x in v)
    return "%d/%d (%.0f%%), %s" % (k, len(v), 100.0 * k / len(v), "{:,}".format(int(statistics.median(v))))


labels = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "tables", "*.tsv"))
                if not os.path.basename(p).startswith(("pitch_", "aw_tagged", "blind", "label")))
out = ["# 1M+ rate by upload month, every pulled channel (source tables/<label>.tsv; matured Shorts only)", "",
       "Cell = Shorts at 1M+ / Shorts posted (rate), median views. November 2026 = 1-28 Nov (7+ days old at the pull).", "",
       "| channel | " + " | ".join(MONTHS) + " |", "|---|" + "---|" * len(MONTHS)]
data = {}
for lab in labels:
    try:
        rows = load(os.path.join(ROOT, "tables", lab + ".tsv"))
    except Exception:
        continue
    if not rows:
        continue
    data[lab] = rows
    out.append("| %s | %s |" % (lab, " | ".join(cell([r for r in rows if r["m"] == m]) for m in MONTHS)))
out += ["", "## Only Shorts whose title names Michael Jackson (regex `%s`)" % MJ, "",
        "| channel | " + " | ".join(MONTHS) + " |", "|---|" + "---|" * len(MONTHS)]
for lab in labels:
    rows = [r for r in data.get(lab, []) if re.search(MJ, r["title"].lower())]
    if len(rows) >= 10:
        out.append("| %s | %s |" % (lab, " | ".join(cell([r for r in rows if r["m"] == m]) for m in MONTHS)))
with open(os.path.join(ROOT, "tables", "monthly_rates.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
