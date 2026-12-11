#!/bin/bash
# asr_when_free.sh <wav>... : wait (up to 3 h, 60 s checks) until commit headroom >= 10.5 GB, then run tools/asr_run.sh (which re-checks the 10 GB guard and takes .asr-lock + gpu.lock). Never lowers the guard.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-rdj-2026-12-10"
for i in $(seq 1 180); do
  h=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
  if [ "${h:-0}" -ge 10500 ]; then echo "$(date '+%T') headroom ${h} MB: running ASR"; bash "$D/tools/asr_run.sh" "$@"; exit $?; fi
  [ $((i % 10)) -eq 1 ] && echo "$(date '+%T') headroom ${h} MB: waiting"
  sleep 60
done
echo "gave up after 3 h"; exit 9
