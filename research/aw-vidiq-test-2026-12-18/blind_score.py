# Blind same-story check (exploratory, added after the frozen rules, on the advisor's flag that Rule B
# saturated). Two Sonnet judges saw only each Short's keyword and its EARLIER result titles, with codes
# and shuffled order, and no winner/flop labels or AW numbers. Rule C was fixed before any judgment was read:
#   C      = an earlier result >= 1M views that BOTH judges call the same story -> winner
#   C_any  = the same, flagged by EITHER judge
# Inputs: blind/key.json, blind/judged_A.json, blind/judged_B.json. Output: blind/blind_result.json.
import json, os, random, statistics, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "blind")
key = json.load(open(os.path.join(B, "key.json"), encoding="utf-8"))
JA = json.load(open(os.path.join(B, "judged_A.json"), encoding="utf-8"))
JB = json.load(open(os.path.join(B, "judged_B.json"), encoding="utf-8"))
a = json.load(open(os.path.join(HERE, "analysis.json"), encoding="utf-8"))
sample = {s["id"]: s for s in json.load(open(os.path.join(HERE, "sample.json"), encoding="utf-8"))}
AW = "UCbLhNRQjyvNTqluyjKiJ8jw"
from datetime import date

flagA, flagB = {}, {}
for code, vids in JA.items(): flagA[key[code]] = set(vids)
for code, vids in JB.items(): flagB[key[code]] = set(vids)

rows = []
for r in a["rows"]:
    sid = r["id"]
    res = json.load(open(os.path.join(HERE, "raw", "vidiq", sid + ".json"), encoding="utf-8"))["results"]
    post = date.fromisoformat(sample[sid]["publishedAt"][:10])
    earlier = {x["videoId"]: x for x in res if x["channelId"] != AW and date.fromisoformat(x["published"]) < post}
    A, Bf = flagA.get(sid, set()) & earlier.keys(), flagB.get(sid, set()) & earlier.keys()
    both, either = A & Bf, A | Bf
    def best(S): return max((earlier[v]["views"] for v in S), default=0.0)
    rows.append({"group": r["group"], "id": sid, "title": r["title"], "views": r["views"],
                 "same_A": len(A), "same_B": len(Bf), "same_both": len(both), "same_either": len(either),
                 "best_both": best(both), "best_either": best(either),
                 "both_1m": [{"title": earlier[v]["title"][:90], "views": earlier[v]["views"], "published": earlier[v]["published"]}
                             for v in sorted(both, key=lambda v: -earlier[v]["views"]) if earlier[v]["views"] >= 1e6]})

labels = [r["group"] == "W" for r in rows]
random.seed(20261218)
shuf = []
for _ in range(10000):
    L = labels[:]; random.shuffle(L); shuf.append(L)
def acc(p, l): return sum(x == y for x, y in zip(p, l))
def pfix(p, o): return sum(acc(p, L) >= o for L in shuf) / len(shuf)
def bestcut(v, l):
    b = 0
    for c in sorted(set(v)) + [float("inf")]:
        hi = [x >= c for x in v]; b = max(b, acc(hi, l), acc([not h for h in hi], l))
    return b
def pbest(v, o): return sum(bestcut(v, L) >= o for L in shuf) / len(shuf)

out = {"rows": rows, "rules": {}, "agreement": {}}
for name, field in (("C_both_1M", "best_both"), ("C_either_1M", "best_either")):
    p = [r[field] >= 1e6 for r in rows]; s = acc(p, labels)
    out["rules"][name] = {"correct": s, "p": pfix(p, s), "called_W": sum(p),
                          "winners_with": sum(x and l for x, l in zip(p, labels)),
                          "flops_with": sum(x and not l for x, l in zip(p, labels))}
for name, field in (("count_same_both", "same_both"), ("best_views_same_both", "best_both"), ("count_same_either", "same_either")):
    v = [r[field] for r in rows]; b = bestcut(v, labels)
    W = [x for x, l in zip(v, labels) if l]; F = [x for x, l in zip(v, labels) if not l]
    out["rules"][name] = {"best_free_threshold_correct": b, "p_shuffled": pbest(v, b),
                          "median_W": statistics.median(W), "median_F": statistics.median(F)}
tA = sum(r["same_A"] for r in rows); tB = sum(r["same_B"] for r in rows); tboth = sum(r["same_both"] for r in rows)
out["agreement"] = {"flags_A": tA, "flags_B": tB, "flags_both": tboth, "flags_either": sum(r["same_either"] for r in rows)}
json.dump(out, open(os.path.join(B, "blind_result.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def k(v): return "-" if not v else (f"{v/1e6:.1f}M" if v >= 1e6 else f"{v/1e3:.0f}K")
for r in rows:
    print(f"{r['group']} {r['id']:12} {r['title'][:44]:44} A{r['same_A']:>2} B{r['same_B']:>2} both{r['same_both']:>2} | best both {k(r['best_both']):>6} either {k(r['best_either']):>6}")
print(json.dumps({"rules": out["rules"], "agreement": out["agreement"]}, indent=1))
for r in rows:
    if r["both_1m"]: print(r["group"], r["title"][:40], "->", r["both_1m"][:2])
