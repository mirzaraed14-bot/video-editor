#!/usr/bin/env bash
# Sartain source hunt (2026-12-09): ONE URL per pace.sh youtube slot, audio only, then base.en CPU quick ASR + grep. Max 3 URLs.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1209"; cd "$R"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
PY="X:/Caches/dot-cache/video-editor/whisperx-venv/Scripts/python.exe"; QT="C:/Users/affan/AppData/Local/Temp/claude/bd0643937bf87bde/4f6ff510-e01c-4ae4-a5c4-8388b194173e/scratchpad/quicktx.py"
for id in 7wKf9xLoLzg j4RMRI5oW-0 DGw49TUH_nA; do
  d="$R/sartain/hunt/$id"; mkdir -p "$d"
  echo "$(date -u '+%F %T') pull $id"
  bash "$PACE" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs -f 'ba[format_note*=original]/ba[language^=en]/ba/18' -o "$d/$id.%(ext)s" -- "$id" > "$d/pull.log" 2>&1
  rc=$?
  if [ $rc -eq 75 ] || grep -qi "confirm you.re not a bot" "$d/pull.log"; then echo "$(date -u '+%F %T') STOP: blocked on $id (rc $rc)"; exit 75; fi
  [ $rc -ne 0 ] && { echo "FAIL $id rc $rc"; continue; }
  f=$(ls "$d/$id".* | grep -v log | head -1)
  ffmpeg -v error -y -i "$f" -ac 1 -ar 16000 "$d/a16k.wav" && HF_HUB_OFFLINE=1 "$PY" -I "$QT" "$d/a16k.wav" "$d/quick.txt" > /dev/null 2>&1
  if grep -qi "mean girl" "$d/quick.txt"; then echo "$(date -u '+%F %T') FOUND in $id"; grep -n -i "mean girl" "$d/quick.txt"; exit 0; fi
  echo "$(date -u '+%F %T') not in $id"
done
echo "$(date -u '+%F %T') NOT FOUND in 3"
