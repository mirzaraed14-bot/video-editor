#!/usr/bin/env bash
# run_phm_cpu.sh: second word-level reading (medium.en, CPU) of Private Home Movies 1270-1506 s, silent, under BOTH locks.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-theory-book phm cpu"
me="$$ $TAG (medium.en CPU)"
cd "$ROOT/research/aw-theory-book-2026-12-05/redo/asr" || exit 1
ffmpeg -hide_banner -loglevel error -y -ss 1270 -t 236 -i "E:/Bullshit Folder/Henry/Michael Jackson - Private Home Movies (Full Version).mp4" -vn -ac 1 -ar 16000 -threads 2 phm_1270_1506.wav || { echo "wav failed"; exit 2; }
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); if [ $n -gt 180 ]; then echo "lock wait > 30 min: $1 held by $(cat "$1/owner" 2>/dev/null)"; exit 4; fi; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
free=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
echo "free RAM ${free} MB"
if [ "${free:-0}" -lt 3000 ]; then echo "ABORT: free RAM < 3 GB"; exit 3; fi
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" words_cpu_med.py phm_1270_1506.wav phm_1270_1506.med.words.json 1270 2>&1 | tail -4
echo "rc ${PIPESTATUS[0]}"
