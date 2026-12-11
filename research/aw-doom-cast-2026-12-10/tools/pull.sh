#!/usr/bin/env bash
# pull.sh (aw-doom-cast fork of aw-rdj-doomsday, itself a fork 10 Dec 2026 of aw-hp-newcast, fork of aw-hp-speed, fork of aw-speed-mandarin, 9 Dec 2026; forked from aw-gambon-felton): paced YouTube section pulls, ONE at a time through pace.sh (180 s cooldown held by pace.sh).
# Pattern from research/aw-theory-book-2026-12-05/tools/pull_two.sh: HLS (m3u8) only, sections <= 2 min, no cookies / proxies /
# extractor-args / captions / comments / playlists. Stops at the first error; on a bot page / 429 / 403 writes youtube.BLOCKED.
# Never kill mid-pull: stop between pulls with `touch dl/STOP`.
#   bash tools/pull.sh <id> <start-end> <tag> [<id> <start-end> <tag> ...]     e.g. 4Jbm-PimVL0 0:00-2:00 s0-120
OUTD="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-cast-2026-12-10/src"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
FLAG="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
mkdir -p "$OUTD"; cd "$OUTD" || exit 1
[ -e "$FLAG" ] && { echo "youtube.BLOCKED is set: not starting"; exit 75; }
FMT='bv*[protocol^=m3u8][vcodec^=avc1]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]'
while [ $# -ge 3 ]; do
  id=$1; sec=$2; tag=$3; shift 3
  [ -f "$OUTD/STOP" ] && { echo "STOP file: halting before $id $tag"; exit 0; }
  out="${id}_${tag}"
  ls -- "$out".mkv "$out".mp4 >/dev/null 2>&1 && { echo "have $out"; continue; }
  echo "[$(date '+%F %T')] start $id $sec"
  bash "$PACE" youtube yt-dlp --no-warnings --no-playlist -f "$FMT" --download-sections "*$sec" \
    --merge-output-format mkv -o "${out}.%(ext)s" -- "https://www.youtube.com/watch?v=$id" > "pull_${out}.log" 2>&1; rc=$?
  if [ $rc -eq 75 ]; then echo "PACE REFUSED (the flag is set)"; exit 75; fi
  if [ $rc -ne 0 ]; then
    if grep -qiE "Sign in to confirm|not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "pull_${out}.log"; then
      [ -e "$FLAG" ] || echo "$(date "+%F %T") aw-doom-cast $(grep -iE 'Sign in to confirm|bot|429|403|Too Many' "pull_${out}.log" | head -1 | cut -c1-160)" > "$FLAG"
      echo "BLOCKED at $id"; exit 1; fi
    echo "FAIL $id: $(tail -1 "pull_${out}.log")"; exit 2; fi
  f=$(ls -- "$out".* | grep -vE 'json|log' | head -1)
  echo "[$(date '+%F %T')] OK $id $f $(ffprobe -v error -show_entries stream=codec_type,width,height,start_time:format=duration -of csv=p=0 "$f" | tr '\n' ' ')"
done
echo QUEUE-DONE
