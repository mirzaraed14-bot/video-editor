#!/usr/bin/env bash
# queue3 (21:04 PKT 10 Dec, after the hub's S1 conditions): waits for queue2 to halt at src/STOP (between pulls, never a kill),
# then pulls the backstage + walk-past Shorts (S1 condition 1: original source + date), then the rest of the Omelete feed
# (Simu speaking in HD, S1 condition 4; the speech if not yet found), then the rest of GMA. Stop again with src/STOP.
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-doom-rdj-2026-12-10"
for i in $(seq 1 240); do
  grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue2.log" && break
  sleep 30
done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue2.log" && { echo "queue2 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  3f5gvD2yNBY 0:00-0:11 full S5IbNDEoUqQ 0:00-0:10 full EqaHTAj2b6U 0:00-0:10 full \
  -V3EPgWwhPg 4:00-6:00 s0400 -V3EPgWwhPg 0:00-2:00 s0000 -V3EPgWwhPg 6:00-8:00 s0600 -V3EPgWwhPg 8:00-10:00 s0800 \
  -V3EPgWwhPg 10:00-12:00 s1000 -V3EPgWwhPg 12:00-14:00 s1200 -V3EPgWwhPg 14:00-16:00 s1400 -V3EPgWwhPg 16:00-18:00 s1600 \
  -V3EPgWwhPg 18:00-20:00 s1800 \
  CqEfp0Iqjx4 2:00-4:00 s0200 CqEfp0Iqjx4 4:00-6:00 s0400 CqEfp0Iqjx4 6:00-8:00 s0600 CqEfp0Iqjx4 8:00-9:05 s0800
