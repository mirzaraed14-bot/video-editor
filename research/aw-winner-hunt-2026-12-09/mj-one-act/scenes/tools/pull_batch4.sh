#!/usr/bin/env bash
# batch 4: first-party Tucker sources (Ellen 2013 official, Kimmel 2015 official); waits for batch 3 to end first
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-winner-hunt-2026-12-09/mj-one-act/scenes"
n=0; until grep -q -E "BATCH3-DONE|BLOCKED|not starting" "$D/pull_batch3.out" 2>/dev/null; do sleep 20; n=$((n+1)); [ $n -gt 150 ] && { echo "waited 50 min for batch3: not starting"; exit 1; }; done
grep -q BATCH3-DONE "$D/pull_batch3.out" || { echo "batch3 did not finish cleanly: not starting"; exit 1; }
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P foZY3pcFfGE 2:50-4:50 ellen_tucker_mj || exit $?
bash $P 678dOm3sOw4 0:00-2:00 kimmel_tucker_a || exit $?
bash $P 678dOm3sOw4 2:00-3:13 kimmel_tucker_b || exit $?
echo BATCH4-DONE
