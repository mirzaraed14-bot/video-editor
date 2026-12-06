#!/usr/bin/env python3
"""series_stems.py: do repeated title formats (a 'series') carry a channel's hits? (theory book, 5 Dec 2026)

    python -I research/aw-theory-book-2026-12-05/tools/series_stems.py

Reads tables/<label>.tsv. Writes tables/series_stems.md. Matured Shorts (7+ days old at 2026-12-05 11:00 UTC), all listed.
A 'stem' is a fixed opening of the title, matched by the regex shown. Each stem row is compared with the channel's other Shorts
posted in the same span (first to last upload of the stem), so an era does not pass as a format effect.
"""
import datetime
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
STEMS = [("peakz", r"^the untold story", "The UNTOLD Story ..."),
         ("maygoescrazy", r"^pov:", "POV: ..."),
         ("wendy", r"^the sweetest", "The Sweetest ..."),
         ("wendy", r"^speed", "Speed ... (IShowSpeed kind acts)"),
         ("wendy", r"michael", "Michael / Michael Jackson ..."),
         ("bolt", r"^the day ", "The Day ..."),
         ("bolt", r"^(he|she|they) ", "He / She / They ..."),
         ("worstplayer", r"he-he", "HE-HE edit"),
         ("mjar", r"aura", "Aura ..."),
         ("ilovebasketball", r"^(when|can|what if) ", "When / Can / What if ..."),
         ("aw", r"^why ", "Why ..."),
         ("aw", r"michael jackson", "Michael Jackson ...")]


def load(label):
    rows = []
    with open(os.path.join(ROOT, "tables", label + ".tsv"), encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            if int(p[2]) <= 180 and (NOW - t).total_seconds() / 86400.0 >= 7:
                rows.append(dict(t=t, v=int(p[3]), title=p[6]))
    return rows


def cell(rr):
    if not rr:
        return "0 | - | - | -"
    v = [r["v"] for r in rr]
    return "%d | %d (%.0f%%) | %s | %s" % (len(v), sum(x >= 1e6 for x in v), 100.0 * sum(x >= 1e6 for x in v) / len(v),
                                           "{:,}".format(int(statistics.median(v))), "{:,}".format(sum(v)))


out = ["# Repeated title formats (series) and the 1M+ rate (source tables/<label>.tsv; matured Shorts, all listed)", "",
       "Each stem is compared with the same channel's other Shorts posted between the stem's first and last upload.", "",
       "| channel | stem (regex) | span | stem: n | 1M+ | median | total views | others in span: n | 1M+ | median | total views |",
       "|---|---|---|---|---|---|---|---|---|---|---|"]
for lab, pat, name in STEMS:
    rows = load(lab)
    ins = [r for r in rows if re.search(pat, r["title"].lower())]
    if not ins:
        continue
    lo, hi = min(r["t"] for r in ins), max(r["t"] for r in ins)
    oth = [r for r in rows if lo <= r["t"] <= hi and not re.search(pat, r["title"].lower())]
    out.append("| %s | %s (`%s`) | %s to %s | %s | %s |" % (lab, name, pat, lo.strftime("%Y-%m-%d"), hi.strftime("%Y-%m-%d"), cell(ins), cell(oth)))
# same subject, same span: Michael Jackson on wendy vs on aw, 2 Jul - 23 Oct 2026 (wendy's first to last MJ Short)
lo, hi = datetime.datetime(2026, 7, 2), datetime.datetime(2026, 10, 24)
out += ["", "## Same subject, same span: Michael Jackson Shorts, 2 Jul - 23 Oct 2026", "",
        "| channel | match | n | 1M+ | median | total views |", "|---|---|---|---|---|---|"]
for lab, pat in (("wendy", r"michael"), ("aw", r"michael jackson")):
    rr = [r for r in load(lab) if lo <= r["t"] < hi and re.search(pat, r["title"].lower())]
    out.append("| %s | `%s` | %s |" % (lab, pat, cell(rr)))
out += ["", "wendy's 12, oldest first:", ""]
for r in sorted([r for r in load("wendy") if re.search(r"michael", r["title"].lower())], key=lambda r: r["t"]):
    out.append("- %s | %s | %s" % (r["t"].strftime("%Y-%m-%d"), "{:,}".format(r["v"]), r["title"]))
with open(os.path.join(ROOT, "tables", "series_stems.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out))
