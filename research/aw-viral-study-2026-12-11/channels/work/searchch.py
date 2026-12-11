import json,glob,collections
c=collections.defaultdict(set);n={}
for f in glob.glob('research/aw-viral-study-2026-12-11/channels/work/search/s*.json'):
    d=json.load(open(f,encoding='utf8'))
    for it in d.get('items',[]):
        s=it['snippet'];c[s['channelId']].add((it['id'].get('videoId'),s['title'][:60]));n[s['channelId']]=s['channelTitle']
for k,v in sorted(c.items(),key=lambda x:-len(x[1])): print(len(v),n[k],k,' | '.join(t for _,t in list(v)[:2]),sep='\t')
