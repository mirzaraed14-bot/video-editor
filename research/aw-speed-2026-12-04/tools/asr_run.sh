#!/bin/bash
# asr_run.sh <wav> : ONE ASR job (WhisperX medium.en, GPU) under the machine-wide .asr-lock + gpu.lock.
# aw-speed-dec4, 4 Dec 2026. Waits for memory OUTSIDE the locks (lab-notes 4 Dec), then takes .asr-lock, then gpu.lock.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-speed-dec4 asr"
me="$$ $TAG (medium.en, GPU)"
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
"$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" -I "$ROOT/research/aw-speed-2026-12-04/tools/asr_words.py" "$1" 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat" | tail -8
echo "finished $(date '+%F %T')"
