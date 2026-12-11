#!/usr/bin/env bash
# after queue_5's kf-gift-b pull, halt queue_5 (STOP) and pull only the spot candidate; the GMA/10News/daughter pulls are dropped (not in the pick)
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
while ! grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue_5.log"; do sleep 15; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue_5.log" && { echo "queue_5 ended blocked: not starting"; exit 1; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" aQBJyUDjDIU 0:00-0:16 gsc-spot
