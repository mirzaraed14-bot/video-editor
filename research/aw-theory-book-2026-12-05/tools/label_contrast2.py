#!/usr/bin/env python3
"""label_contrast2.py: pass-2 labels (shuffled, no views shown) against views (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/label_contrast2.py

Reads tables/labels2_<A|B|C>.tsv (labels) and tables/label_sample_<A|B|C>.tsv (group, rank, date, views).
Writes tables/label_contrast2.md:
 1. agreement between pass 1 and pass 2 on the fields both passes have (a reliability check)
 2. competitors: every label value, count in the top 30 vs the bottom 30, per channel and pooled
 3. AW: every label value with n, 1M+, 500K+, median; 2026 split into Jun-Jul and Aug-Dec; 2024
 4. the mix of each sample (what each channel promises)
"""
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["subject", "fame", "lane", "event", "feeling", "outcome_told", "watchable", "stranger"]


def tsv(name):
    p = os.path.join(ROOT, "tables", name)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        return [dict(zip(head, line.rstrip("\n").split("\t"))) for line in f if line.strip()]


def stat(x):
    return "%d | %d (%.0f%%) | %d (%.0f%%) | %s" % (len(x), sum(k >= 1e6 for k in x), 100.0 * sum(k >= 1e6 for k in x) / len(x),
                                                   sum(k >= 5e5 for k in x), 100.0 * sum(k >= 5e5 for k in x) / len(x),
                                                   "{:,}".format(int(statistics.median(x))))


def main():
    rows, agree = [], {}
    for s in "ABC":
        meta = {r["id"]: r for r in tsv("label_sample_%s.tsv" % s)}
        old = {r["id"]: r for r in tsv("labels_%s.tsv" % s)}
        for r in tsv("labels2_%s.tsv" % s):
            m = meta[r["id"]]
            r.update(group=m["group"], views=int(m["views"]), date=m["date"], seconds=int(m["seconds"]))
            rows.append(r)
            o = old.get(r["id"])
            if o:
                for f in ("subject", "lane", "event", "feeling", "stranger"):
                    a = agree.setdefault(f, [0, 0])
                    a[1] += 1
                    a[0] += (o[f] == r[f])
    out = ["# Pass-2 labels against views (labels made from the TITLE ONLY, rows shuffled, no views shown to the labeller)", "",
           "Sources: tables/labels2_A.tsv, labels2_B.tsv, labels2_C.tsv (labels); tables/label_sample_*.tsv (views, group, date). "
           "Competitors = best 30 and worst 30 matured Shorts of the last 180 d. AW = every matured Short from 2026-06-01, and every 2024 Short.", "",
           "Fields: subject, fame, lane, event, feeling, outcome_told (does the title already say how it ended), watchable (an event that happened on camera "
           "vs something that has to be told), stranger (clear and interesting to someone who knows nobody in the title).", "",
           "A title is not the video: these labels say what a Short PROMISES.", "",
           "READING RULES (added 5 Dec after the advisor review): (1) Noise floor: a top-vs-bottom gap counts only at 8 or more for 30 vs 30, "
           "13 or more for 90 vs 90, 19 or more for 180 vs 180. (2) The `event` label agreed only 75% between the two passes, so read event gaps with care. "
           "(3) Era confound: wendy's bottom 30 are 24 November + 6 October uploads (her November collapse), peakz's bottom 30 hold 14 June uploads, "
           "bolt's top 30 hold 16 November uploads, musicmedia's bottom 30 hold 13 November uploads: for those channels a top-vs-bottom gap can be an era, not a cause. "
           "(4) The mix table (section 4) is the share of each channel's 60 sampled Shorts (best 30 + worst 30), not of all its uploads.", "",
           "## 1. Agreement between pass 1 (rows in views order) and pass 2 (shuffled)", "", "| field | same label | of | share |", "|---|---|---|---|"]
    for f, (a, n) in agree.items():
        out.append("| %s | %d | %d | %.0f%% |" % (f, a, n, 100.0 * a / n))
    comp = []
    for r in rows:
        if r["channel"] != "aw" and r["channel"] not in comp:
            comp.append(r["channel"])
    out += ["", "## 2. Competitors: top 30 vs bottom 30", ""]
    sets = [(c, [c]) for c in comp] + [("story channels pooled (bolt, peakz, wendy)", ["bolt", "peakz", "wendy"]),
                                      ("clip channels pooled (hallofgame, musicmedia, ilovebasketball)", ["hallofgame", "musicmedia", "ilovebasketball"]),
                                      ("all six pooled", comp)]
    for name, chs in sets:
        top = [r for r in rows if r["channel"] in chs and r["group"] == "top30"]
        bot = [r for r in rows if r["channel"] in chs and r["group"] == "bottom30"]
        if not top:
            continue
        out += ["### %s: top %d vs bottom %d" % (name, len(top), len(bot)), "", "| field | value | in top | in bottom | gap |", "|---|---|---|---|---|"]
        for f in FIELDS:
            for v in sorted({r[f] for r in top + bot}):
                a, b = sum(r[f] == v for r in top), sum(r[f] == v for r in bot)
                if a + b >= 3:
                    out.append("| %s | %s | %d | %d | %+d |" % (f, v, a, b, a - b))
        out.append("")
    aw = [r for r in rows if r["channel"] == "aw"]
    parts = [("AW 2026, Jun-Jul (matured)", [r for r in aw if r["group"] == "aw2026" and r["date"] < "2026-08-01"]),
             ("AW 2026, Aug - 28 Nov (matured)", [r for r in aw if r["group"] == "aw2026" and r["date"] >= "2026-08-01"]),
             ("AW 2026, all from 1 Jun (matured)", [r for r in aw if r["group"] == "aw2026"]),
             ("AW 2024", [r for r in aw if r["group"] == "aw2024"])]
    out += ["## 3. AW: each label value against views", ""]
    for name, rr in parts:
        if not rr:
            continue
        out += ["### %s: n %s" % (name, stat([r["views"] for r in rr]).replace(" | ", ", 1M+ ", 1).replace(" | ", ", 500K+ ", 1).replace(" | ", ", median ", 1)), "",
                "| field | value | n | 1M+ | 500K+ | median views |", "|---|---|---|---|---|---|"]
        for f in FIELDS:
            for v in sorted({r[f] for r in rr}):
                out.append("| %s | %s | %s |" % (f, v, stat([r["views"] for r in rr if r[f] == v])))
        out.append("")
    out += ["## 4. Mix: what share of each sample carries each label", ""]
    groups = [(c, [r for r in rows if r["channel"] == c]) for c in comp] + [(n.split(",")[0] + ("" if "all" not in n and "Jun" not in n and "Aug" not in n else n[7:].split(" (")[0]), rr) for n, rr in parts]
    groups = [(n, rr) for n, rr in groups if rr]
    for f in ("event", "feeling", "subject", "fame", "outcome_told", "watchable", "stranger"):
        vals = sorted({r[f] for n, rr in groups for r in rr})
        out += ["| %s | " % f + " | ".join(n for n, rr in groups) + " |", "|---|" + "---|" * len(groups)]
        for v in vals:
            out.append("| %s | " % v + " | ".join("%.0f%%" % (100.0 * sum(r[f] == v for r in rr) / len(rr)) for n, rr in groups) + " |")
        out.append("")
    with open(os.path.join(ROOT, "tables", "label_contrast2.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("rows", len(rows), "lines", len(out))


if __name__ == "__main__":
    main()
