#!/usr/bin/env bash
# s.sh <tag> name=value... : one API search + videos details, table sorted by views
cd "/x/Claude Projects/video-editor-client/video-editor"
D=presets/youtube-shorts/afterhours-faceless/research/tga-2026-12-11
tag=$1; shift
python -I research/deep-research-2026-11-14/yt_api.py gta6-faceless search part=snippet type=video maxResults=50 "$@" > $D/$tag.search.json || exit $?
ids=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d['items']))" $D/$tag.search.json)
python -I research/deep-research-2026-11-14/yt_api.py gta6-faceless videos part=snippet,statistics,contentDetails id=$ids > $D/$tag.videos.json
python -I - $D/$tag.videos.json <<'PY'
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
r=[(int(i['statistics'].get('viewCount',0)),i['id'],i['contentDetails']['duration'][2:],i['snippet']['publishedAt'][5:16],i['snippet']['channelTitle'][:24],i['snippet']['title'][:95]) for i in d['items']]
for x in sorted(r,reverse=True)[:40]: print(*x,sep=' | ')
PY
