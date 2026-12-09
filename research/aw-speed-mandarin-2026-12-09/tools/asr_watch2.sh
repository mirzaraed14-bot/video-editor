#!/usr/bin/env bash
# asr_watch.sh: as each pulled .mkv lands in yt/, extract a 16 kHz mono WAV (silent: ffmpeg writes a file, nothing plays) and run
# ONE asr_run.sh job on it (zh with prompt, zh without prompt, en), under the machine locks. Ends when both queues are done.
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-speed-mandarin-2026-12-09" || exit 1
mkdir -p asr
while kill -0 17431 2>/dev/null; do sleep 5; done  # let the first watcher (pid 17431) finish first: no double runs
while true; do
  for f in yt/*.mkv; do
    [ -e "$f" ] || continue
    b=$(basename "$f" .mkv); w="asr/$b.wav"
    [ -e "$w.en.json" ] && continue
    [ -e "$w.fail" ] && continue
    # skip a file still being merged (size changing)
    s1=$(stat -c %s "$f"); sleep 3; s2=$(stat -c %s "$f"); [ "$s1" = "$s2" ] || continue
    [ -e "$w" ] || ffmpeg -nostdin -v error -y -i "$f" -vn -ac 1 -ar 16000 "$w"
    echo "[$(date '+%F %T')] ASR $b"
    bash tools/asr_run.sh "$w:zh" "$w:zhnp" "$w:en"
    [ -e "$w.en.json" ] || { echo "ASR FAILED on $b: not retried (delete $w.fail to retry)"; touch "$w.fail"; }
  done
  if grep -q "QUEUE-DONE\|halting\|BLOCKED\|REFUSED\|FAIL\|not starting" yt/queue4.log 2>/dev/null; then
    left=0; for f in yt/*.mkv; do b=$(basename "$f" .mkv); [ -e "asr/$b.wav.en.json" ] || [ -e "asr/$b.wav.fail" ] || left=1; done
    [ $left = 0 ] && { echo "ALL-ASR-DONE"; exit 0; }
  fi
  sleep 20
done
