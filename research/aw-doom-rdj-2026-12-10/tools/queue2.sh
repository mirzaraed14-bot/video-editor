#!/usr/bin/env bash
# queue2 (20:47 PKT 10 Dec): waits for queue1 to halt at the STOP file (between pulls, never a kill), then pulls the Omelete
# CCXP feed in 2-min sections to locate Downey's credit speech, then the rest of the GMA interview. Stop again with src/STOP.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-rdj-2026-12-10"
for i in $(seq 1 180); do
  grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue1.log" && break
  sleep 30
done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue1.log" && { echo "queue1 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  -V3EPgWwhPg 2:00-4:00 s0200 -V3EPgWwhPg 4:00-6:00 s0400 -V3EPgWwhPg 0:00-2:00 s0000 \
  -V3EPgWwhPg 6:00-8:00 s0600 -V3EPgWwhPg 8:00-10:00 s0800 -V3EPgWwhPg 10:00-12:00 s1000 \
  -V3EPgWwhPg 12:00-14:00 s1200 -V3EPgWwhPg 14:00-16:00 s1400 -V3EPgWwhPg 16:00-18:00 s1600 -V3EPgWwhPg 18:00-20:00 s1800 \
  CqEfp0Iqjx4 2:00-4:00 s0200 CqEfp0Iqjx4 4:00-6:00 s0400 CqEfp0Iqjx4 6:00-8:00 s0600 CqEfp0Iqjx4 8:00-9:05 s0800
