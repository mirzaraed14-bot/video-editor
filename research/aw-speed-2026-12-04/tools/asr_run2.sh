#!/bin/bash
# asr_run2.sh <wav>@<offset> ... : SECOND-PASS cross-check (WhisperX multilingual medium, GPU) on short slices, ONE job under .asr-lock + gpu.lock.
# aw-speed-dec4, 4 Dec 2026. Medium-class model => same memory gate as asr_run.sh (3 GB phys, 8 GB virtual), waited OUTSIDE the locks.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-speed-dec4 asr"
me="$$ $TAG (medium multilingual cross-check, GPU)"
memok() { powershell -NoProfile -Command '$o=Get-CimInstance Win32_OperatingSystem; if (($o.FreePhysicalMemory/1MB) -ge 3.0 -and ($o.FreeVirtualMemory/1MB) -ge 8.0) {"ok"} else {"no"}'; }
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
for a in "$@"; do
  w="${a%@*}"; o="${a##*@}"
  "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" -I "$ROOT/research/aw-speed-2026-12-04/tools/asr_words_x.py" "$w" "$o" 2>&1 | grep -v -i -E "warning|lightning|torchaudio|pyannote|deprecat" | tail -3
done
echo "finished $(date '+%F %T')"
