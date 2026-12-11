#!/usr/bin/env bash
# queue13 (11 Dec 2026): after queue12 halts at src/STOP. GQ's own 43 s cut "Chris Evans on the birth of the MCU" (is it ending A's line?), then the Shanghai picks chapter.
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 720); do grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue12.log" && break; sleep 5; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue12.log" && { echo "queue12 hit a block: not starting"; exit 75; }
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" \
  Q-8DiuTyFfc 0:00-0:43 full \
  xYyU3bIwZhk 7:20-9:20 s0720
