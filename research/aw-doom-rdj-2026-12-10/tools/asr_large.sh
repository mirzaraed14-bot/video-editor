#!/bin/bash
# asr_large.sh <wav>... : large-v3 on the FOUND SPAN only (hub rule), ONE ASR job under the machine-wide .asr-lock + gpu.lock (the convention of research/aw-gta6-story-2026-11-19/tools/asr_run.sh), commit headroom >= 10 GB first.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
me="$$ aw-doom-rdj asr (large-v3, found span)"
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); [ $n -gt 180 ] && { echo "LOCK WAIT > 30 min: $1 ($(cat "$1/owner" 2>/dev/null))"; exit 4; }; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "aw-doom-rdj asr" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
if tasklist //FI "IMAGENAME eq Adobe Premiere Pro.exe" //NH 2>/dev/null | grep -qi premiere; then echo "ABORT: Premiere is open (lanes/premiere/lab-notes.md 2026-11-14: no large-v3 while he is in Premiere)"; exit 5; fi
take "$ASR"; take "$GPU"
commit=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
echo "commit headroom ${commit} MB"
if [ "${commit:-0}" -lt 10000 ]; then echo "ABORT: commit headroom < 10 GB"; exit 3; fi
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" "$ROOT/research/aw-doom-rdj-2026-12-10/tools/asr_words_large.py" "$@" 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat" | tail -8
