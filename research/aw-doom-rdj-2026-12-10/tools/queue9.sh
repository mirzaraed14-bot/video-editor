#!/usr/bin/env bash
# queue9 (11 Dec 2026): waits for queue8 to halt at src/STOP after GQ s0144, then: EW 14:20-16:20 (Evans's answer, Downey in the room), GQ rest, BuzzFeed, Shanghai.
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 360); do grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue8.log" && break; sleep 10; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue8.log" && { echo "queue8 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  lK7-zwOjb6Y 14:20-16:20 s1420 \
  xYyU3bIwZhk 0:50-2:50 s0050 xYyU3bIwZhk 2:50-4:50 s0250 \
  2dPogeNhEoQ 7:18-7:50 s0718 \
  xYyU3bIwZhk 4:50-6:50 s0450 xYyU3bIwZhk 6:50-8:50 s0650 \
  xYyU3bIwZhk 26:30-28:30 s2630 xYyU3bIwZhk 28:20-30:20 s2820 \
  tT7IQe_i3N8 3:44-5:14 s0344
