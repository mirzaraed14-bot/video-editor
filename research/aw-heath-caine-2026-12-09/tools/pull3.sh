#!/usr/bin/env bash
# pull3.sh = pull2.sh + a 20 s gap before each pull (hub round-robin). pull2.sh = pull.sh with the media-file pick fixed (aw-heath-caine, 9 Dec 2026; forked from research/aw-gambon-felton-2026-12-08/tools/pull.sh): paced YouTube section pulls, ONE at a time through pace.sh (180 s cooldown held by pace.sh).
# Pattern from research/aw-theory-book-2026-12-05/tools/pull_two.sh: HLS (m3u8) only, sections <= 2 min, no cookies / proxies /
# extractor-args / captions / comments / playlists. Stops at the first error; on a bot page / 429 / 403 writes youtube.BLOCKED.
# Never kill mid-pull: stop between pulls with `touch dl/STOP`.
#   bash tools/pull.sh <id> <start-end> <tag> [<id> <start-end> <tag> ...]     e.g. 4Jbm-PimVL0 0:00-2:00 s0-120
OUTD="/x/Claude Projects/video-editor-client/video-editor/research/aw-heath-caine-2026-12-09/dl"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
mkdir -p "$OUTD"; cd "$OUTD" || exit 1
[ -e "$FLAG" ] && { echo "youtube.BLOCKED is set: not starting"; exit 75; }
FMT='bv*[protocol^=m3u8][vcodec^=avc1]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]'
while [ $# -ge 3 ]; do
  id=$1; sec=$2; tag=$3; shift 3
  [ -f "$OUTD/STOP" ] && { echo "STOP file: halting before $id $tag"; exit 0; }
  sleep 20  # round-robin gap the hub asked for (9 Dec ~04:10 PKT): let other sessions win pace.sh between my pulls
  out="${id}_${tag}"
  { [ -f "$out.mkv" ] || [ -f "$out.mp4" ]; } && { echo "have $out"; continue; }
  echo "[$(date '+%F %T')] start $id $sec"
  bash "$PACE" youtube yt-dlp --no-warnings --no-playlist -f "$FMT" --download-sections "*$sec" \
    --merge-output-format mkv --write-info-json --print-to-file "%(height)s %(fps)s %(vcodec)s %(upload_date)s %(uploader)s | %(title)s" "${out}.info.txt" -o "${out}.%(ext)s" -- "https://www.youtube.com/watch?v=$id" > "pull_${out}.log" 2>&1; rc=$?
  if [ $rc -eq 75 ]; then echo "PACE REFUSED (the flag is set)"; exit 75; fi
  if [ $rc -ne 0 ]; then
    if grep -qiE "Sign in to confirm|not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${out}.log"; then
      echo "$(date '+%F %T') aw-heath-caine $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${out}.log" | head -1 | cut -c1-160)" > "$FLAG"
      echo "BLOCKED at $id"; exit 1; fi
    echo "FAIL $id: $(tail -1 "pull_${out}.log")"; exit 2; fi
  f=$(ls -- "$out".* | grep -vE 'json|log|txt|wav' | head -1)
  echo "[$(date '+%F %T')] OK $id $f $(ffprobe -v error -show_entries stream=codec_type,width,height,start_time:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done
echo QUEUE-DONE
