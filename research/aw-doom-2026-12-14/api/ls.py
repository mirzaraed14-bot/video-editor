import json,sys
sys_ = __import__("sys"); sys_.stdout.reconfigure(encoding="utf-8", errors="replace")
d=json.load(open(sys.argv[1],encoding='utf-8'))
for it in d.get('items',[]):
    s=it['snippet']; vid=it['id'].get('videoId') if isinstance(it['id'],dict) else it['id']
    print(vid, s['publishedAt'][:16], s['channelTitle'][:22], '|', s['title'][:100].replace('&amp;','&').replace('&#39;',"'").replace('&quot;','"'))
