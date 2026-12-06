#!/usr/bin/env bash
# pull_refs.sh: the aw-style-upgrade reference Shorts (all >= 500K, numbers in ../api/latest_shorts_500k.txt), ONE paced pull at a
# time through pace.sh (180 s cooldown held by pace.sh itself), HLS (m3u8) formats only, section 0:00-2:00, no cookies / proxies /
# extractor-args / captions / comments / playlists. Stops at the first error. Writes youtube.BLOCKED only on OUR OWN bot page /
# 429 / 403 (never on a pace.sh refusal = exit 75). Never kill this script mid-pull: stop it only between pulls (touch STOP).
OUTD="/x/Claude Projects/video-editor-client/video-editor/research/aw-style-upgrade-2026-12-05/refs/yt"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
mkdir -p "$OUTD"; cd "$OUTD" || exit 1
FMT='bv*[protocol^=m3u8][vcodec^=avc1]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]'
for id in "$@"; do
  [ -f "$OUTD/STOP" ] && { echo "STOP file: halting before $id"; exit 0; }
  ls "${id}".* >/dev/null 2>&1 && ls "${id}".* | grep -qvE 'json|log' && { echo "have $id"; continue; }
  echo "[$(date '+%T')] start $id"
  bash "$PACE" youtube yt-dlp --no-warnings --no-playlist -f "$FMT" --download-sections "*0:00-2:00" \
    --merge-output-format mkv -o "%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" > "pull_${id}.log" 2>&1; rc=$?
  if [ $rc -eq 75 ]; then echo "PACE REFUSED (flag set by someone else)"; exit 75; fi
  if [ $rc -ne 0 ]; then
    if grep -qiE "Sign in to confirm|not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${id}.log"; then
      echo "$(date '+%F %T') aw-style-upgrade $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${id}.log" | head -1 | cut -c1-160)" > "$FLAG"
      echo "BLOCKED at $id"; exit 1; fi
    echo "FAIL $id: $(tail -1 "pull_${id}.log")"; exit 2; fi
  f=$(ls ${id}.* | grep -vE 'json|log' | head -1)
  echo "[$(date '+%T')] OK $id $f $(ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done
echo QUEUE-DONE
