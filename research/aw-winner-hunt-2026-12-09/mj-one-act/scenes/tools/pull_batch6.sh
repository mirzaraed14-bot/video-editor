#!/usr/bin/env bash
# batch 6: Matt Fiddes on Anything Goes With James English (2024), waits for batch 5 first
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-winner-hunt-2026-12-09/mj-one-act/scenes"
n=0; until grep -q -E "BATCH5-DONE|BLOCKED|not starting" "$D/pull_batch5.out" 2>/dev/null; do sleep 20; n=$((n+1)); [ $n -gt 180 ] && { echo "waited 60 min for batch5: not starting"; exit 1; }; done
grep -q BATCH5-DONE "$D/pull_batch5.out" || { echo "batch5 did not finish cleanly: not starting"; exit 1; }
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P 5xrBS1fiQvU 0:00-2:00 fiddes_a || exit $?
bash $P 5xrBS1fiQvU 2:00-4:00 fiddes_b || exit $?
bash $P 5xrBS1fiQvU 4:00-4:45 fiddes_c || exit $?
echo BATCH6-DONE
