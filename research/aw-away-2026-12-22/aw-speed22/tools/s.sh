#!/bin/bash
# usage: tools/s.sh <tag> <extra search params...>   (run from repo root)
# one search (100 units) + one videos call (1 unit); prints views-sorted list
set -e
T=$1; shift
D=research/aw-away-2026-12-22/aw-speed22/api
python -I research/deep-research-2026-11-14/yt_api.py aw-speed22 search part=snippet type=video maxResults=50 "$@" > $D/s_$T.json
IDS=$(python -I -c "import json,sys;d=json.load(open(sys.argv[1],encoding='utf-8'));print(','.join(i['id']['videoId'] for i in d['items']))" $D/s_$T.json)
python -I research/deep-research-2026-11-14/yt_api.py aw-speed22 videos part=snippet,statistics,contentDetails id=$IDS > $D/v_$T.json
python -I research/aw-away-2026-12-22/aw-speed22/tools/show.py $D/v_$T.json
