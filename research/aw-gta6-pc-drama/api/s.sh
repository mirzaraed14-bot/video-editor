#!/bin/bash
# usage: s.sh <outname> name=value ...   (search via yt_api, label aw-gta6-pc)
out="research/aw-gta6-pc-drama/api/$1.json"; shift
python -I research/deep-research-2026-11-14/yt_api.py aw-gta6-pc search type=video maxResults=50 "$@" > "$out"
