#!/bin/bash
# usage: tools/s.sh <tag> <extra search params...>   (run from repo root)
# one search (100 units) + one videos call (1 unit); prints views-sorted list
set -e
T=$1; shift
D=research/aw-speed-2026-12-14/api
python -I research/deep-research-2026-11-14/yt_api.py aw-speed14 search part=snippet type=video maxResults=50 "$@" > $D/s_$T.json
IDS=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d['items']))" $D/s_$T.json)
python -I research/deep-research-2026-11-14/yt_api.py aw-speed14 videos part=snippet,statistics,contentDetails id=$IDS > $D/v_$T.json
python -I -c "
import json,sys;sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
r=[(int(i['statistics'].get('viewCount',0)),i['id'],i['contentDetails']['duration'],i['snippet']['publishedAt'][:10],i['snippet']['channelTitle'][:22],i['snippet']['title'][:95]) for i in d['items']]
r.sort(reverse=True)
for x in r: print(*x)
" $D/v_$T.json
