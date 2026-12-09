#!/usr/bin/env bash
# chain4.sh <pid of queue 3's pull.sh>: when queue 3 ends cleanly, pull the Uncle Goose reunion from Speed's own 7 Dec stream
# (FWJVFJXMqPU; comment "21:16 uncle is back!!", 160 likes, api/16). Two 2:00 sections, same pull.sh rules.
q=$1
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-speed-mandarin-2026-12-09" || exit 1
while kill -0 "$q" 2>/dev/null; do sleep 1; done
grep -q "QUEUE-DONE" yt/queue3.log || { echo "queue 3 did not end cleanly: not starting queue 4"; exit 3; }
echo "[$(date '+%F %T')] queue 3 done; starting queue 4"
exec bash tools/pull.sh FWJVFJXMqPU 21:00-23:00 s1260-1380 FWJVFJXMqPU 23:00-25:00 s1380-1500
