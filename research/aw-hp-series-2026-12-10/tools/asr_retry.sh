#!/bin/bash
# asr_retry.sh <wav>... : runs tools/asr_run.sh, retrying every 45 s (max 20 tries) while it aborts on commit headroom (exit 3). Never forces past the guard.
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-hp-series-2026-12-10"
for n in $(seq 1 20); do
  out=$(bash "$D/tools/asr_run.sh" "$@" 2>&1); rc=$?
  echo "[$(date +%T)] try $n rc=$rc: $(echo "$out" | tail -2 | tr '\n' ' ')"
  [ $rc -ne 3 ] && exit $rc
  sleep 45
done
echo "gave up after 20 tries (commit headroom stayed < 10 GB)"; exit 3
