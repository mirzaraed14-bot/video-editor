#!/usr/bin/env bash
# auto_asr.sh <stem>... : for each src/<stem>.mkv, wait until queue_2.log says OK for it, make a 16k mono wav, run the CPU ASR (locks inside asr_run_cpu.sh). One job at a time.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
for stem in "$@"; do
  while ! cat "$D"/src/queue_*.log | grep -q "OK .* ${stem}.mkv"; do
    grep -qE "QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED|not starting" "$D/src/queue_3.log" 2>/dev/null && ! cat "$D"/src/queue_*.log | grep -q "OK .* ${stem}.mkv" && { echo "queue ended without $stem"; continue 2; }
    sleep 20; done
  [ -f "$D/src/${stem}.wav.lines.txt" ] && { echo "have $stem"; continue; }
  ffmpeg -nostdin -loglevel error -y -i "$D/src/${stem}.mkv" -vn -ac 1 -ar 16000 "$D/src/${stem}.wav"
  echo "[$(date '+%T')] asr $stem"; bash "$D/tools/asr_run_cpu.sh" "$D/src/${stem}.wav"
done
echo AUTO-ASR-DONE
