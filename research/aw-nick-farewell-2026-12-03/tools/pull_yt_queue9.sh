#!/usr/bin/env bash
# v0.8 (hub, 3 Dec): ONE paced pull of kTnh0xZ2oUA 0:00-2:00 through pace.sh, HLS (m3u8) formats only (lab-notes 2026-11-26:
# the n-challenge hides every DASH format). No --extractor-args, no cookies. Stops at the first error; writes youtube.BLOCKED only on
# OUR OWN bot page / 429 / 403 (never on a pace.sh refusal = exit 75).
cd "$(dirname "$0")/../clips/yt"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
id=kTnh0xZ2oUA
bash "$PACE" youtube yt-dlp --no-warnings -f "270+234/614+234/625+234/232+234/270+233/614+233/232+233/625/620/614/270" \
  --download-sections "*0:00-2:00" --merge-output-format mkv -o "%(id)s_s0000.%(ext)s" --write-info-json \
  "https://www.youtube.com/watch?v=$id" > "pull_${id}_hls.log" 2>&1; rc=$?
if [ $rc -eq 75 ]; then echo "PACE REFUSED (flag set by someone else)"; exit 75; fi
if [ $rc -ne 0 ]; then
  if grep -qiE "Sign in to confirm|not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${id}_hls.log"; then
    echo "$(date '+%F %T') aw-nick-farewell $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${id}_hls.log" | head -1 | cut -c1-160)" > "$FLAG"; echo "BLOCKED"; exit 1; fi
  echo "FAIL $id: $(tail -1 "pull_${id}_hls.log")"; exit 2; fi
f=$(ls ${id}_s0000.* | grep -vE 'json|log' | head -1)
echo "OK $id $f $(ffprobe -v error -show_entries stream=codec_type,width,height,start_time:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
echo QUEUE-DONE
