"""mine_viral.py: every YouTube video with stats in the API answers already on disk whose title/description/tags is Harry Potter, newest count kept."""
import json,glob,re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
HP=re.compile(r"harry potter|hogwarts|hermione|voldemort|dumbledore|\bsnape\b|hagrid|draco|malfoy|weasley|radcliffe|rupert grint|emma watson|tom felton|alan rickman|gryffindor|slytherin|wizarding|dominic mclaughlin|arabella stanton|alastair stout|paapa|lithgow|daniel rad",re.I)
out={}
files=[f for f in glob.glob('**/*.json',recursive=True)]
n=0
for f in files:
    try:
        if os.path.getsize(f)>40e6: continue
        d=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    st=[d]
    while st:
        x=st.pop()
        if isinstance(x,dict):
            if 'statistics' in x and 'snippet' in x and 'viewCount' in (x['statistics'] or {}):
                n+=1; s=x['snippet']; v=int(x['statistics']['viewCount']); i=x['id'] if isinstance(x['id'],str) else x['id'].get('videoId')
                t=s.get('title','')+' '+' '.join(s.get('tags',[]) or [])
                if HP.search(t) and (i not in out or v>out[i][0]): out[i]=(v,s['publishedAt'][:10],s.get('channelTitle',''),s.get('title',''),(x.get('contentDetails')or{}).get('duration',''),int(x['statistics'].get('commentCount',0) or 0))
            st.extend(x.values())
        elif isinstance(x,list): st.extend(x)
print('files',len(files),'video records',n,'HP videos',len(out))
json.dump(out,open('aw-hp-series-2026-12-10/api/hp_mined.json','w',encoding='utf-8'))
def show(rows,k=60):
    for i,r in rows[:k]: print(f'{r[0]:>11,} {r[1]} {r[4][2:]:>7} {i} {r[2][:22]:22} {r[3][:95]}')
rows=sorted(out.items(),key=lambda x:-x[1][0])
print('== since 2026-08-01, 300K+'); show([r for r in rows if r[1][1]>='2026-08-01' and r[1][0]>=300000],90)
