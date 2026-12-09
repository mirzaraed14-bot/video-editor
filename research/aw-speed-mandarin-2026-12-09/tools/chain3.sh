#!/usr/bin/env bash
# chain3.sh <pid of queue 2's pull.sh>: when queue 2 ends cleanly, pull the street conversation at once (no lock gap).
q=$1
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-speed-mandarin-2026-12-09" || exit 1
while kill -0 "$q" 2>/dev/null; do sleep 1; done
grep -q "QUEUE-DONE" yt/queue2.log || { echo "queue 2 did not end cleanly: not starting queue 3"; exit 3; }
echo "[$(date '+%F %T')] queue 2 done; starting queue 3"
exec bash tools/pull.sh XftdC_Yjq-8 0:00-1:12 whole
