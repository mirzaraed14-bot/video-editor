#!/bin/bash
# asr.sh: take projects/.asr-lock + gpu.lock (wait, never remove another's), run tools/asr.py over src/*.mp4, release.
R="/x/Claude Projects/video-editor-client/video-editor"; cd "$R/research/aw-gta6-drama-2026-11-27"
G="$R/projects/_onyx-batch2-2026-10/.locks/gpu.lock"; A="$R/projects/.asr-lock"
until mkdir "$A" 2>/dev/null; do sleep 5; done; echo "$$ gta6-drama asr $(date '+%F %T')" > "$A/owner"
until mkdir "$G" 2>/dev/null; do sleep 5; done; echo "$$ gta6-drama asr $(date '+%F %T')" > "$G/owner"
trap 'rm -rf "$G" "$A"' EXIT
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" tools/asr.py src/*.mp4 2>&1 | grep -vE "Warning|warn|Lightning|torchaudio|pyannote|^\s*$" | tail -30
