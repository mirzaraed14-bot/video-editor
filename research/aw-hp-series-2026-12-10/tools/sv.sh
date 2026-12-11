#!/bin/bash
# sv.sh <tag> name=value ... : one API search + its video stats, printed by views
cd "X:/Claude Projects/video-editor-client/video-editor"; O=research/aw-hp-series-2026-12-10/api; t=$1; shift
python -I research/deep-research-2026-11-14/yt_api.py aw-hp-series search part=snippet type=video maxResults=50 "$@" > $O/$t.json 2> $O/$t.err || { tail -3 $O/$t.err; exit 1; }
python -I research/aw-hp-series-2026-12-10/tools/ls_search.py $O/$t.json $O/${t}_ids.txt > /dev/null
python -I research/deep-research-2026-11-14/yt_api.py aw-hp-series videos part=snippet,statistics,contentDetails id=$(cat $O/${t}_ids.txt) > $O/v_$t.json 2>> $O/$t.err
python -I research/aw-hp-series-2026-12-10/tools/top.py $O/v_$t.json
