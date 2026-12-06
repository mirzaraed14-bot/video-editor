#!/usr/bin/env python3
"""label_sample.py: the rows a labelling agent tags by hand (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/label_sample.py

Reads tables/<label>.tsv. Writes tables/label_sample_<set>.tsv (set = A, B, C), one row per Short:
channel, group, rank, id, date, seconds, views, title. Competitors: the best 30 and worst 30 matured Shorts
of the last 180 days (matured = 7+ days old at 2026-12-05 11:00 UTC). AW: every matured Short from 2026-06-01,
and every 2024 Short.
"""
import datetime
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
SETS = {"A": ["bolt", "peakz", "wendy"], "B": ["hallofgame", "musicmedia", "ilovebasketball"], "C": ["aw"]}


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
            rows.append(dict(id=p[0], t=t, s=int(p[2]), v=int(p[3]), title=p[6], age=(NOW - t).total_seconds() / 86400.0))
    return [r for r in rows if r["s"] <= 180]


def main():
    for name, labels in SETS.items():
        out = ["channel\tgroup\trank\tid\tdate\tseconds\tviews\ttitle"]
        for lab in labels:
            sh = load(lab)
            if lab == "aw":
                groups = [("aw2026", sorted([r for r in sh if r["age"] >= 7 and r["t"] >= datetime.datetime(2026, 6, 1)], key=lambda r: -r["v"])),
                          ("aw2024", sorted([r for r in sh if r["t"].year == 2024], key=lambda r: -r["v"]))]
            else:
                rec = sorted([r for r in sh if 7 <= r["age"] < 187], key=lambda r: -r["v"])
                groups = [("top30", rec[:30]), ("bottom30", rec[-30:])]
            for g, rr in groups:
                for i, r in enumerate(rr, 1):
                    out.append("%s\t%s\t%d\t%s\t%s\t%d\t%d\t%s" % (lab, g, i, r["id"], r["t"].strftime("%Y-%m-%d"), r["s"], r["v"], r["title"]))
        with open(os.path.join(ROOT, "tables", "label_sample_%s.tsv" % name), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        print(name, len(out) - 1, "rows")


if __name__ == "__main__":
    main()
