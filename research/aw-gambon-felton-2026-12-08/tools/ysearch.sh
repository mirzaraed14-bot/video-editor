#!/usr/bin/env bash
# ysearch.sh <tag> <query> [extra name=value ...] : one yt_api.py search (aw-gambon lane), then a videos call for stats. Output api/<tag>.json + api/<tag>.videos.json
ROOT="/x/Claude Projects/video-editor-client/video-editor"; cd "$ROOT" || exit 1
A="research/aw-gambon-felton-2026-12-08/api"; tag=$1; q=$2; shift 2
python -I research/deep-research-2026-11-14/yt_api.py aw-gambon search part=snippet type=video maxResults=25 q="$q" "$@" > "$A/$tag.json" 2> "$A/$tag.err" || { cat "$A/$tag.err"; exit 1; }
ids=$(python -I -c "import json,sys; print(','.join(i['id']['videoId'] for i in json.load(open(sys.argv[1],encoding='utf-8')).get('items',[])))" "$A/$tag.json")
[ -z "$ids" ] && { echo "$tag: no results"; exit 0; }
python -I research/deep-research-2026-11-14/yt_api.py aw-gambon videos part=snippet,statistics,contentDetails id="$ids" > "$A/$tag.videos.json" 2>> "$A/$tag.err"
python -I -c "
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
d=json.load(open(sys.argv[1],encoding='utf-8'))
def dur(s):
  m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s); h,mi,se=[int(x or 0) for x in m.groups()]; return h*3600+mi*60+se
print('==',sys.argv[2])
for v in d.get('items',[]):
  s=v['snippet']; st=v['statistics']
  print(v['id'], st.get('viewCount'), st.get('likeCount'), st.get('commentCount'), dur(v['contentDetails']['duration']),'s', s['publishedAt'][:10], '|', s['channelTitle'], '|', s['title'][:110])
" "$A/$tag.videos.json" "$tag: $q"
tail -1 "$A/$tag.err"
