#!/usr/bin/env bash
# waits for queue_4 to reach zilOvePz6wI, halts it after that pull, then pulls KoreaFilm's clean gift lines first
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
while ! grep -q "start zilOvePz6wI" "$D/src/queue_4.log"; do grep -qE "BLOCKED|PACE REFUSED|not starting" "$D/src/queue_4.log" && { echo "queue_4 blocked: not starting"; exit 1; }; sleep 10; done
touch "$D/src/STOP"
while ! grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue_4.log"; do sleep 15; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue_4.log" && { echo "queue_4 ended blocked: not starting"; exit 1; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  y3qhSUW4vfk 1:56-3:26 kf-gift-b \
  8qyvPfgYeR8 4:00-6:00 gma-0400 \
  8qyvPfgYeR8 6:00-7:22 gma-0600 \
  8fkHViwEtCY 0:00-2:00 tenews-0000 \
  _-9aU3yGKds 0:00-2:00 kf-daughter
