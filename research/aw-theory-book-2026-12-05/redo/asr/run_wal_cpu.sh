#!/usr/bin/env bash
# run_wal_cpu.sh: CPU transcript of the 1997 Walters interview, silent, under BOTH locks (one ASR at a time on this PC).
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-theory-book wal cpu"
me="$$ $TAG (small.en CPU)"
cd "$ROOT/research/aw-theory-book-2026-12-05/redo/asr" || exit 1
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); if [ $n -gt 180 ]; then echo "lock wait > 30 min: $1 held by $(cat "$1/owner" 2>/dev/null)"; exit 4; fi; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
free=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
echo "free RAM ${free} MB"
if [ "${free:-0}" -lt 2000 ]; then echo "ABORT: free RAM < 2 GB"; exit 3; fi
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" words_cpu.py wal_full.wav wal_full.words.json 2>&1 | tail -4
echo "rc ${PIPESTATUS[0]}"
