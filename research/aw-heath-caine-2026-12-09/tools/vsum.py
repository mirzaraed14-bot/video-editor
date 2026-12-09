import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
full=len(sys.argv)>2
for it in d.get('items',[]):
  s=it['snippet'];st=it.get('statistics',{});cd=it.get('contentDetails',{})
  print(f"{it['id']} | {s['channelTitle'][:22]} | {s['publishedAt'][:10]} | {int(st.get('viewCount',0)):,} v | {st.get('likeCount','?')} l | {cd.get('duration')} | {cd.get('definition')} | {s['title'][:70]}")
  if full:
    desc=s.get('description','')
    ch=[l for l in desc.splitlines() if re.match(r'^\s*\(?\d{1,2}:\d{2}',l)]
    print('   DESC:',desc[:300].replace('\n',' / '))
    if ch: print('   CHAPTERS:',' / '.join(ch)[:900])
