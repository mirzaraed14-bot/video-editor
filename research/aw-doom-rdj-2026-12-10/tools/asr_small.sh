#!/bin/bash
# asr_run.sh <wav>... : ONE ASR job under the machine-wide .asr-lock + gpu.lock (the convention of research/aw-gta6-story-2026-11-19/tools/asr_run.sh), commit headroom >= 4 GB first (small.en on CPU, triage only; hub OK 10 Dec).
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
me="$$ aw-doom-rdj asr (small.en cpu)"
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); [ $n -gt 180 ] && { echo "LOCK WAIT > 30 min: $1 ($(cat "$1/owner" 2>/dev/null))"; exit 4; }; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "aw-doom-rdj asr" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
commit=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
echo "commit headroom ${commit} MB"
if [ "${commit:-0}" -lt 4000 ]; then echo "ABORT: commit headroom < 4 GB"; exit 3; fi
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" "$ROOT/research/aw-doom-rdj-2026-12-10/tools/asr_words_small.py" "$@" 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat" | tail -8
