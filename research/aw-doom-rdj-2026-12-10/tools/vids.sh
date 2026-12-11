#!/usr/bin/env bash
# vids.sh <search.json stem>: fetch stats for a search result file (1 unit per 50 ids) and list them by views
A="$(dirname "$0")/../api"
ids=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d.get('items',[]) if i['id'].get('videoId')))" "$A/$1.json")
[ -z "$ids" ] && { echo "no ids in $1"; exit 1; }
python -I research/deep-research-2026-11-14/yt_api.py aw-doom-rdj videos part=snippet,statistics,contentDetails "id=$ids" > "$A/$1_v.json" 2>"$A/$1_v.err"
MINV=${MINV:-0} python -I "$(dirname "$0")/list_api.py" "$A/$1_v.json" | head -${N:-30}
