#!/usr/bin/env bash
# batch 2 (9 Dec ~17:30 PKT): This Is It moment + Tucker iHGycMj0hdE; one waiter at a time via pace.sh inside pull.sh
cd "X:/Claude Projects/video-editor-client/video-editor" || exit 1
P=research/aw-winner-hunt-2026-12-09/mj-one-act/scenes/tools/pull.sh
bash $P WY2Gnd9qGH4 0:00-0:21 tii_sly_pianist || exit $?
bash $P E0493kSnXb4 0:00-0:21 tii_legends_md || exit $?
bash $P iHGycMj0hdE 0:00-2:00 tucker_cv_a || exit $?
bash $P iHGycMj0hdE 2:00-4:00 tucker_cv_b || exit $?
bash $P iHGycMj0hdE 4:00-4:57 tucker_cv_c || exit $?
bash $P nC15togiJ5s 0:00-0:17 tii_sly_ortega || exit $?
echo BATCH2-DONE
