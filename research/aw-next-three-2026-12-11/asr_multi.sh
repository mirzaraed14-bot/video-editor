#!/bin/bash
# asr_multi.sh "<model> <model>..." <wav>... : waits ONCE for the ASR + GPU locks, then reads every wav with every model (short clips only).
# Output per model: <wav>.<model>.lines.txt / .words.json ; the plain <wav>.lines.txt is the FIRST model's.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"; D="$ROOT/research/aw-next-three-2026-12-11"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"; GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
models=$1; shift; me="$$ aw-next-three asr ($models)"
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 5; n=$((n+1)); [ $n -gt 900 ] && { echo "LOCK WAIT > 75 min: $1"; exit 4; }; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "^$$ aw-next-three asr" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
commit=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
echo "commit headroom ${commit} MB"; [ "${commit:-0}" -lt 10000 ] && { echo "ABORT: commit headroom < 10 GB"; exit 3; }
cd "$D"; first=1
for m in $models; do
  ASR_MODEL=$m "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" "$ROOT/research/aw-hp-series-2026-12-10/tools/asr_words.py" "$@" 2>&1 | grep -i "error\|done" | tail -6
  [ "$m" = medium.en ] && for w in "$@"; do cp "$w.lines.txt" "$w.medium.en.lines.txt"; cp "$w.words.json" "$w.medium.en.words.json"; done
done
echo MULTI-DONE
