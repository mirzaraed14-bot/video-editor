#!/usr/bin/env bash
# chain5.sh <pid of queue 4's pull.sh>: when queue 4 ends cleanly, pull stream 25:00-27:00 (the reunion runs past 23:00:
# hug ~23:00, then gifts, the English lesson and the translator app). Same pull.sh rules.
q=$1
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-speed-mandarin-2026-12-09" || exit 1
while kill -0 "$q" 2>/dev/null; do sleep 1; done
grep -q "QUEUE-DONE" yt/queue4.log || { echo "queue 4 did not end cleanly: not starting queue 5"; exit 3; }
echo "[$(date '+%F %T')] queue 4 done; starting queue 5"
exec bash tools/pull.sh FWJVFJXMqPU 25:00-27:00 s1500-1620
