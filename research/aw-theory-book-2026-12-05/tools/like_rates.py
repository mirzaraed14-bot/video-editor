#!/usr/bin/env python3
"""like_rates.py: likes and comments per view, by channel and by views band (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/like_rates.py

Reads tables/<label>.tsv. Writes tables/like_rates.md. Matured Shorts of the last 180 d (7-187 days old at 2026-12-05 11:00 UTC);
AW also by era. Public like counts only; a like is one viewer's choice, so likes per 100 views is a rough 'did they care' reading.
"""
import datetime
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
ORDER = ["aw", "bolt", "peakz", "wendy", "musicmedia", "hallofgame", "ilovebasketball", "maygoescrazy", "frankiebasket", "bzclips", "mrpottah", "lumosfx", "mjar", "worstplayer", "zack"]


def load(label):
    rows = []
    with open(os.path.join(ROOT, "tables", label + ".tsv"), encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3] or not p[4]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            v = int(p[3])
            if int(p[2]) <= 180 and v > 0:
                rows.append(dict(t=t, v=v, l=int(p[4]), c=int(p[5] or 0), age=(NOW - t).total_seconds() / 86400.0))
    return rows


def lk(rr):
    return "%.2f" % statistics.median([100.0 * r["l"] / r["v"] for r in rr]) if rr else "-"


def cm(rr):
    return "%.1f" % statistics.median([10000.0 * r["c"] / r["v"] for r in rr]) if rr else "-"


out = ["# Likes per 100 views and comments per 10,000 views (medians; source tables/<label>.tsv)", "",
       "Matured Shorts of the last 180 d. Bands by views. A dash = no Shorts in the band.", "",
       "| label | n | likes/100, all | under 100K | 100K-1M | 1M+ | comments/10K, all | under 100K | 1M+ |", "|---|---|---|---|---|---|---|---|---|"]
for lab in ORDER:
    rr = [r for r in load(lab) if 7 <= r["age"] < 187]
    lo, mid, hi = [r for r in rr if r["v"] < 1e5], [r for r in rr if 1e5 <= r["v"] < 1e6], [r for r in rr if r["v"] >= 1e6]
    out.append("| %s | %d | %s | %s (n %d) | %s (n %d) | %s (n %d) | %s | %s | %s |" % (lab, len(rr), lk(rr), lk(lo), len(lo), lk(mid), len(mid), lk(hi), len(hi), cm(rr), cm(lo), cm(hi)))
aw = load("aw")
out += ["", "## AW by era (all matured Shorts)", "", "| era | n | likes/100, all | under 100K | 100K-1M | 1M+ | comments/10K, all |", "|---|---|---|---|---|---|---|"]
for name, fn in (("2024", lambda r: r["t"].year == 2024), ("2025", lambda r: r["t"].year == 2025),
                 ("2026 Jan-Jul", lambda r: r["t"].year == 2026 and r["t"].month <= 7), ("2026 Aug - 28 Nov", lambda r: r["t"].year == 2026 and r["t"].month >= 8)):
    rr = [r for r in aw if fn(r) and r["age"] >= 7]
    lo, mid, hi = [r for r in rr if r["v"] < 1e5], [r for r in rr if 1e5 <= r["v"] < 1e6], [r for r in rr if r["v"] >= 1e6]
    out.append("| %s | %d | %s | %s (n %d) | %s (n %d) | %s (n %d) | %s |" % (name, len(rr), lk(rr), lk(lo), len(lo), lk(mid), len(mid), lk(hi), len(hi), cm(rr)))
with open(os.path.join(ROOT, "tables", "like_rates.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
