#!/usr/bin/env bash
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-chrises-2026-12-10"
while ! grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue_3.log"; do sleep 15; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue_3.log" && { echo "queue_3 ended blocked: not starting"; exit 1; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  Fg0jyss_YnU 0:00-1:31 spot-return \
  zilOvePz6wI 0:00-1:27 spot-3dec \
  8qyvPfgYeR8 4:00-6:00 gma-0400 \
  8qyvPfgYeR8 6:00-7:22 gma-0600 \
  8fkHViwEtCY 0:00-2:00 tenews-0000 \
  _-9aU3yGKds 0:00-2:00 kf-daughter
