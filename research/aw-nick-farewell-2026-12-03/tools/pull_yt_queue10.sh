#!/usr/bin/env bash
# v0.8 follow-up (hub OK, 3 Dec ~14:00 PKT): ONE audio-only paced pull of kTnh0xZ2oUA (a 37 s Short), HLS original-English audio
# id 234-6 (the language suffix; a bare 234 matches nothing). Through pace.sh; no cookies / proxies / --extractor-args / captions.
# Writes youtube.BLOCKED only on OUR OWN bot page / 429 / 403 (never on a pace.sh refusal = exit 75).
cd "$(dirname "$0")/../clips/yt"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
id=kTnh0xZ2oUA
bash "$PACE" youtube yt-dlp --no-warnings -f "234-6" -o "%(id)s_audio.%(ext)s" "https://www.youtube.com/watch?v=$id" > "pull_${id}_audio.log" 2>&1; rc=$?
if [ $rc -eq 75 ]; then echo "PACE REFUSED (flag set by someone else)"; exit 75; fi
if [ $rc -ne 0 ]; then
  if grep -qiE "Sign in to confirm|not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${id}_audio.log"; then
    echo "$(date '+%F %T') aw-nick-farewell $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${id}_audio.log" | head -1 | cut -c1-160)" > "$FLAG"; echo "BLOCKED"; exit 1; fi
  echo "FAIL $id: $(tail -1 "pull_${id}_audio.log")"; exit 2; fi
f=$(ls ${id}_audio.* | head -1)
echo "OK $id $f $(ffprobe -v error -show_entries stream=codec_type,codec_name,sample_rate,channels,start_time:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
echo QUEUE-DONE
