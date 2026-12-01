#!/bin/bash
# dl.sh: reads dlq.tsv (url<TAB>name<TAB>section like *0:00-2:00); one pace.sh call per line, sections <= 2 min; stops on any block.
cd "$(dirname "$0")"; R="/x/Claude Projects/video-editor-client/video-editor"; PACE="$R/projects/_onyx-batch2-2026-10/pace.sh"; LK="$R/projects/_onyx-batch2-2026-10/.locks"
OUT=src; touch dlq.tsv dl-done.txt
while true; do
  [ -e "$LK/youtube.BLOCKED" ] && { echo "$(date +%T) youtube.BLOCKED present, stop" >> dl.log; exit 75; }
  line=$(grep -vxFf dl-done.txt dlq.tsv | head -1)
  if [ -z "$line" ]; then [ -f STOP ] && exit 0; sleep 10; continue; fi
  url=$(echo "$line"|cut -f1); name=$(echo "$line"|cut -f2); sec=$(echo "$line"|cut -f3); FMT=$(echo "$line"|cut -f4)
  if [ -n "$sec" ]; then X=(--download-sections "$sec" --force-keyframes-at-cuts); else X=(); fi
  echo "$(date +%T) START $name $sec" >> dl.log
  bash "$PACE" youtube yt-dlp --ignore-config --no-update -q --no-warnings --no-playlist -f "${FMT:-bv*[height<=1920][width<=1920][vcodec^=avc1]+ba/bv*[height<=1920][width<=1920]+ba/b}" --merge-output-format mp4 "${X[@]}" -o "$OUT/$name.%(ext)s" -- "$url" >> dl.log 2>&1; rc=$?
  echo "$(date +%T) rc=$rc $name $(ls -la $OUT/$name.mp4 2>/dev/null|awk '{print $5}')" >> dl.log
  echo "$line" >> dl-done.txt
  [ $rc -eq 75 ] && { echo "STOP75" >> dl.log; exit 75; }
  tail -5 dl.log | grep -qiE "HTTP Error 403|HTTP Error 429|not a bot|Sign in to confirm" && { echo "$(date '+%F %T') gta6-drama yt-dlp bot/403/429 on $name" > "$LK/youtube.BLOCKED"; echo "STOP403 flag written" >> dl.log; exit 75; }
done
