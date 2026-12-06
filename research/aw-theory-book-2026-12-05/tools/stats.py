#!/usr/bin/env python3
"""stats.py: hit-rate tables from tables/<label>.tsv (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/stats.py <label> [<label> ...]

Reads only the TSVs written by pull_channel.py. Writes tables/stats_<label>.md per channel and prints one summary row each.
"Short" = 180 s or less (the API gives no aspect ratio). "Matured" = published 7+ days before the pull.
Windows are counted back from NOW_UTC (the pull day).
"""
import datetime
import os
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)  # 5 Dec 2026 ~16:00 PKT = 11:00 UTC, the pull time


def load(label):
    rows = []
    with open(os.path.join(ROOT, "tables", label + ".tsv"), encoding="utf-8") as f:
        head = f.readline().strip()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            rows.append(dict(id=p[0], t=t, s=int(p[2]), v=int(p[3]), l=int(p[4] or 0), c=int(p[5] or 0), title=p[6],
                             age=(NOW - t).total_seconds() / 86400.0))
    return head, rows


def pct(n, d):
    return "%d/%d (%.0f%%)" % (n, d, 100.0 * n / d) if d else "0/0"


def block(rows):
    v = [r["v"] for r in rows]
    if not v:
        return None
    return dict(n=len(v), m1=sum(1 for x in v if x >= 1000000), k500=sum(1 for x in v if x >= 500000),
                k100=sum(1 for x in v if x >= 100000), med=int(statistics.median(v)), mean=int(statistics.mean(v)),
                p25=int(statistics.quantiles(v, n=4)[0]) if len(v) > 3 else min(v),
                p75=int(statistics.quantiles(v, n=4)[2]) if len(v) > 3 else max(v), total=sum(v))


def fmt(b):
    if not b:
        return "| 0 | - | - | - | - | - | - |"
    return "| %d | %s | %s | %s | %s | %s | %s |" % (b["n"], pct(b["m1"], b["n"]), pct(b["k500"], b["n"]),
                                                  pct(b["k100"], b["n"]), "{:,}".format(b["med"]),
                                                  "{:,}".format(b["p25"]) + " - " + "{:,}".format(b["p75"]),
                                                  "{:,}".format(b["total"]))


def main():
    for label in sys.argv[1:]:
        head, rows = load(label)
        shorts = [r for r in rows if r["s"] <= 180]
        mat = [r for r in shorts if r["age"] >= 7]
        out = ["# %s: hit rates (source tables/%s.tsv)" % (label, label), "", "`%s`" % head.lstrip("# "), "",
               "Shorts = 180 s or less. Matured = 7+ days old at the pull (NOW = %s UTC). Uploads listed: %d, Shorts: %d, "
               "over 180 s: %d." % (NOW.strftime("%Y-%m-%d %H:%M"), len(rows), len(shorts), len(rows) - len(shorts)), "",
               "## Hit rate by window (matured Shorts only)", "",
               "| Window | n | >= 1M | >= 500K | >= 100K | median | p25 - p75 | total views |", "|---|---|---|---|---|---|---|---|"]
        summ = {}
        for name, lo, hi in (("last 30 d (7-37 d old)", 7, 37), ("last 90 d (7-97 d old)", 7, 97),
                             ("last 180 d", 7, 187), ("last 365 d", 7, 372), ("all listed", 7, 100000)):
            b = block([r for r in mat if lo <= r["age"] < hi])
            summ[name] = b
            out.append("| %s %s" % (name, fmt(b)))
        # cadence
        out += ["", "## Cadence (all Shorts, by upload month)", "", "| Month | Shorts posted | >= 1M | >= 500K | median |", "|---|---|---|---|---|"]
        months = {}
        for r in shorts:
            months.setdefault(r["t"].strftime("%Y-%m"), []).append(r)
        for m in sorted(months, reverse=True)[:14]:
            b = block(months[m])
            out.append("| %s | %d | %d | %d | %s |" % (m, b["n"], b["m1"], b["k500"], "{:,}".format(b["med"])))
        # posting hour (UTC) and weekday, last 180 d
        recent = [r for r in mat if r["age"] < 187]
        out += ["", "## Posting hour (UTC) and weekday, matured Shorts of the last 180 d", "", "| Hour UTC | n | median views |", "|---|---|---|"]
        hours = {}
        for r in recent:
            hours.setdefault(r["t"].hour, []).append(r["v"])
        for h in sorted(hours):
            out.append("| %02d | %d | %s |" % (h, len(hours[h]), "{:,}".format(int(statistics.median(hours[h])))))
        out += ["", "| Weekday | n | median views |", "|---|---|---|"]
        days = {}
        for r in recent:
            days.setdefault(r["t"].weekday(), []).append(r["v"])
        for d in sorted(days):
            out.append("| %s | %d | %s |" % ("Mon Tue Wed Thu Fri Sat Sun".split()[d], len(days[d]), "{:,}".format(int(statistics.median(days[d])))))
        # length buckets
        out += ["", "## Length, matured Shorts of the last 180 d", "", "| Seconds | n | >= 1M | median views |", "|---|---|---|---|"]
        for lo, hi in ((0, 20), (20, 30), (30, 40), (40, 50), (50, 61), (61, 181)):
            rr = [r for r in recent if lo <= r["s"] < hi]
            if rr:
                b = block(rr)
                out.append("| %d-%d | %d | %s | %s |" % (lo, hi - 1, b["n"], pct(b["m1"], b["n"]), "{:,}".format(b["med"])))
        # top / bottom 20
        for name, key, rev in (("Best 20", lambda r: r["v"], True), ("Worst 20", lambda r: r["v"], False)):
            out += ["", "## %s matured Shorts of the last 180 d" % name, "", "| views | likes | comments | s | published UTC | id | title |", "|---|---|---|---|---|---|---|"]
            for r in sorted(recent, key=key, reverse=rev)[:20]:
                out.append("| %s | %s | %s | %d | %s | %s | %s |" % ("{:,}".format(r["v"]), "{:,}".format(r["l"]), "{:,}".format(r["c"]), r["s"],
                                                                 r["t"].strftime("%Y-%m-%d %H:%M"), r["id"], r["title"].replace("|", "/")))
        with open(os.path.join(ROOT, "tables", "stats_%s.md" % label), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        b90, b30, ball = summ["last 90 d (7-97 d old)"], summ["last 30 d (7-37 d old)"], summ["all listed"]
        print("%-12s shorts %4d | 90d: n %3s, >=1M %s, >=500K %s, median %s | 30d: n %s, >=1M %s, median %s" % (
            label, len(shorts), b90["n"] if b90 else 0, pct(b90["m1"], b90["n"]) if b90 else "-", pct(b90["k500"], b90["n"]) if b90 else "-",
            "{:,}".format(b90["med"]) if b90 else "-", b30["n"] if b30 else 0, pct(b30["m1"], b30["n"]) if b30 else "-",
            "{:,}".format(b30["med"]) if b30 else "-"))


if __name__ == "__main__":
    main()
