#!/usr/bin/env bash
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
while ! grep -qE "OK HqSn586tYg8|FAIL|BLOCKED|PACE REFUSED" "$D/src/queue_7.log"; do sleep 10; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue_7.log" && { echo "queue_7 ended blocked: not starting"; exit 1; }
while pgrep -f "pull.sh lWPGdDcWFX4" >/dev/null 2>&1; do sleep 5; done
bash "$D/tools/pull.sh" za6HL_YiM7Y 0:00-0:40 kr-spot-presale
