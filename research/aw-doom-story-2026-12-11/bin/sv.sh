#!/usr/bin/env bash
# sv.sh <name> search args... : one API search, then a videos call for stats, saved in api/
cd "X:/Claude Projects/video-editor-client/video-editor"; n=$1; shift
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
A=research/aw-doom-story-2026-12-11/api
python -I research/deep-research-2026-11-14/yt_api.py aw-doom-story search type=video part=snippet maxResults=50 "$@" > $A/s_$n.json || exit $?
ids=$(python -I -c "import json,sys;print(','.join(i['id']['videoId'] for i in json.load(open(sys.argv[1],encoding='utf-8'))['items']))" $A/s_$n.json)
python -I research/deep-research-2026-11-14/yt_api.py aw-doom-story videos part=snippet,statistics,contentDetails id=$ids > $A/v_$n.json
python -I research/aw-doom-story-2026-12-11/bin/show.py $A/v_$n.json | sort -t' ' -k2 -n -r
