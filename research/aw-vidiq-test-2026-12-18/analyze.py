# Scores the vidIQ outlier test (AW, 18 Dec 2026). Reads sample.json + raw/vidiq/<id>.json,
# writes analysis.json and prints the tables. Run: python -I analyze.py  (from this folder)
import json, os, random, statistics, sys, itertools
from datetime import date, timedelta

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
AW = "UCbLhNRQjyvNTqluyjKiJ8jw"
sample = json.load(open(os.path.join(HERE, "sample.json"), encoding="utf-8"))

# Exploratory only: a mechanical "same person in the title" filter (name tokens fixed here, from the keyword's subject).
NAME = {
    "JrjfUjzTrLk": ["michael", "mj"], "avDFJMLKFxw": ["oldman"], "q-v2cPjYTvM": ["michael", "mj"],
    "xuRARsLf-u4": ["michael", "mj"], "K9mWBa6bxes": ["michael", "mj", "neverland"], "QUBA-89NAn4": ["paris"],
    "b0y6iNlO9tg": ["michael", "mj"], "9O8nvnKFf4E": ["walker"], "_sC3etwU4pY": ["michael", "mj", "debbie"],
    "gzsyvZBlEDg": ["michael", "mj"], "ALn3odsbf0c": ["michael", "mj"], "fbfm3-msPqI": ["michael", "mj", "lisa marie"],
    "VBONtrm6ovo": ["la toya", "latoya"], "R1ZNCFa6MKo": ["michael", "mj", "murray"], "qTI72XJBUIU": ["michael", "mj", "joe jackson"],
    "5AgNTUMFb_8": ["paris"], "WBnPAzFwzBI": ["michael", "mj"], "3ds37Vc63L0": ["michael", "mj", "joe jackson"],
    "h7ze3Ckj830": ["radcliffe", "rickman"], "j4yidTH_r9M": ["eminem", "hailie"],
}

def d(s): return date.fromisoformat(s[:10])

rows = []
for s in sample:
    r = json.load(open(os.path.join(HERE, "raw", "vidiq", s["id"] + ".json"), encoding="utf-8"))
    res = r["results"]
    post = d(s["publishedAt"])
    own = [x for x in res if x["channelId"] == AW]
    earlier = [x for x in res if x["channelId"] != AW and d(x["published"]) < post]  # strict, by day
    e90 = [x for x in earlier if d(x["published"]) >= post - timedelta(days=90)]
    named = [x for x in earlier if any(t in x["title"].lower() for t in NAME[s["id"]])]
    def stats(L):
        if not L: return {"n": 0, "best_bo": 0.0, "best_views": 0.0, "med_bo": 0.0, "n_1m": 0, "any_1m": False}
        bos = [x["breakout"] for x in L]
        return {"n": len(L), "best_bo": max(bos), "best_views": max(x["views"] for x in L),
                "med_bo": statistics.median(bos), "n_1m": sum(x["views"] >= 1e6 for x in L),
                "any_1m": any(x["views"] >= 1e6 for x in L)}
    dates = sorted(d(x["published"]) for x in res)
    row = {"group": s["group"], "pillar": s["pillar"], "id": s["id"], "title": s["title"], "posted": str(post),
           "views": s["views"], "returned": len(res), "own_channel": len(own),
           "oldest": str(dates[0]), "newest": str(dates[-1]),
           "all": stats(earlier), "d90": stats(e90), "named": stats(named)}
    # the best earlier 1M+ hit, for the table (title shown so a reader can judge relevance)
    big = sorted([x for x in earlier if x["views"] >= 1e6], key=lambda x: -x["views"])
    row["top_1m"] = [{"title": x["title"][:80], "views": x["views"], "published": x["published"]} for x in big[:2]]
    rows.append(row)

labels = [r["group"] == "W" for r in rows]
N = len(rows)

def acc(pred, lab): return sum(p == l for p, l in zip(pred, lab))

def rule_A(vals):  # above the median of the 20 -> winner
    m = statistics.median(vals)
    return [v > m for v in vals], m

random.seed(20261218)
ROUNDS = 10000
shuffles = []
for _ in range(ROUNDS):
    L = labels[:]
    random.shuffle(L)
    shuffles.append(L)

def p_fixed(pred, observed):  # chance a random labelling scores >= observed with these fixed calls
    return sum(acc(pred, L) >= observed for L in shuffles) / ROUNDS

def best_threshold(vals, lab):  # free threshold, both directions
    best = 0
    cuts = sorted(set(vals))
    for c in cuts + [float("inf")]:
        hi = [v >= c for v in vals]
        best = max(best, acc(hi, lab), acc([not h for h in hi], lab))
    return best

def p_best(vals, observed):
    return sum(best_threshold(vals, L) >= observed for L in shuffles) / ROUNDS

out = {"n": N, "rounds": ROUNDS, "rows": rows, "rules": {}, "exploratory": {}}

# Primary A: best earlier breakout above the median
va = [r["all"]["best_bo"] for r in rows]
pa, ma = rule_A(va)
sa = acc(pa, labels)
out["rules"]["A_best_breakout_above_median"] = {"median": ma, "correct": sa, "p": p_fixed(pa, sa),
    "winners_called_W": sum(p and l for p, l in zip(pa, labels)), "flops_called_F": sum((not p) and (not l) for p, l in zip(pa, labels))}
# Primary B: any earlier 1M+ result
pb = [r["all"]["any_1m"] for r in rows]
sb = acc(pb, labels)
out["rules"]["B_any_earlier_1M"] = {"correct": sb, "p": p_fixed(pb, sb),
    "called_W": sum(pb), "winners_called_W": sum(p and l for p, l in zip(pb, labels)),
    "flops_called_F": sum((not p) and (not l) for p, l in zip(pb, labels))}
# Same two rules on the fixed 90-day look-back
va90 = [r["d90"]["best_bo"] for r in rows]
pa90, ma90 = rule_A(va90)
out["rules"]["A90"] = {"median": ma90, "correct": acc(pa90, labels), "p": p_fixed(pa90, acc(pa90, labels))}
pb90 = [r["d90"]["any_1m"] for r in rows]
out["rules"]["B90"] = {"correct": acc(pb90, labels), "p": p_fixed(pb90, acc(pb90, labels)), "called_W": sum(pb90)}

# Exploratory: best free threshold per metric, shuffled the same way
metrics = {
    "n_earlier": [r["all"]["n"] for r in rows],
    "best_breakout": va,
    "median_breakout": [r["all"]["med_bo"] for r in rows],
    "best_views": [r["all"]["best_views"] for r in rows],
    "count_1M": [r["all"]["n_1m"] for r in rows],
    "d90_best_views": [r["d90"]["best_views"] for r in rows],
    "d90_count_1M": [r["d90"]["n_1m"] for r in rows],
    "named_best_views": [r["named"]["best_views"] for r in rows],
    "named_count_1M": [r["named"]["n_1m"] for r in rows],
    "named_best_breakout": [r["named"]["best_bo"] for r in rows],
}
for k, v in metrics.items():
    b = best_threshold(v, labels)
    W = [x for x, l in zip(v, labels) if l]; F = [x for x, l in zip(v, labels) if not l]
    out["exploratory"][k] = {"best_free_threshold_correct": b, "p_shuffled": p_best(v, b),
                             "median_W": statistics.median(W), "median_F": statistics.median(F)}

# Overlap across the MJ calls
mj = [s for s in sample if s["pillar"] == "MJ"]
ids = {s["id"]: {x["videoId"] for x in json.load(open(os.path.join(HERE, "raw", "vidiq", s["id"] + ".json"), encoding="utf-8"))["results"]} for s in mj}
allids = [i for v in ids.values() for i in v]
pairs = [len(ids[a] & ids[b]) for a, b in itertools.combinations(ids, 2)]
cnt = {}
for i in allids: cnt[i] = cnt.get(i, 0) + 1
out["overlap_mj"] = {"calls": len(ids), "results": len(allids), "distinct": len(set(allids)),
                     "ids_in_2plus_calls": sum(c >= 2 for c in cnt.values()),
                     "max_calls_one_id": max(cnt.values()), "pairs_sharing_any": sum(p > 0 for p in pairs),
                     "pairs": len(pairs), "mean_shared_per_pair": round(statistics.mean(pairs), 2)}

json.dump(out, open(os.path.join(HERE, "analysis.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def k(v): return f"{v/1e6:.1f}M" if v >= 1e6 else f"{v/1e3:.0f}K"
print("grp pillar id            posted      views   ret own  old        new        | n<  bestBO  medBO  bestV  1M+ | 90d: n bestV 1M+ | named: n bestV 1M+")
for r in rows:
    a, n9, nm = r["all"], r["d90"], r["named"]
    print(f"{r['group']}   {r['pillar']:5} {r['id']:12} {r['posted']} {k(r['views']):>6} {r['returned']:>4} {r['own_channel']:>3}  {r['oldest']} {r['newest']} | {a['n']:>3} {a['best_bo']:>6} {a['med_bo']:>6} {k(a['best_views']) if a['n'] else '-':>6} {a['n_1m']:>3} | {n9['n']:>3} {k(n9['best_views']) if n9['n'] else '-':>6} {n9['n_1m']:>3} | {nm['n']:>3} {k(nm['best_views']) if nm['n'] else '-':>6} {nm['n_1m']:>3}")
print(json.dumps({k2: out[k2] for k2 in ("rules", "exploratory", "overlap_mj")}, indent=1))
