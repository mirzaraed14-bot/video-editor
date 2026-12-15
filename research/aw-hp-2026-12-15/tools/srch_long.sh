#!/usr/bin/env bash
# srch_long.sh <tag> <query> <since> : any-duration search by relevance, + videos stats
set -e
cd "X:/Claude Projects/video-editor-client/video-editor"
OUT=research/aw-hp-2026-12-15/api
tag="$1"; q="$2"; since="$3"
python -I research/deep-research-2026-11-14/yt_api.py aw-hp15 search part=snippet type=video "q=$q" order=relevance maxResults=50 "publishedAfter=${since}T00:00:00Z" > "$OUT/$tag.json" 2> "$OUT/$tag.err"
ids=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d.get('items',[]) if i['id'].get('videoId')))" "$OUT/$tag.json")
python -I research/deep-research-2026-11-14/yt_api.py aw-hp15 videos part=snippet,statistics,contentDetails "id=$ids" > "$OUT/v_$tag.json" 2>> "$OUT/$tag.err"
tail -2 "$OUT/$tag.err"
