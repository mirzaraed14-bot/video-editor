import json,sys,re
import sys; sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    s=s[s.find('{'):s.rfind('}')+1]
    d=json.loads(s)
    print('==',f, d.get('pageInfo'))
    for it in d.get('items',[]):
        vid=it['id'].get('videoId') if isinstance(it['id'],dict) else it['id']
        sn=it['snippet']; st=it.get('statistics',{})
        print(vid, sn['publishedAt'][:10], st.get('viewCount',''), sn['channelTitle'][:22], '|', sn['title'][:90])
