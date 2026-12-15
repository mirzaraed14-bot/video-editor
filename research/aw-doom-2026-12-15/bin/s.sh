#!/bin/bash
# usage: bin/s.sh <tag> <search args...>   -> api/<tag>.search.json, api/<tag>.videos.json, prints table
set -e
cd "X:/Claude Projects/video-editor-client/video-editor"
D=research/aw-doom-2026-12-15
tag=$1; shift
python -I research/deep-research-2026-11-14/yt_api.py aw-doom15 search part=snippet type=video maxResults=50 "$@" > $D/api/$tag.search.json
ids=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d.get('items',[])))" $D/api/$tag.search.json)
python -I research/deep-research-2026-11-14/yt_api.py aw-doom15 videos part=snippet,statistics,contentDetails id=$ids > $D/api/$tag.videos.json
python -I $D/bin/table.py $D/api/$tag.videos.json
