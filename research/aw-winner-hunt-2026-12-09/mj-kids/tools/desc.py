# desc.py <id> [id ...]: print title, channel, date, views, description head and tags for ids found in api/*.json
import json,glob,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
want=set(sys.argv[1:]); seen=set()
for f in sorted(glob.glob('api/*.json')):
    d=json.load(open(f,encoding='utf-8'))
    items=d if isinstance(d,list) else (d['videos']['items'] if 'videos' in d else d.get('items',[]))
    items=[i for i in items if isinstance(i,dict) and 'snippet' in i and isinstance(i.get('id'),str)]
    for it in items:
        if it['id'] in want and it['id'] not in seen:
            seen.add(it['id']); s=it['snippet']; st=it.get('statistics',{})
            desc=s.get('description','').split('Fair Use')[0].replace('\n',' ')[:260]
            print(it['id'], s['publishedAt'][:10], st.get('viewCount'), s['channelTitle'], '|', s['title'][:80])
            print('   ', desc)
            print('    tags:', ','.join(s.get('tags',[])[:10])[:160])
