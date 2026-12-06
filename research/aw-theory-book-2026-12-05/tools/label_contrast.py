#!/usr/bin/env python3
"""label_contrast.py: do the hand labels separate winners from losers inside a channel? (theory book, 5 Dec 2026)

    python -I research/aw-theory-book-2026-12-05/tools/label_contrast.py

Reads tables/labels_A.tsv, labels_B.tsv, labels_C.tsv (title-only labels by Sonnet workers, blind to views; codebook in
the agent briefs, repeated at the top of tables/label_contrast.md). Writes tables/label_contrast.md:
 - competitors: for every label value, how many of the top 30 and of the bottom 30 carry it
 - AW: for every label value, n, share at 1M+, share at 500K+, median views (aw2026 = matured Shorts from 2026-06-01; aw2024)
 - a pooled table over the six competitors
"""
import os
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["subject", "fame", "lane", "event", "feeling", "form", "stranger"]


def load():
    rows = []
    for s in "ABC":
        p = os.path.join(ROOT, "tables", "labels_%s.tsv" % s)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            head = f.readline().rstrip("\n").split("\t")
            for line in f:
                c = line.rstrip("\n").split("\t")
                if len(c) < len(head):
                    continue
                d = dict(zip(head, c))
                d["views"] = int(d["views"])
                rows.append(d)
    return rows


def main():
    rows = load()
    out = ["# Do title-level labels separate winners from losers inside a channel?", "",
           "**SUPERSEDED by tables/label_contrast2.md (5 Dec).** In this pass the rows were shown to the labellers in views order (top 30 then bottom 30), "
           "so rank could leak into the labels. The `form` and `stranger` columns here are NOT to be cited; the blind re-run replaced them.", "",
           "Source: tables/labels_A.tsv, labels_B.tsv, labels_C.tsv (hand labels from the TITLE ONLY, by Sonnet workers who did not see the views; "
           "sample from tools/label_sample.py: competitors = best 30 and worst 30 matured Shorts of the last 180 d; AW = every matured Short from "
           "2026-06-01 and every 2024 Short).", "",
           "Labels: subject (named / pronoun / role / thing / none); fame (mega / mid, named only); lane; event (kind-act, feat, comeback, confront, "
           "loss, wound, reveal, funny, nostalgia, other); feeling (touched, sad, shock, funny, hype, curious, mixed); form (open, statement, why-how, "
           "question, fragment); stranger (yes = the situation is clear and interesting to someone who knows nobody in the title).", "",
           "A title is not the video: these labels say what the Short PROMISES, not how it is cut.", ""]
    chans = []
    for r in rows:
        if r["channel"] not in chans:
            chans.append(r["channel"])
    comp = [c for c in chans if c != "aw"]
    for c in comp:
        rr = [r for r in rows if r["channel"] == c]
        top = [r for r in rr if r["group"] == "top30"]
        bot = [r for r in rr if r["group"] == "bottom30"]
        out += ["## %s: top 30 (median %s) vs bottom 30 (median %s)" % (c, "{:,}".format(int(statistics.median([r["views"] for r in top]))),
                                                                         "{:,}".format(int(statistics.median([r["views"] for r in bot])))), "",
                "| field | value | in top 30 | in bottom 30 | gap |", "|---|---|---|---|---|"]
        for f in FIELDS:
            vals = sorted({r[f] for r in rr})
            for v in vals:
                a, b = sum(r[f] == v for r in top), sum(r[f] == v for r in bot)
                if a + b >= 4:
                    out.append("| %s | %s | %d | %d | %+d |" % (f, v, a, b, a - b))
        out.append("")
    if comp:
        top = [r for r in rows if r["channel"] in comp and r["group"] == "top30"]
        bot = [r for r in rows if r["channel"] in comp and r["group"] == "bottom30"]
        out += ["## All competitors pooled: top %d vs bottom %d" % (len(top), len(bot)), "", "| field | value | in top | in bottom | gap |", "|---|---|---|---|---|"]
        for f in FIELDS:
            for v in sorted({r[f] for r in top + bot}):
                a, b = sum(r[f] == v for r in top), sum(r[f] == v for r in bot)
                out.append("| %s | %s | %d | %d | %+d |" % (f, v, a, b, a - b))
        out.append("")
        narr = [c for c in comp if c in ("bolt", "peakz", "wendy")]
        if narr:
            top = [r for r in rows if r["channel"] in narr and r["group"] == "top30"]
            bot = [r for r in rows if r["channel"] in narr and r["group"] == "bottom30"]
            out += ["## Story channels pooled (bolt, peakz, wendy): top %d vs bottom %d" % (len(top), len(bot)), "",
                    "| field | value | in top | in bottom | gap |", "|---|---|---|---|---|"]
            for f in FIELDS:
                for v in sorted({r[f] for r in top + bot}):
                    a, b = sum(r[f] == v for r in top), sum(r[f] == v for r in bot)
                    out.append("| %s | %s | %d | %d | %+d |" % (f, v, a, b, a - b))
            out.append("")
    for g in ("aw2026", "aw2024"):
        rr = [r for r in rows if r["channel"] == "aw" and r["group"] == g]
        if not rr:
            continue
        out += ["## AW %s: n %d, 1M+ %d, 500K+ %d, median %s" % (g, len(rr), sum(r["views"] >= 1e6 for r in rr), sum(r["views"] >= 5e5 for r in rr),
                                                                 "{:,}".format(int(statistics.median([r["views"] for r in rr])))), "",
                "| field | value | n | 1M+ | 500K+ | median views |", "|---|---|---|---|---|---|"]
        for f in FIELDS:
            for v in sorted({r[f] for r in rr}):
                x = [r["views"] for r in rr if r[f] == v]
                out.append("| %s | %s | %d | %d (%.0f%%) | %d (%.0f%%) | %s |" % (f, v, len(x), sum(k >= 1e6 for k in x), 100.0 * sum(k >= 1e6 for k in x) / len(x),
                                                                              sum(k >= 5e5 for k in x), 100.0 * sum(k >= 5e5 for k in x) / len(x),
                                                                              "{:,}".format(int(statistics.median(x)))))
        out.append("")
    # label mix: what share of each channel's sample is each event / feeling (so AW's mix can be set beside the others)
    out += ["## Mix: share of each sample by event and by feeling", ""]
    groups = [(c, [r for r in rows if r["channel"] == c]) for c in comp] + [(g, [r for r in rows if r["channel"] == "aw" and r["group"] == g]) for g in ("aw2026", "aw2024")]
    groups = [(n, rr) for n, rr in groups if rr]
    for f in ("event", "feeling", "subject", "stranger", "form"):
        vals = sorted({r[f] for n, rr in groups for r in rr})
        out += ["| %s | " % f + " | ".join(n for n, rr in groups) + " |", "|---|" + "---|" * len(groups)]
        for v in vals:
            out.append("| %s | " % v + " | ".join("%.0f%%" % (100.0 * sum(r[f] == v for r in rr) / len(rr)) for n, rr in groups) + " |")
        out.append("")
    with open(os.path.join(ROOT, "tables", "label_contrast.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("rows", len(rows), "channels", chans, "lines", len(out))


if __name__ == "__main__":
    main()
