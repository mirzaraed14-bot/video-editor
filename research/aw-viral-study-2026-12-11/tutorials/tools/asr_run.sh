#!/bin/bash
# one audio file per lock hold, so the other lanes get their turn in between
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"; GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
tag="aw-study-tutorials asr"
take() { while ! mkdir "$1" 2>/dev/null; do sleep 15; done; echo "$$ $tag (medium.en) $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$tag" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
cd "$ROOT/research/aw-viral-study-2026-12-11/tutorials"
for f in "$@"; do
  n=$(basename "$f" .mp3); [ -s "transcripts/$n.ASR.txt" ] && continue
  take "$ASR"; take "$GPU"; echo "start $n $(date +%T)"
  c=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)"); echo "headroom $c MB"
  if [ "${c:-0}" -lt 9000 ]; then echo "low memory, skip $n"; release; sleep 60; continue; fi
  "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" tools/asr.py "$f" 2>&1 | grep -E "^done|Error|error" ; release; sleep 12
done; echo ALLDONE
