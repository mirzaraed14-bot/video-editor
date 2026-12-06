#!/usr/bin/env bash
# run_wal.sh: full-file word-level transcript of the 1997 Walters interview (on disk), silent, under BOTH locks (asr + gpu).
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-theory-book wal full"
me="$$ $TAG (medium.en)"
OUT="$ROOT/research/aw-theory-book-2026-12-05/redo/asr"
cd "$OUT" || exit 1
SRC="E:/Bullshit Folder/Henry/Michael Jackson - Interview with Barbara Walters 1997.mp4"
[ -s wal_full.wav ] || ffmpeg -v error -nostdin -y -i "$SRC" -vn -ac 1 -ar 16000 wal_full.wav || exit 2
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); if [ $n -gt 180 ]; then echo "lock wait > 30 min: $1 held by $(cat "$1/owner" 2>/dev/null)"; exit 4; fi; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
commit=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)")
echo "commit headroom ${commit} MB"
if [ "${commit:-0}" -lt 10000 ]; then echo "ABORT: commit headroom < 10 GB"; exit 3; fi
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" words_full.py wal_full.wav wal_full.words.json 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat|tf32|import torch|re-enabled" | tail -6
echo "rc ${PIPESTATUS[0]}"
