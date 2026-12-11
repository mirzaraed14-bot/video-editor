#!/usr/bin/env bash
# queue10 (11 Dec 2026): Mackie on Downey (Cantina Talk 1.14M cut of ET, D23 Aug 2024). Runs beside queue9; pace.sh keeps one stream at a time.
D="$(cd "$(dirname "$0")/.." && pwd)"
for i in $(seq 1 360); do grep -qE "start lK7|BLOCKED|REFUSED" "$D/src/queue9.log" && break; sleep 10; done
grep -qE "BLOCKED|REFUSED" "$D/src/queue9.log" && exit 75
bash "$D/tools/pull.sh" 07By_vudzZM 0:00-0:54 full
