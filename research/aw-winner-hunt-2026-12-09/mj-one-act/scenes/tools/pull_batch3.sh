#!/usr/bin/env bash
# batch 3: Crowe on Extra (2015), waits for batch 2 to end first so only one waiter is queued from this session
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-winner-hunt-2026-12-09/mj-one-act/scenes"
n=0; until grep -q -E "BATCH2-DONE|BLOCKED" "$D/pull_batch2.out" 2>/dev/null; do sleep 20; n=$((n+1)); [ $n -gt 120 ] && { echo "waited 40 min for batch2: not starting"; exit 1; }; done
grep -q BATCH2-DONE "$D/pull_batch2.out" || { echo "batch2 did not finish cleanly: not starting"; exit 1; }
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P UYx6ZtbAEnw 0:00-2:00 crowe_extra_a || exit $?
bash $P UYx6ZtbAEnw 2:00-2:12 crowe_extra_b || exit $?
echo BATCH3-DONE
