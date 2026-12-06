"""API pass 1: resolve reference channels (1 unit each), then each channel's latest 50 uploads (1 unit) + their
stats (1 unit). Writes raw JSON to ../api/. Run from the repo root:
    python -I research/aw-style-upgrade-2026-12-05/tools/api_pass1.py
Only calls research/deep-research-2026-11-14/yt_api.py (the one door; it never prints the key)."""
import json, os, subprocess, sys

ROOT = os.getcwd()
API = os.path.join(ROOT, "research", "deep-research-2026-11-14", "yt_api.py")
OUT = os.path.join(ROOT, "research", "aw-style-upgrade-2026-12-05", "api")
SESSION = "aw-style-upgrade"

# name -> ("id", UC...) or ("handle", @...)
CHANNELS = {
    # AW lane (faceless celebrity / motivation / story Shorts)
    "bolt": ("id", "UCy2vByAZhHucf8wV1Lr8hKw"),
    "wholesomewendy": ("id", "UCsDpzsxAwPej0RZqDDdrq9g"),
    "mrwood": ("handle", "@MrWood24"),
    "aw": ("handle", "@AbundanceWisdom"),
    # premium-edit Shorts outside the niche
    "zackdfilms": ("handle", "@zackdfilms"),
    "cleoabram": ("handle", "@CleoAbram"),
    "magnates": ("handle", "@MagnatesMedia"),
    "dodford": ("handle", "@Dodford"),
    "johnnyharris": ("handle", "@johnnyharris"),
    # premium long-form doc channels beyond the catalog's 8
    "hoog": ("handle", "@hoog"),
    "sunnyv2": ("handle", "@SunnyV2"),
    "coldfusion": ("handle", "@ColdFusion"),
    "moon": ("handle", "@moon-real"),
    "aperture": ("handle", "@aperture"),
}


def call(tag, endpoint, **params):
    path = os.path.join(OUT, tag + ".json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    args = [sys.executable, "-I", API, SESSION, endpoint] + ["%s=%s" % kv for kv in params.items()]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    sys.stderr.write(r.stderr.strip()[-300:] + "\n")
    if r.returncode != 0:
        raise SystemExit("stop: %s rc=%d" % (tag, r.returncode))
    open(path, "w", encoding="utf-8").write(r.stdout)
    return json.loads(r.stdout)


def main():
    os.makedirs(OUT, exist_ok=True)
    summary = {}
    for name, (kind, val) in CHANNELS.items():
        if kind == "id":
            ch = call("ch_" + name, "channels", part="snippet,statistics,contentDetails", id=val)
        else:
            ch = call("ch_" + name, "channels", part="snippet,statistics,contentDetails", forHandle=val)
        items = ch.get("items") or []
        if not items:
            summary[name] = "NOT FOUND"
            continue
        c = items[0]
        uploads = c["contentDetails"]["relatedPlaylists"]["uploads"]
        pl = call("pl_" + name, "playlistItems", part="contentDetails", playlistId=uploads, maxResults=50)
        ids = [it["contentDetails"]["videoId"] for it in pl.get("items", [])]
        if ids:
            call("v_" + name, "videos", part="snippet,statistics,contentDetails", id=",".join(ids))
        summary[name] = {"id": c["id"], "title": c["snippet"]["title"],
                         "subs": c["statistics"].get("subscriberCount"), "videos": c["statistics"].get("videoCount")}
    json.dump(summary, open(os.path.join(OUT, "pass1_summary.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
