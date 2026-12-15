import io
sys_ = __import__("sys"); sys_.stdout = io.TextIOWrapper(sys_.stdout.buffer, encoding="utf-8", errors="replace")
import json, sys, re
d = json.load(open(sys.argv[1], encoding='utf-8'))
rows = []
for v in d.get('items', []):
    s = v['statistics']; sn = v['snippet']
    dur = v['contentDetails']['duration']
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', dur)
    secs = (int(m.group(1) or 0)*3600 + int(m.group(2) or 0)*60 + int(m.group(3) or 0)) if m else 0
    rows.append((int(s.get('viewCount', 0)), int(s.get('likeCount', 0) or 0), int(s.get('commentCount', 0) or 0), secs, sn['publishedAt'][:10], v['id'], sn['channelTitle'][:22], sn['title'][:90]))
rows.sort(reverse=True)
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 40
for r in rows[:lim]:
    print("%11s %8s %6s %5ss %s %s | %s | %s" % ("{:,}".format(r[0]), "{:,}".format(r[1]), r[2], r[3], r[4], r[5], r[6], r[7]))
