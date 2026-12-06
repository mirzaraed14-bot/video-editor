#!/usr/bin/env python3
"""summary_all.py: one table across every pulled channel (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/summary_all.py

Reads tables/<label>.tsv for every label in ORDER. Writes tables/all_channels.md:
 1. size, cadence and hit rate (matured Shorts of the last 90 d; matured = 7+ days old at 2026-12-05 11:00 UTC)
 2. share of Shorts at 1M+ by upload month, Jun-Nov 2026 (is a month weak for everyone or only for us?)
 3. deterministic title features (first word a pronoun, ends on an ellipsis, emoji class) with the 1M+ rate with / without
 4. Michael Jackson and IShowSpeed Shorts on every channel since 2026-01-01, in date order
"""
import datetime
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
ORDER = ["aw", "bolt", "peakz", "wendy", "musicmedia", "hallofgame", "ilovebasketball", "maygoescrazy", "frankiebasket", "bzclips",
         "nbaimpact", "demflix", "score81", "athletesclub", "chaznba", "mrpottah", "lumosfx", "mjar", "worstplayer", "zack",
         "visualmindset", "mindframe", "onemoretry", "togi"]


def load(label):
    rows = []
    with open(os.path.join(ROOT, "tables", label + ".tsv"), encoding="utf-8") as f:
        head = f.readline().strip().lstrip("# ")
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            rows.append(dict(id=p[0], t=t, s=int(p[2]), v=int(p[3]), title=p[6], age=(NOW - t).total_seconds() / 86400.0, ch=label))
    parts = [x.strip() for x in head.split("|")]
    subs = int(parts[2].replace("subs", "").strip())
    return parts[0], subs, [r for r in rows if r["s"] <= 180]


def rate(rr, thr=1e6):
    return "%d/%d (%.0f%%)" % (sum(r["v"] >= thr for r in rr), len(rr), 100.0 * sum(r["v"] >= thr for r in rr) / len(rr)) if rr else "-"


def med(rr):
    return "{:,}".format(int(statistics.median([r["v"] for r in rr]))) if rr else "-"


PRON = re.compile(r"^(he|she|they|his|her|their|this|these|we|i|when|nobody|everyone|no one)\b", re.I)
ELL = re.compile(r"(…|\.\.\.)\s*[^\w]*$")
SAD = "\U0001F494\U0001F622\U0001F97A\U0001F62D"       # broken heart, cry, pleading, sob
WARM = "\U0001F979❤\U0001F496\U0001F64F"           # holding back tears, red heart, sparkling heart, folded hands
SHOCK = "\U0001F633\U0001F631\U0001F92F\U0001F628\U0001F630\U0001F62E"
HYPE = "\U0001F525\U0001F410\U0001F3C6\U0001F624\U0001F4AA\U0001F451"
FUN = "\U0001F602\U0001F923\U0001F480"


def feats(t):
    return {"first word a pronoun (He/She/They/This/His/Her...)": bool(PRON.match(t.strip())),
            "ends on an ellipsis (before any emoji)": bool(ELL.search(t)) or "…" in t or "..." in t,
            "starts Why/How/What/The Reason": bool(re.match(r"\s*(why|how|what|the reason)\b", t, re.I)),
            "broken heart in the title": "\U0001F494" in t,
            "warm emoji (holding-back-tears / red heart), no broken heart": any(c in t for c in WARM) and "\U0001F494" not in t,
            "shock emoji": any(c in t for c in SHOCK),
            "hype emoji (fire / goat / trophy / crown)": any(c in t for c in HYPE),
            "laugh emoji": any(c in t for c in FUN)}


def main():
    data = {}
    for lab in ORDER:
        if os.path.exists(os.path.join(ROOT, "tables", lab + ".tsv")):
            data[lab] = load(lab)
    out = ["# Every pulled channel in one place (source tables/<label>.tsv; NOW = 2026-12-05 11:00 UTC)", "",
           "Shorts = 180 s or less. Matured = 7+ days old. 'last 90 d' = 7 to 97 days old; 'last 30 d' = 7 to 37 days old.", "",
           "## 1. Size, cadence and hit rate", "",
           "| label | channel | subs | Shorts posted last 90 d (per 30 d) | >= 1M, last 90 d | >= 500K, last 90 d | median, last 90 d | median / subs | total views of the last-30-d Shorts | >= 1M, all listed |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for lab, (name, subs, sh) in data.items():
        m90 = [r for r in sh if 7 <= r["age"] < 97]
        m30 = [r for r in sh if 7 <= r["age"] < 37]
        p90 = [r for r in sh if r["age"] < 90]
        allm = [r for r in sh if r["age"] >= 7]
        mv = int(statistics.median([r["v"] for r in m90])) if m90 else 0
        out.append("| %s | %s | %s | %d (%.0f) | %s | %s | %s | %.2f | %s | %s |" % (
            lab, name, "{:,}".format(subs), len(p90), len(p90) / 3.0, rate(m90), rate(m90, 5e5), med(m90), mv / float(subs) if subs else 0,
            "{:,}".format(sum(r["v"] for r in m30)), rate(allm)))

    months = ["2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]
    out += ["", "## 2. Share of Shorts at 1M+ by upload month (all Shorts of the month; November includes Shorts under 7 days old only if posted before 28 Nov)", "",
            "| label | " + " | ".join(months) + " |", "|---|" + "---|" * len(months)]
    for lab, (name, subs, sh) in data.items():
        cells = []
        for m in months:
            rr = [r for r in sh if r["t"].strftime("%Y-%m") == m and r["age"] >= 7]
            cells.append("%s, med %s" % (rate(rr), med(rr)) if rr else "-")
        out.append("| %s | %s |" % (lab, " | ".join(cells)))

    out += ["", "## 3. Title features and the 1M+ rate (matured Shorts of the last 180 d; 'with' vs 'without' inside the same channel)", ""]
    for lab in ["bolt", "peakz", "wendy", "musicmedia", "hallofgame", "ilovebasketball", "aw"]:
        name, subs, sh = data[lab]
        rec = [r for r in sh if 7 <= r["age"] < 187]
        out += ["### %s (%s), n %d" % (lab, name, len(rec)), "", "| feature | with: >= 1M | with: median | without: >= 1M | without: median |", "|---|---|---|---|---|"]
        names = list(feats("x").keys())
        for fn in names:
            w = [r for r in rec if feats(r["title"])[fn]]
            wo = [r for r in rec if not feats(r["title"])[fn]]
            out.append("| %s | %s | %s | %s | %s |" % (fn, rate(w), med(w), rate(wo), med(wo)))
        out.append("")
    name, subs, sh = data["aw"]
    y24 = [r for r in sh if r["t"].year == 2024]
    out += ["### aw, 2024 only, n %d" % len(y24), "", "| feature | with: >= 1M | with: median | without: >= 1M | without: median |", "|---|---|---|---|---|"]
    for fn in list(feats("x").keys()):
        w = [r for r in y24 if feats(r["title"])[fn]]
        wo = [r for r in y24 if not feats(r["title"])[fn]]
        out.append("| %s | %s | %s | %s | %s |" % (fn, rate(w), med(w), rate(wo), med(wo)))

    for sec, pat in (("Michael Jackson", r"michael jackson|\bmj\b|jackson|moonwalk|paris jackson|prince jackson|blanket|bigi|jaafar"),
                     ("IShowSpeed", r"ishowspeed|\bspeed\b|speed's")):
        out += ["", "## 4. %s Shorts on every channel since 2026-01-01, oldest first (title keyword match)" % sec, "",
                "| date | channel | views | s | id | title |", "|---|---|---|---|---|---|"]
        allr = []
        for lab, (name, subs, sh) in data.items():
            if lab == "mjar":
                continue
            allr += [r for r in sh if r["t"] >= datetime.datetime(2026, 1, 1) and re.search(pat, r["title"], re.I)]
        for r in sorted(allr, key=lambda r: r["t"]):
            out.append("| %s | %s | %s | %d | %s | %s |" % (r["t"].strftime("%Y-%m-%d"), r["ch"], "{:,}".format(r["v"]), r["s"], r["id"], r["title"].replace("|", "/")))
        for lab in ("aw", "wendy", "peakz", "bolt", "musicmedia", "worstplayer"):
            rr = [r for r in allr if r["ch"] == lab and r["age"] >= 7]
            if rr:
                out.append("")
                out.append("%s on %s since 2026-01-01 (matured): n %d, >= 1M %s, >= 500K %s, median %s." % (sec, lab, len(rr), rate(rr), rate(rr, 5e5), med(rr)))
    with open(os.path.join(ROOT, "tables", "all_channels.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("written", len(out), "lines")


if __name__ == "__main__":
    main()
