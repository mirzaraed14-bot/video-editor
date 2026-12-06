#!/usr/bin/env python3
"""block1_pool.py: the candidate pool for Block 1 (ten one-act Michael Jackson Shorts). Theory book, 5 Dec 2026.

    python -I research/aw-theory-book-2026-12-05/tools/block1_pool.py

Reads tables/chrisstory.tsv and tables/wendy.tsv (pulled 5 Dec 2026). Lists every Michael Jackson-titled Short on those two
channels (title matches michael|jackson|mj|moonwalk), newest first, with views. The last column is filled ONLY where a named
file on disk records a first-party telling (Michael's own voice) or our own earlier Short; everything else says 'not searched'.
Writes tables/block1_pool.md.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(r"michael|jackson|\bmj\b|moonwalk", re.I)
PHM = "Private Home Movies (FOX 2003), on disk at E:/Bullshit Folder/Henry/, 1440x1080"
NOTE = {
    "B-veZQM3JZk": "PICK 1 today. His own telling: " + PHM + " 3076-3134 s; ITN 1988 news film on disk (research/aw-mj-2026-11-17/pass2/dl/6B7cvRRMKF4/). Killed twice in our files: MJ-IDEAS.md:86 (5 Sep) and CLAIMS.md:81 (17 Nov)",
    "NKuSxLuSmgo": "PICK 2 today. His own telling and the home video of it: " + PHM + " 1296-1492 s. Rated 5.5 'Low' in MJ-IDEAS.md:82-83 (5 Sep); the line is in our 566,356 Short N8t8ur5m88k (15 Aug)",
    "bKnN2vZIR7E": "His own telling: " + PHM + " 7:22-8:00 (MJ-IDEAS.md entry 7). Our birthday Short already used this lane",
    "VyFTT4-5Dd0": "His own telling of the hospital visits: " + PHM + " 52:47-54:09 (MJ-IDEAS.md entry 8). Text sequence exists: research/aw-mj-2026-12-04/SEQ-hospitals-v3.md (children on frame: his call)",
    "Cr24l7LmD90": "Same source as the row for VyFTT4-5Dd0 (hospital visits, PHM 52:47-54:09)",
    "XOqAu2SGCGM": "Possibly the Budapest boy (PHM 52:47-54:09); not confirmed that it is the same story",
    "mnglJvoP78A": "Facts: accident and burn center confirmed, the $1.5M gift disputed (notes/PITCH-FACTS.md story 4). Our Burnt Hair Short y1U-1Q8zGas did 101,220 (8 Nov)",
    "8abesXsV1Uo": "Our Burnt Hair Short y1U-1Q8zGas did 101,220 (8 Nov)",
    "fIUzWmAw1Xs": "Facts: NO source found for 'he stopped security' (notes/PITCH-FACTS.md story 3). Do not copy as told",
    "EatYxA1eHJ8": "Facts: the clip exists, concert and date not found (notes/PITCH-FACTS.md story 5)",
    "9-xsA7xchrY": "research/aw-mj-2026-11-23/README.md:53: its comments say it 'never happened' (mall footage)",
    "ssIqwPqKaGA": "Our BEST Dad Short used this lane",
    "Qg71kHkZi3k": "Our BEST Dad Short used this lane",
}


def load(lab):
    rows = []
    with open(os.path.join(ROOT, "tables", lab + ".tsv"), encoding="utf-8") as f:
        head = f.readline().strip()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 7 and p[3] and PAT.search(p[6]):
                rows.append((p[1][:10], int(p[2]), int(p[3]), p[0], p[6]))
    return head, rows


out = ["# Block 1 pool: every Michael Jackson Short on Chris Story and Wholesome Wendy (source tables/chrisstory.tsv, tables/wendy.tsv, pulled 5 Dec 2026)", "",
       "Newest first. Views are as pulled on 5 Dec 2026. None of these Shorts was watched (YouTube downloads were blocked on 5 Dec).",
       "The last column is filled only where a named file on disk records a first-party telling or our own earlier Short; 'not searched' means nobody has looked yet, not that no source exists.", ""]
total = 0
for lab, name in (("chrisstory", "Chris Story"), ("wendy", "Wholesome Wendy")):
    head, rows = load(lab)
    rows.sort(key=lambda r: r[0], reverse=True)
    m1 = sum(1 for r in rows if r[2] >= 1000000)
    m5 = sum(1 for r in rows if r[2] >= 500000)
    out += ["## %s: %d Michael Jackson Shorts listed, %d at 1M+, %d at 500K+" % (name, len(rows), m1, m5), "",
            "`%s`" % head, "",
            "| date | s | views | id | title | first-party source or our history (named file) |", "|---|---|---|---|---|---|"]
    for d, s, v, i, t in rows:
        out.append("| %s | %d | %s | `%s` | %s | %s |" % (d, s, "{:,}".format(v), i, t.replace("|", "/"), NOTE.get(i, "not searched")))
    out.append("")
    total += len(rows)
out.append("Rows in all: %d." % total)
with open(os.path.join(ROOT, "tables", "block1_pool.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("rows", total)
