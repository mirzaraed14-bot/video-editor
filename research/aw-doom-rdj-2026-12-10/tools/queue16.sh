#!/usr/bin/env bash
# queue16 (11 Dec 2026): the build source of the Kimmel 2016 joke (92sQjeFKL6o, line at ~0:11), then the 24 Nov 2015 couch clip with both men (1nRzNnV__yM).
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 720); do grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue15.log" && break; sleep 5; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue15.log" && { echo "queue15 hit a block: not starting"; exit 75; }
bash "$D/tools/pull.sh" \
  92sQjeFKL6o 0:00-0:45 s0000 \
  1nRzNnV__yM 0:00-0:59 full
