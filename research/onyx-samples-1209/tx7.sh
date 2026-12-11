#!/usr/bin/env bash
# Serial WhisperX large-v3 transcription, one source at a time, under lock.sh gpu. Waits for each pull to land.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1209"
LOCK="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/lock.sh"
TX="/x/Claude Projects/video-editor-client/video-editor/.claude/skills/rough-cut/scripts/transcribe.sh"
cd "$R"
grep -v '^#' sources7.tsv | while IFS=$'\t' read -r slug role id what; do
  d="$R/$slug/$id"
  while [ ! -f "$d/PULLED" ]; do
    [ -f "$d/FAILED" ] && { echo "skip $id (pull failed)"; continue 2; }
    [ -f "$R/STOPPED" ] && { echo "pulls stopped; tx exits"; exit 0; }
    sleep 30
  done
  [ -f "$d/transcript/words.json" ] && { echo "have $id"; continue; }
  echo "$(date -u '+%F %T') tx $slug $id"
  bash "$LOCK" gpu bash "$TX" "$d" < /dev/null > "$d/tx.log" 2>&1 && echo "$(date -u '+%F %T') tx ok $id" || echo "$(date -u '+%F %T') tx FAIL $id (see $d/tx.log)"
done
echo "$(date -u '+%F %T') tx done"; touch "$R/TX7-DONE"
