#!/usr/bin/env bash
# batch 5: Spike Lee (Boardroom 2025) + Michael Bearden (Go with Elmo Lovano 2024) chapters; waits for batch 4 to end first
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-winner-hunt-2026-12-09/mj-one-act/scenes"
n=0; until grep -q -E "BATCH4-DONE|BLOCKED|not starting" "$D/pull_batch4.out" 2>/dev/null; do sleep 20; n=$((n+1)); [ $n -gt 150 ] && { echo "waited 50 min for batch4: not starting"; exit 1; }; done
grep -q BATCH4-DONE "$D/pull_batch4.out" || { echo "batch4 did not finish cleanly: not starting"; exit 1; }
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P iySHEsc_Emg 0:00-0:54 spike_deepvoice || exit $?
bash $P PAPOXWBMIjI 43:30-45:30 bearden_twymmf_a || exit $?
bash $P PAPOXWBMIjI 45:30-47:45 bearden_twymmf_b || exit $?
bash $P PAPOXWBMIjI 50:04-51:28 bearden_inears || exit $?
echo BATCH5-DONE
