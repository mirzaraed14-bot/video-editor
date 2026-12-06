#!/usr/bin/env python3
"""label_blind.py: the same sample as label_sample.py, shuffled and stripped of views, group, rank and date (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/label_blind.py

The first labelling pass (tables/labels_A/B/C.tsv) kept the rows in views order, so a labeller could guess rank from position.
This writes tables/label_blind_<A|B|C>.tsv (columns: n, channel, id, title) in a fixed random order, so pass 2 is blind for real.
"""
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for s, seed in (("A", 11), ("B", 22), ("C", 33)):
    rows = []
    with open(os.path.join(ROOT, "tables", "label_sample_%s.tsv" % s), encoding="utf-8") as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            rows.append((p[0], p[3], p[7]))
    random.Random(seed).shuffle(rows)
    with open(os.path.join(ROOT, "tables", "label_blind_%s.tsv" % s), "w", encoding="utf-8", newline="\n") as f:
        f.write("n\tchannel\tid\ttitle\n")
        for i, (c, vid, t) in enumerate(rows, 1):
            f.write("%d\t%s\t%s\t%s\n" % (i, c, vid, t))
    print(s, len(rows))
