#!/bin/bash
# igslot.sh : take ONE Instagram slot (pace.sh, bare) and print when granted; load right after.
cd "X:/Claude Projects/video-editor-client/video-editor"
timeout 280 bash projects/_onyx-batch2-2026-10/pace.sh instagram; rc=$?; echo "granted rc=$rc $(date '+%H:%M:%S')"
