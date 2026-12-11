#!/bin/bash
# asr_when_free.sh <wav>... : wait (max 3 h) until commit headroom >= 10.5 GB, then ONE asr_run.sh call. Never lowers the guard.
cd "$(dirname "$0")/.." || exit 1
for i in $(seq 1 180); do
  h=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
  if [ "${h:-0}" -ge 10500 ]; then echo "[$(date '+%F %T')] headroom ${h} MB: running"; bash tools/asr_run.sh "$@"; echo "[$(date '+%F %T')] asr rc=$?"; exit 0; fi
  [ $((i % 10)) -eq 1 ] && echo "[$(date '+%F %T')] headroom ${h} MB < 10.5 GB, waiting"
  sleep 60
done
echo "[$(date '+%F %T')] gave up after 3 h"; exit 5
