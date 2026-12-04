#!/usr/bin/env bash
# Queue 8: the 240K "Nick Eh 30 situation is crazy" Short (painting freshness check, cold-read 3 L11), one stream through pace.sh.
cd "$(dirname "$0")/../clips/yt"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
while read id sec tag; do
  [ -z "$id" ] && continue; ls "${id}_$tag".mp4 >/dev/null 2>&1 && continue
  bash "$PACE" youtube yt-dlp --no-warnings -f "bv*[vcodec^=avc1][height<=1920]+ba[ext=m4a]/bv*+ba/b" --download-sections "*$sec" -o "%(id)s_$tag.%(ext)s" "https://www.youtube.com/watch?v=$id" > "pull_${id}_$tag.log" 2>&1; rc=$?
  if [ $rc -eq 75 ]; then echo "PACE REFUSED (flag set by someone else) at $id"; exit 75; fi
  if [ $rc -ne 0 ]; then
    if grep -qiE "Sign in to confirm|bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${id}_$tag.log"; then
      echo "$(date '+%F %T') aw-nick-farewell $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${id}_$tag.log" | head -1 | cut -c1-160)" > "$FLAG"; echo "BLOCKED at $id"; exit 1; fi
    echo "FAIL $id $tag: $(tail -1 "pull_${id}_$tag.log")"; continue; fi
  f="${id}_$tag.mp4"; echo "OK $id $tag $(ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done <<'L'
uyeY7F5D-Ys 0:00-0:16 full
L
echo QUEUE-DONE
