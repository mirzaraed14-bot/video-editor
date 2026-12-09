#!/usr/bin/env bash
# chain2.sh: wait for queue 1 (pid given) to halt on yt/STOP after its one pull, then start queue 2 at once.
# There is no gap in which other sessions' queue runners take the lock. Still one pull at a time: pace.sh serializes every pull.
q1=$1
cd "/x/Claude Projects/video-editor-client/video-editor/research/aw-speed-mandarin-2026-12-09" || exit 1
while kill -0 "$q1" 2>/dev/null; do sleep 1; done
echo "[$(date '+%F %T')] queue 1 ended; starting queue 2"
grep -q "BLOCKED\|PACE REFUSED" yt/queue1.log && { echo "queue 1 hit a flag: not starting queue 2"; exit 75; }
rm -f yt/STOP
exec bash tools/pull.sh \
  5bSypD87MlI 0:00-2:00 s000-200 \
  yNv4HWPNQPw 0:00-0:46 whole \
  vC5B8byCGSU 0:00-0:43 whole \
  x3Jk_9YxcGA 0:00-0:30 whole \
  cXrNlL8WROU 0:00-0:43 whole \
  T1mKnXcwW3A 0:00-2:00 s000-200 \
  T1mKnXcwW3A 1:55-3:14 s155-314 \
  zST57dTAHJ4 0:00-0:52 whole
