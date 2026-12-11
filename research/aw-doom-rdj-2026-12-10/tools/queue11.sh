#!/usr/bin/env bash
# queue11 (11 Dec 2026): waits for queue9 to halt at src/STOP, then: CinemaCon (IGN), BuzzFeed co-stars line, the Shanghai stage sections that can hold Downey + Evans/Hemsworth.
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 360); do grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue9.log" && break; sleep 5; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue9.log" && { echo "queue9 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  XoADp5ZLnu0 0:00-0:46 full \
  xYyU3bIwZhk 7:20-9:20 s0720 \
  2dPogeNhEoQ 7:18-7:50 s0718 \
  xYyU3bIwZhk 26:30-28:30 s2630 xYyU3bIwZhk 2:50-4:50 s0250 xYyU3bIwZhk 28:20-30:20 s2820
