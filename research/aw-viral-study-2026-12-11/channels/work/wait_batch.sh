#!/usr/bin/env bash
# wait_batch.sh <N pulled files>: sheets + wav + one ASR job for everything new, then exit (one wake-up). Exits early on a block or when the puller ends.
C=research/aw-viral-study-2026-12-11/channels; N=$1
while :; do
  n=$(ls $C/pulls/*.mkv 2>/dev/null | wc -l)
  [ "$n" -ge "$N" ] && break
  grep -qE "BLOCK|queue done|STOP|36 pulls" $C/work/pull.log && break
  sleep 20
done
sleep 5
for p in $C/pulls/*.mkv; do id=$(basename "$p" .mkv); [ -f "$C/frames/s/${id}_1.jpg" ] || python $C/work/sheet.py "$p" "$C/frames/s/$id" 10 170 >/dev/null
 [ -f "$C/asr/$id.wav" ] || ffmpeg -v error -y -i "$p" -vn -ac 1 -ar 16000 "$C/asr/$id.wav"; done
w=(); for f in $C/asr/*.wav; do [ -f "$f.words.json" ] || w+=("$f"); done
[ ${#w[@]} -gt 0 ] && bash $C/work/asr_run.sh "${w[@]}"
cat $C/work/pull.log; ls $C/asr/*.lines.txt | wc -l
