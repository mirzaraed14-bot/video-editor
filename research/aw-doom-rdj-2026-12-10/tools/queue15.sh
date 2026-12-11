#!/usr/bin/env bash
# queue15 (11 Dec 2026): Kimmel 13 Apr 2016, official clip SMbGEsdT1tI (2:46): is Downey's "no Marvel Cinematic Universe without me / I did everything" in it?
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 720); do grep -qE "STOP file: halting|QUEUE-DONE|BLOCKED|FAIL|PACE REFUSED" "$D/src/queue14.log" && break; sleep 5; done
grep -qE "BLOCKED|PACE REFUSED" "$D/src/queue14.log" && { echo "queue14 hit a block: not starting"; exit 75; }
bash "$D/tools/pull.sh" \
  SMbGEsdT1tI 0:46-2:46 s0046 \
  SMbGEsdT1tI 0:00-0:50 s0000
