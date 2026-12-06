#!/usr/bin/env bash
# run_two_cpu.sh: two word-level readings (medium.en and small.en, CPU) of the two pulled clips, silent, under BOTH locks.
#   bash run_two_cpu.sh _mn0FGQHv-Q Wkm_VABjNi0
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
DL="$ROOT/research/aw-theory-book-2026-12-05/dl"
TAG="aw-theory-book two clips cpu"
me="$$ $TAG (medium.en + small.en CPU)"
cd "$ROOT/research/aw-theory-book-2026-12-05/redo/asr" || exit 1
for id in "$@"; do
  f=$(ls -- "$DL"/yt_"${id}".* 2>/dev/null | grep -vE 'json|log|part' | head -1)
  [ -n "$f" ] || { echo "no file for $id"; exit 2; }
  ffmpeg -hide_banner -loglevel error -y -i "$f" -vn -ac 1 -ar 16000 -threads 2 "clip_${id}.wav" || { echo "wav failed $id"; exit 2; }
done
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); if [ $n -gt 180 ]; then echo "lock wait > 30 min: $1 held by $(cat "$1/owner" 2>/dev/null)"; exit 4; fi; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
free=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
echo "free RAM ${free} MB"
if [ "${free:-0}" -lt 3000 ]; then echo "ABORT: free RAM < 3 GB"; exit 3; fi
PY="$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe"
for id in "$@"; do
  "$PY" words_cpu_any.py "clip_${id}.wav" "clip_${id}.med.words.json" medium.en 2>&1 | tail -2
  "$PY" words_cpu_any.py "clip_${id}.wav" "clip_${id}.small.words.json" small.en 2>&1 | tail -2
done
echo "rc done"
