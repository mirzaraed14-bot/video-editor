"""Tiny Data API GET for the Onyx 12-09 sequences (Onyx key, sent as a header, never in a URL, never printed)."""
import json, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
KEY = open(r"X:\Claude Projects\Abundance Wisdom\Onyx YT API Key.txt", encoding="utf-8").read().strip()
def get(ep, **p):
    req = urllib.request.Request("https://www.googleapis.com/youtube/v3/" + ep + "?" + urllib.parse.urlencode(p), headers={"X-goog-api-key": KEY})
    return json.load(urllib.request.urlopen(req, timeout=30))
if __name__ == "__main__":
    ep = sys.argv[1]; kv = dict(a.split("=", 1) for a in sys.argv[2:])
    print(json.dumps(get(ep, **kv), ensure_ascii=False))
