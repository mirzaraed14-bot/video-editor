"""Flatten raw/velio/*.json into one de-duplicated table (velio-videos.csv), copied field by field, never retyped.
Usage: python -I velio_table.py <raw_dir> <out_csv>

Three row shapes:
- search_research_database (global database): subs and median are Velio's own fields (median_kind = given).
- get_*_help rows (his Afterhours database): median_views and subscriber_count are given too (median_kind = given).
- query_saved_channels_videos (his Afterhours database): no subs or median field. subs = views / views_per_sub and
  median = views / multiplier, both IMPLIED (median_kind = implied); blank when a divisor is 0 or missing.
First-seen wins: the first file (in NNN order) that returned a video sets its row; later files only add their NNN,
except that a later row carrying Velio's own median_views / subscriber_count replaces implied subs and median (median_kind -> given)."""
import csv, glob, json, os, sys
raw, out = sys.argv[1], sys.argv[2]
rows = {}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


for f in sorted(glob.glob(os.path.join(raw, "*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    tool, res, nnn = d.get("tool"), d.get("result"), os.path.basename(f)[:3]
    if not isinstance(res, dict):
        continue
    if tool == "search_research_database":
        items, kind = res.get("results", []), "global"
    elif tool == "query_saved_channels_videos" or tool.endswith("_help"):
        items, kind = res.get("rows", []), "afterhours-db"
    else:
        continue
    for v in items:
        if v["id"] in rows:
            r0 = rows[v["id"]]
            r0["files"].append(nnn)
            if r0["median_kind"] == "implied" and "median_views" in v:
                # a row with Velio's own median and subs beats an implied one; views and the rest stay first-seen
                r0.update(subs=v.get("subscriber_count"), median=v.get("median_views"), median_kind="given")
            continue
        views = num(v.get("view_count"))
        if "median_views" in v:
            subs, med, mk = v.get("subscriber_count"), v.get("median_views"), "given"
        else:
            vps, mult = num(v.get("views_per_sub")), num(v.get("multiplier"))
            subs = round(views / vps) if views and vps else ""
            med = round(views / mult) if views and mult else ""
            mk = "implied"
        mult = num(v.get("multiplier"))
        rows[v["id"]] = dict(id=v["id"], title=v["title"], channel=v.get("custom_url"),
            published=(v.get("published_at") or "")[:10], views=int(views) if views is not None else "",
            subs=subs, subs_at_publish=v.get("subscribers_when_published"), median=med, median_kind=mk,
            multiplier=round(mult, 1) if mult is not None else "", views_per_hour=v.get("views_per_hour"),
            comments=v.get("comment_count"), duration_s=v.get("duration"), database=kind, files=[nnn])
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(next(iter(rows.values())).keys()))
    w.writeheader()
    for r in sorted(rows.values(), key=lambda r: -(r["views"] or 0)):
        w.writerow(dict(r, files=" ".join(r["files"])))
print("%d unique videos -> %s" % (len(rows), out))
