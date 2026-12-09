#!/bin/bash
# asr_run.sh <wav> [<wav> ...] : ONE ASR job (WhisperX medium.en, GPU) under the machine-wide .asr-lock + gpu.lock.
# aw-rickman-rowling, 9 Dec 2026. Forked from research/aw-speed-2026-12-04/tools/asr_run.sh. Research read only (medium.en), not a build transcript.
# 9 Dec: memory gate lowered to 2.5 GB phys / 3 GB virt for small.en (the 8 GB virt gate never opened with 3 research sessions live; small.en on GPU needs ~2 GB).
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-rickman-rowling asr"
me="$$ $TAG (${MODEL:-medium.en}, GPU)"
memok() { powershell -NoProfile -Command "\$o=Get-CimInstance Win32_OperatingSystem; if ((\$o.FreePhysicalMemory/1MB) -ge 2.5 -and (\$o.FreeVirtualMemory/1MB) -ge 3.0) {'ok'} else {'no'}"; }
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
for w in "$@"; do
  "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" -I "$ROOT/research/aw-rickman-rowling-2026-12-09/tools/asr_words.py" "$w" 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat" | tail -3
done
echo "finished $(date '+%F %T')"
