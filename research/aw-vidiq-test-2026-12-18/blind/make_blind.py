import json, os, random, sys
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
R = r"X:\Claude Projects\video-editor-client\video-editor\research\aw-vidiq-test-2026-12-18"
OUT = r"C:\Users\affan\AppData\Local\Temp\claude\s\993022053007\scratchpad\blind"
AW = "UCbLhNRQjyvNTqluyjKiJ8jw"
sample = json.load(open(os.path.join(R, "sample.json"), encoding="utf-8"))
key = {}
for judge, seed in (("A", 101), ("B", 202)):
    rnd = random.Random(seed)
    order = sample[:]; rnd.shuffle(order)
    lines = []
    for i, s in enumerate(order, 1):
        code = f"{judge}{i:02d}"
        key[code] = s["id"]
        res = json.load(open(os.path.join(R, "raw", "vidiq", s["id"] + ".json"), encoding="utf-8"))["results"]
        post = date.fromisoformat(s["publishedAt"][:10])
        earlier = [x for x in res if x["channelId"] != AW and date.fromisoformat(x["published"]) < post]
        rnd.shuffle(earlier)
        lines.append(f"## {code}\nSTORY: {s['keyword']}\n")
        for x in earlier:
            lines.append(f"- {x['videoId']} | {x['title']}")
        lines.append("")
    open(os.path.join(OUT, f"packet_{judge}.md"), "w", encoding="utf-8").write("\n".join(lines))
json.dump(key, open(os.path.join(OUT, "key.json"), "w", encoding="utf-8"), indent=1)
print("ok", len(key))
