#!/usr/bin/env bash
# One YouTube pull at a time through pace.sh (180 s cool-down). Shorts only or sections <= 2 min. Stops at the first error;
# writes youtube.BLOCKED only on OUR OWN bot page / 429 / 403 (never on a pace.sh refusal = exit 75).
cd "$(dirname "$0")/../clips/yt"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
while read id sec; do
  [ -z "$id" ] && continue; ls "$id".mp4 "$id".mkv "$id".webm >/dev/null 2>&1 && continue
  extra=(); [ -n "$sec" ] && extra=(--download-sections "*$sec")
  bash "$PACE" youtube yt-dlp --no-warnings -f "bv*[vcodec^=avc1][height<=1920]+ba[ext=m4a]/bv*+ba/b" "${extra[@]}" -o "%(id)s.%(ext)s" --write-info-json "https://www.youtube.com/watch?v=$id" > "pull_$id.log" 2>&1; rc=$?
  if [ $rc -eq 75 ]; then echo "PACE REFUSED (flag set by someone else) at $id"; exit 75; fi
  if [ $rc -ne 0 ]; then
    if grep -qiE "Sign in to confirm|bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_$id.log"; then
      echo "$(date '+%F %T') aw-nick-farewell $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_$id.log" | head -1 | cut -c1-160)" > "$FLAG"; echo "BLOCKED at $id"; exit 1; fi
    echo "FAIL $id: $(tail -1 "pull_$id.log")"; continue; fi
  f=$(ls "$id".* | grep -vE 'json|log' | head -1); echo "OK $id $f $(ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done <<'L'
dGlkFgwdCCk
9ctUWiNnUz8
YoHV-7HrcfY 0:00-2:00
9oT33G3dUB0
Qi_Bn9NitAY
2ituxNve1Q4
L
echo QUEUE-DONE
echo QUEUE-DONE
