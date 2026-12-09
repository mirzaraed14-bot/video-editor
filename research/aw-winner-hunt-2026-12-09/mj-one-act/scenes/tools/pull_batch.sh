#!/usr/bin/env bash
# one waiter at a time: sequential pulls through pace.sh (inside pull.sh)
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P SA1AQ0m1lkU 0:00-1:54 crowe_gn || exit $?
bash $P 3r4m0hDYTZ0 0:00-0:26 tucker_tv_short || exit $?
bash $P wSi5Jpm0Od0 0:00-0:22 kobe_short || exit $?
bash $P aJI9byLjmlA 0:00-2:00 tucker_gibb_a || exit $?
echo BATCH-DONE
