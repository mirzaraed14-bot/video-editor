#!/usr/bin/env python3
"""mj_three_ways.py: Michael Jackson Shorts told three ways, same months; same-event pairs; Studio 'stayed' against today's views.

    python -I research/aw-theory-book-2026-12-05/tools/mj_three_ways.py

Reads tables/<label>.tsv and X:/Claude Projects/Abundance Wisdom/RESULTS.md (the 10 Nov Ask Studio table).
Writes tables/mj_three_ways.md. Matured Shorts only (7+ days old at 2026-12-05 11:00 UTC, 180 s or less).
"""
import datetime
import os
import re
import statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.datetime(2026, 12, 5, 11, 0, 0)
MJ = r"michael|jackson|\bmj\b|moonwalk"
CH = [("aw", "AW: mostly family and friends telling a wound (interview clips)"),
      ("sly", "SLY: raw stage and archive clips, long descriptive titles"),
      ("mjar", "MJAR: 'aura' edits"),
      ("worstplayer", "WORST pLAYEr: 'HE-HE' edits"),
      ("chrisstory", "Chris Story: one thing he did, 18-29 s, plain title"),
      ("wendy", "Wholesome Wendy: one thing he did, 20-40 s, plain title")]
SPANS = [("Jul - Sep 2026", datetime.datetime(2026, 7, 1), datetime.datetime(2026, 10, 1)),
         ("Oct - 28 Nov 2026", datetime.datetime(2026, 10, 1), datetime.datetime(2026, 11, 29)),
         ("Both together: Jul - 28 Nov 2026", datetime.datetime(2026, 7, 1), datetime.datetime(2026, 11, 29)),
         ("All listed, any date", datetime.datetime(2000, 1, 1), datetime.datetime(2026, 11, 29))]
EVENTS = [("the insect on stage", r"\bbug\b"), ("pushed / thrown into the pool", r"pool"),
          ("hair on fire / the burn", r"fire|burn"), ("Princess Diana", r"diana"),
          ("closed a store to shop", r"closed|supermarket|shopping|store"), ("stops security / protects a fan", r"security|protected|stopped the concert|held the fan"),
          ("birthday", r"birthday"), ("the best dad / father", r"best dad|best father")]


def load(lab):
    rows = []
    with open(os.path.join(ROOT, "tables", lab + ".tsv"), encoding="utf-8") as f:
        f.readline()
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 7 or not p[3]:
                continue
            t = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:%SZ")
            if int(p[2]) <= 180 and (NOW - t).total_seconds() / 86400.0 >= 7:
                rows.append(dict(t=t, s=int(p[2]), v=int(p[3]), id=p[0], title=p[6]))
    return rows


def cell(rr):
    if not rr:
        return "0 | - | - | - | -"
    v = [r["v"] for r in rr]
    return "%d | %d (%.0f%%) | %d (%.0f%%) | %s | %s" % (len(v), sum(x >= 1e6 for x in v), 100.0 * sum(x >= 1e6 for x in v) / len(v),
                                                       sum(x >= 5e5 for x in v), 100.0 * sum(x >= 5e5 for x in v) / len(v),
                                                       "{:,}".format(int(statistics.median(v))), "{:,}".format(sum(v)))


def ranks(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else 0.0


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("\\*", "*"))


data = {lab: load(lab) for lab, _ in CH}
out = ["# Michael Jackson Shorts told three ways, same months (source tables/<label>.tsv; matured Shorts; title matches `%s`)" % MJ, "",
       "What each channel makes is read from its titles and lengths only; no Chris Story, SLY or MJAR Short was watched (downloads blocked on 5 Dec).", ""]
for name, lo, hi in SPANS:
    out += ["## %s" % name, "", "| channel (what it makes) | n | 1M+ | 500K+ | median | total views |", "|---|---|---|---|---|---|"]
    for lab, desc in CH:
        rr = [r for r in data[lab] if lo <= r["t"] < hi and re.search(MJ, r["title"].lower())]
        out.append("| %s | %s |" % (desc, cell(rr)))
    out.append("")
out += ["## The same event on different channels (every matured MJ-titled Short whose title matches the keyword, any date)", ""]
for ename, pat in EVENTS:
    out += ["### %s (`%s`)" % (ename, pat), "", "| channel | date | s | views | id | title |", "|---|---|---|---|---|---|"]
    hits = []
    for lab, _ in CH:
        for r in data[lab]:
            tl = r["title"].lower()
            if re.search(pat, tl) and (re.search(MJ, tl) or lab in ("sly", "mjar")):
                hits.append((lab, r))
    for lab, r in sorted(hits, key=lambda x: -x[1]["v"])[:14]:
        out.append("| %s | %s | %d | %s | %s | %s |" % (lab, r["t"].strftime("%Y-%m-%d"), r["s"], "{:,}".format(r["v"]), r["id"], r["title"].replace("|", "/")[:95]))
    out.append("")

# Studio 'stayed' (10 Nov Ask Studio table) against the views on 5 Dec
res = r"X:/Claude Projects/Abundance Wisdom/RESULTS.md"
aw_all = {}
with open(os.path.join(ROOT, "tables", "aw.tsv"), encoding="utf-8") as f:
    f.readline()
    f.readline()
    for line in f:
        p = line.rstrip("\n").split("\t")
        if len(p) >= 7 and p[3]:
            aw_all[norm(p[6])] = (int(p[3]), p[6], p[1][:10])
rows = []
grab = False
with open(res, encoding="utf-8") as f:
    for line in f:
        if line.startswith("**Nov 10, 2026 (Ask Studio table"):
            grab = True
            continue
        if grab and line.startswith("(Read off"):
            break
        if grab and line.startswith("| 1"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            title = c[1]
            stayed = float(c[4].replace("*", "").replace("%", ""))
            apv = float(c[5].replace("%", ""))
            then = int(c[2].replace(",", ""))
            key = norm(title)
            hit = aw_all.get(key)
            if not hit:  # the table shortens a few titles: accept one unique title that starts the same way (30+ characters)
                cand = [v for k, v in aw_all.items() if len(key) >= 30 and (k.startswith(key[:30]) or key.startswith(k[:30]))]
                hit = cand[0] if len(cand) == 1 else None
            rows.append((c[0], title, then, stayed, apv, hit[0] if hit else None))
out += ["## Studio 'stayed to watch' on 10 Nov against the views on 5 Dec (source `X:\\Claude Projects\\Abundance Wisdom\\RESULTS.md`, 10 Nov Ask Studio table, joined to tables/aw.tsv by title)", "",
        "| published | Short | views 10 Nov | stayed | avg % viewed | views 5 Dec |", "|---|---|---|---|---|---|"]
for d, t, then, st, apv, now in sorted(rows, key=lambda x: -(x[5] or 0)):
    out.append("| %s | %s | %s | %.1f%% | %.1f%% | %s |" % (d, t[:60], "{:,}".format(then), st, apv, "{:,}".format(now) if now is not None else "no match"))
ok = [r for r in rows if r[5] is not None]
mj = [r for r in ok if re.search(MJ, r[1].lower())]
out += ["", "Rows: %d (matched to aw.tsv: %d). Rank correlation (Spearman) between 'stayed' and views on 5 Dec: all rows %.2f (n %d); "
        "Michael Jackson rows only %.2f (n %d). Between average %% viewed and views on 5 Dec: all rows %.2f; MJ rows %.2f."
        % (len(rows), len(ok), spearman([r[3] for r in ok], [r[5] for r in ok]), len(ok),
           spearman([r[3] for r in mj], [r[5] for r in mj]), len(mj),
           spearman([r[4] for r in ok], [r[5] for r in ok]), spearman([r[4] for r in mj], [r[5] for r in mj])),
        "MJ rows at 500K+ on 5 Dec: stayed %s. MJ rows under 150K on 5 Dec: stayed %s."
        % (", ".join("%.1f" % r[3] for r in sorted(mj, key=lambda x: -x[5]) if r[5] >= 5e5),
           ", ".join("%.1f" % r[3] for r in sorted(mj, key=lambda x: -x[5]) if r[5] < 1.5e5)),
        "The two newest rows (Son, Bieber) were hours to one day old when 'stayed' was read."]
with open(os.path.join(ROOT, "tables", "mj_three_ways.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
