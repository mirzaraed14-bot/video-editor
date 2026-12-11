#!/usr/bin/env bash
# queue_2 (21:0x 10 Dec): waits for queue_1 to halt on src/STOP, removes STOP, then pulls in the advisor's order.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
while ! grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue_1.log"; do sleep 20; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue_1.log" && { echo "queue_1 ended blocked: not starting"; exit 1; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  Grd_L0JjeOk 0:00-0:48 marvel-clip \
  -2scT983uvQ 1:18-3:18 kf-evans-back \
  y3qhSUW4vfk 0:00-2:00 kf-gift-a \
  8qyvPfgYeR8 4:00-6:00 gma-0400 \
  8qyvPfgYeR8 6:00-7:22 gma-0600 \
  8fkHViwEtCY 0:00-2:00 tenews-0000 \
  _-9aU3yGKds 0:00-2:00 kf-daughter
