#!/usr/bin/env python3
"""aw_lanes.py: AW's own Shorts by lane, era, length, title form and posting hour (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/aw_lanes.py

Reads tables/aw.tsv only. Writes tables/aw_lanes.md and tables/aw_tagged.tsv. Lanes are tagged from title keywords
(the keyword lists are in this file, so every tag can be checked). "Matured" = 7+ days old at the pull.
"""
import datetime
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)

LANES = [
    ("MJ", r"michael jackson|jackson|jaafar|\bmj\b|moonwalk"),
    ("HP", r"harry potter|radcliffe|oldman|sirius|snape|bonnie wright|ginny|hagrid|felton|emma watson|rickman|hogwarts|malfoy"),
    ("GTA", r"\bgta\b|nick ?eh ?30"),
    ("Speed", r"ishowspeed|\bspeed\b"),
    ("Bodybuilding", r"olympia|nick walker|cbum|bumstead|ronnie coleman|levrone|lunsford|fitzwater|bodybuild|flex wheeler|arnold"),
    ("SharkTank/business", r"shark ?tank|sales|salesman|billionaire|millionaire|entrepreneur|business|investor|deal\b|wolf of wall|scam|ceo|founder|pitch"),
]


def lane(title):
    t = title.lower()
    for name, pat in LANES:
        if re.search(pat, t):
            return name
    return "Other"


def med(v):
    return int(statistics.median(v)) if v else 0


def row(name, rr):
    v = [r["v"] for r in rr]
    if not v:
        return "| %s | 0 | - | - | - | - |" % name
    return "| %s | %d | %d (%.0f%%) | %d (%.0f%%) | %s | %s |" % (
        name, len(v), sum(x >= 1e6 for x in v), 100.0 * sum(x >= 1e6 for x in v) / len(v),
        sum(x >= 5e5 for x in v), 100.0 * sum(x >= 5e5 for x in v) / len(v), "{:,}".format(med(v)), "{:,}".format(sum(v)))


HEAD = ["| Group | n | >= 1M | >= 500K | median | total views |", "|---|---|---|---|---|---|"]


def main():
    rows = []
    with open(os.path.join(ROOT, "tables", "aw.tsv"), encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            rows.append(dict(id=p[0], t=t, s=int(p[2]), v=int(p[3]), l=int(p[4] or 0), c=int(p[5] or 0), title=p[6],
                             age=(NOW - t).total_seconds() / 86400.0, lane=lane(p[6])))
    sh = [r for r in rows if r["s"] <= 180]
    mat = [r for r in sh if r["age"] >= 7]
    with open(os.path.join(ROOT, "tables", "aw_tagged.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("id\tpublishedAt_utc\tseconds\tviews\tlikes\tcomments\tlane\tmatured\ttitle\n")
        for r in sh:
            f.write("%s\t%s\t%d\t%d\t%d\t%d\t%s\t%s\t%s\n" % (r["id"], r["t"].strftime("%Y-%m-%dT%H:%M:%SZ"), r["s"], r["v"], r["l"], r["c"],
                                                         r["lane"], "yes" if r["age"] >= 7 else "no", r["title"]))
    out = ["# AW Shorts by lane, era, length, title and hour (source tables/aw.tsv, tags in tables/aw_tagged.tsv)", "",
           "Shorts = 180 s or less: %d. Matured (7+ days old at the pull, 5 Dec 2026 11:00 UTC): %d. Lanes come from title keywords "
           "(tools/aw_lanes.py)." % (len(sh), len(mat)), ""]

    eras = [("2024 (all)", lambda r: r["t"].year == 2024), ("2025 (all)", lambda r: r["t"].year == 2025),
            ("2026 Jan-Apr", lambda r: r["t"].year == 2026 and r["t"].month <= 4),
            ("2026 May-Jul", lambda r: r["t"].year == 2026 and 5 <= r["t"].month <= 7),
            ("2026 Aug-Sep", lambda r: r["t"].year == 2026 and 8 <= r["t"].month <= 9),
            ("2026 Oct 1 - Nov 16", lambda r: datetime.datetime(2026, 10, 1) <= r["t"] < datetime.datetime(2026, 11, 17)),
            ("Gary Oldman (17 Nov)", lambda r: r["id"] == "avDFJMLKFxw"),
            ("After Oldman, matured (17-28 Nov)", lambda r: r["t"] > datetime.datetime(2026, 11, 17, 2) and r["age"] >= 7),
            ("After Oldman, under 7 days old", lambda r: r["age"] < 7)]
    out += ["## 1. By era (all Shorts in the era, matured or not as labelled)", ""] + HEAD
    for name, fn in eras:
        out.append(row(name, [r for r in sh if fn(r)]))

    out += ["", "## 2. By lane and era (matured Shorts)", ""]
    for ename, fn in (("2024", lambda r: r["t"].year == 2024), ("2025", lambda r: r["t"].year == 2025),
                      ("2026 Jan-Jul", lambda r: r["t"].year == 2026 and r["t"].month <= 7),
                      ("2026 Aug - 5 Dec", lambda r: r["t"].year == 2026 and r["t"].month >= 8)):
        out += ["### %s" % ename, ""] + HEAD
        for ln in [x[0] for x in LANES] + ["Other"]:
            rr = [r for r in mat if fn(r) and r["lane"] == ln]
            if rr:
                out.append(row(ln, rr))
        out.append("")

    out += ["## 3. The MJ lane over time (every MJ Short, by month)", ""] + HEAD
    months = sorted({r["t"].strftime("%Y-%m") for r in sh if r["lane"] == "MJ"})
    for m in months:
        out.append(row(m, [r for r in sh if r["lane"] == "MJ" and r["t"].strftime("%Y-%m") == m]))
    out += ["", "MJ Shorts in order (oldest first): running count and views", "", "| # | date | views | s | title |", "|---|---|---|---|---|"]
    for i, r in enumerate(sorted([r for r in sh if r["lane"] == "MJ"], key=lambda r: r["t"]), 1):
        out.append("| %d | %s | %s | %d | %s |" % (i, r["t"].strftime("%Y-%m-%d"), "{:,}".format(r["v"]), r["s"], r["title"].replace("|", "/")))

    out += ["", "## 4. Length (matured Shorts)", ""]
    for ename, fn in (("2024", lambda r: r["t"].year == 2024), ("2025", lambda r: r["t"].year == 2025),
                      ("2026 Jan-Jul", lambda r: r["t"].year == 2026 and r["t"].month <= 7),
                      ("2026 Aug - 5 Dec", lambda r: r["t"].year == 2026 and r["t"].month >= 8)):
        out += ["### %s" % ename, ""] + HEAD
        for lo, hi in ((0, 30), (30, 40), (40, 50), (50, 61), (61, 181)):
            rr = [r for r in mat if fn(r) and lo <= r["s"] < hi]
            if rr:
                out.append(row("%d-%d s" % (lo, hi - 1), rr))
        ss = [r["s"] for r in mat if fn(r)]
        out += ["", "Median length: %d s (n %d)." % (med(ss), len(ss)), ""]

    out += ["## 5. Title form (matured Shorts, 2026 Aug - 5 Dec)", ""] + HEAD
    late = [r for r in mat if r["t"] >= datetime.datetime(2026, 8, 1)]
    tests = [("starts with Why/How/What", lambda r: re.match(r"(why|how|what)\b", r["title"].lower())),
             ("does not start with Why/How/What", lambda r: not re.match(r"(why|how|what)\b", r["title"].lower())),
             ("has the broken heart", lambda r: "\U0001F494" in r["title"]),
             ("no broken heart", lambda r: "\U0001F494" not in r["title"]),
             ("has a happy-tears / heart emoji (no broken heart)", lambda r: "\U0001F494" not in r["title"] and re.search("[\U0001F979\U0001F496❤]", r["title"])),
             ("names the person in the title (any capitalised first+last name)", lambda r: re.search(r"[A-Z][a-z]+ [A-Z][a-z]+", r["title"])),
             ("has a word in CAPS", lambda r: re.search(r"\b[A-Z]{3,}\b", r["title"]))]
    for name, fn in tests:
        out.append(row(name, [r for r in late if fn(r)]))
    out += ["", "Same title tests, 2024 (the Shark Tank / business era):", ""] + HEAD
    y24 = [r for r in mat if r["t"].year == 2024]
    for name, fn in tests:
        out.append(row(name, [r for r in y24 if fn(r)]))

    out += ["", "## 6. Posting hour UTC (matured Shorts, 2026)", ""] + HEAD
    y26 = [r for r in mat if r["t"].year == 2026]
    for lo, hi, lab in ((0, 6, "00-05 UTC (7-12 pm US Eastern, 5-10 am PKT)"), (6, 12, "06-11 UTC (1-6 am US Eastern, 11 am-4 pm PKT)"),
                        (12, 18, "12-17 UTC (7 am-12 pm US Eastern, 5-10 pm PKT)"), (18, 24, "18-23 UTC (1-6 pm US Eastern, 11 pm-4 am PKT)")):
        out.append(row(lab, [r for r in y26 if lo <= r["t"].hour < hi]))

    out += ["", "## 7. Likes per 100 views (median, matured Shorts)", "", "| Group | n | median likes per 100 views | median comments per 10,000 views |", "|---|---|---|---|"]
    for name, fn in (("2024", lambda r: r["t"].year == 2024), ("2025", lambda r: r["t"].year == 2025),
                     ("2026 Jan-Jul", lambda r: r["t"].year == 2026 and r["t"].month <= 7),
                     ("2026 Aug - 5 Dec", lambda r: r["t"].year == 2026 and r["t"].month >= 8),
                     ("2026 Aug - 5 Dec, >= 500K", lambda r: r["t"].year == 2026 and r["t"].month >= 8 and r["v"] >= 5e5),
                     ("2026 Aug - 5 Dec, under 100K", lambda r: r["t"].year == 2026 and r["t"].month >= 8 and r["v"] < 1e5)):
        rr = [r for r in mat if fn(r) and r["v"] > 0]
        if rr:
            out.append("| %s | %d | %.2f | %.1f |" % (name, len(rr), statistics.median([100.0 * r["l"] / r["v"] for r in rr]),
                                                    statistics.median([10000.0 * r["c"] / r["v"] for r in rr])))
    with open(os.path.join(ROOT, "tables", "aw_lanes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
