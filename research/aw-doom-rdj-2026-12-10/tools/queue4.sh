#!/usr/bin/env bash
# queue4 (21:15 PKT 10 Dec): Omelete 2:00-4:00 = the cast arriving (no speech), so 0:00-2:00 (pre-show) goes LAST. Waits for queue3 to
# halt at src/STOP (between pulls, never a kill), then: the rest of the S1 Shorts, Omelete 4:00 onward, Omelete 0:00-2:00, GMA rest.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-rdj-2026-12-10"
for i in $(seq 1 240); do
  grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue3.log" && break
  sleep 30
done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue3.log" && { echo "queue3 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  S5IbNDEoUqQ 0:00-0:10 full EqaHTAj2b6U 0:00-0:10 full \
  -V3EPgWwhPg 4:00-6:00 s0400 -V3EPgWwhPg 6:00-8:00 s0600 -V3EPgWwhPg 8:00-10:00 s0800 -V3EPgWwhPg 10:00-12:00 s1000 \
  -V3EPgWwhPg 12:00-14:00 s1200 -V3EPgWwhPg 14:00-16:00 s1400 -V3EPgWwhPg 16:00-18:00 s1600 -V3EPgWwhPg 18:00-20:00 s1800 \
  -V3EPgWwhPg 0:00-2:00 s0000 \
  CqEfp0Iqjx4 2:00-4:00 s0200 CqEfp0Iqjx4 4:00-6:00 s0400 CqEfp0Iqjx4 6:00-8:00 s0600 CqEfp0Iqjx4 8:00-9:05 s0800
