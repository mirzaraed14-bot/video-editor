#!/usr/bin/env bash
# works through queue.txt one Short at a time; re-reads the file each time; stops on any block sign. Run from the repo root.
C=research/aw-viral-study-2026-12-11/channels; P=$C/pulls; F=projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED
while :; do
  [ -f "$C/work/STOP" ] && { echo "STOP file"; exit 0; }
  [ -f "$F" ] && { echo "BLOCKED by a flag: $(cat $F)"; exit 75; }
  n=$(ls $P/*.log 2>/dev/null | wc -l); [ "$n" -ge 36 ] && { echo "36 pulls used"; exit 0; }
  line=""; while read -r id s; do [ -z "$id" ] && continue; [ -f "$P/$id.log" ] || { line="$id $s"; break; }; done < $C/work/queue.txt
  [ -z "$line" ] && { echo "queue done"; exit 0; }
  set -- $line; id=$1; m=$(( $2/60 )); s=$(printf %02d $(( $2%60 )))
  touch "$P/$id.log"
  bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp --no-warnings --no-playlist -f "bv*[protocol^=m3u8][vcodec^=avc1][width<=720]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]" --download-sections "*0:00-$m:$s" --merge-output-format mkv -o "$P/$id.%(ext)s" -- "https://www.youtube.com/watch?v=$id" > "$P/$id.log" 2>&1
  rc=$?
  if grep -qiE "confirm you.?re not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "$P/$id.log"; then
    [ -f "$F" ] || echo "$(date '+%F %T') aw-study-channels yt-dlp on $id: $(grep -iE 'bot|429|403' "$P/$id.log" | head -1 | cut -c1-200)" > "$F"
    echo "BLOCK SIGN on $id"; exit 75; fi
  [ -s "$P/$id.mkv" ] && echo "$(date '+%T') ok $id" || echo "$(date '+%T') rc=$rc NO FILE $id"
done
