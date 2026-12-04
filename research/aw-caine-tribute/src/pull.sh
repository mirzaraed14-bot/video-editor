#!/usr/bin/env bash
# aw-caine research pulls: one stream at a time through pace.sh (180 s apart), sections <= 2 min, stop at the FIRST block.
set -u
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-caine-tribute/src"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
FMT='bv*[vcodec^=avc1][height<=1080]+ba[ext=m4a]/b[vcodec^=avc1]/bv*[height<=1080]+ba/b'
pull() { # id name section
  local id=$1 name=$2 sec=$3
  echo "=== $(date '+%T') $id $name $sec"
  bash "$PACE" youtube yt-dlp --no-playlist --no-cookies -f "$FMT" --download-sections "*$sec" --force-keyframes-at-cuts \
     -o "${id}_${name}.%(ext)s" --print-to-file "%(height)s %(fps)s %(vcodec)s %(acodec)s %(title)s" "${id}_${name}.info.txt" \
     "https://www.youtube.com/watch?v=$id" > "${id}_${name}.log" 2>&1
  local rc=$?
  tail -3 "${id}_${name}.log"
  if grep -qiE "confirm you.re not a bot|HTTP Error 429|HTTP Error 403|Sign in to confirm" "${id}_${name}.log"; then
    echo "$(date '+%F %T') aw-caine: $(grep -iE 'bot|429|403' "${id}_${name}.log" | head -1)" > "$FLAG"; echo "BLOCKED -> flag written, stopping"; exit 3
  fi
  [ $rc -eq 75 ] && { echo "flag present, stopping"; exit 75; }
}
pull _HxxSuzWVWM smooth2023 "0:00-1:02"
pull Kepzl6xLIeY rosstelling "0:00-0:59"
pull b44PDdtW0xY maxwellad1971 "0:00-0:33"
pull PfF_LA0bD5U tdkr_cafe "0:27-2:27"
pull zMic9jAy1CY pagesix1998 "0:00-2:00"
echo "ALL DONE $(date '+%T')"
