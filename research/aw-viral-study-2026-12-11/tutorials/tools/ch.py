import json,subprocess,sys
Y=['python','-I','X:/Claude Projects/video-editor-client/video-editor/research/deep-research-2026-11-14/yt_api.py','aw-study-tutorials']
for h in sys.argv[1:]:
    r=subprocess.run(Y+['channels','part=snippet,statistics',('id=' if h.startswith('UC') and len(h)==24 else 'forHandle=')+h],capture_output=True)
    try: its=json.loads(r.stdout.decode('utf8')).get('items',[])
    except Exception as e: print(h,'ERR',r.stdout[:120],r.stderr[-200:]); continue
    if not its: print(h,'-- none'); continue
    c=its[0];s=c['statistics']; print(h,c['id'],c['snippet']['title'],'| subs',s.get('subscriberCount'),'views',s.get('viewCount'),'videos',s.get('videoCount'),'| since',c['snippet']['publishedAt'][:10],'|',c['snippet']['description'][:120].replace('\n',' '))
