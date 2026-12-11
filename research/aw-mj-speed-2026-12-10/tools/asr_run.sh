#!/bin/bash
# asr_run.sh <wav>:<lang>[:model] ... : ONE ASR job (faster-whisper, GPU) under the machine-wide .asr-lock + gpu.lock.
# aw-mj-speed fork (10 Dec 2026) of aw-speed-mandarin. Lock pattern forked from research/aw-gambon-felton-2026-12-08/tools/asr_run.sh. Memory waited OUTSIDE the locks.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-mj-speed asr"
me="$$ $TAG (faster-whisper, GPU)"
memok() { powershell -NoProfile -Command "\$o=Get-CimInstance Win32_OperatingSystem; if ((\$o.FreePhysicalMemory/1MB) -ge 3.0 -and (\$o.FreeVirtualMemory/1MB) -ge 8.0) {'ok'} else {'no'}"; }
take() { while ! mkdir "$1" 2>/dev/null; do sleep 10; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
while true; do
  while [ -d "$ASR" ] || [ -d "$GPU" ]; do sleep 10; done
  while [ "$(memok | tr -d '\r')" != "ok" ]; do echo "wait mem $(date '+%T')"; sleep 20; done
  if mkdir "$ASR" 2>/dev/null; then echo "$me $(date '+%F %T')" > "$ASR/owner"; break; fi
done
take "$GPU"
echo "locks taken $(date '+%F %T')"
for item in "$@"; do
  IFS=: read -r w lang model <<< "$item"
  "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" -I "$ROOT/research/aw-mj-speed-2026-12-10/tools/asr_fw.py" "$w" "$lang" ${model:-large-v3} 2>&1 | grep -v -i -E "warning|deprecat" | tail -3
done
echo "finished $(date '+%F %T')"
