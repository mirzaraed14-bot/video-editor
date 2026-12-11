#!/bin/bash
# ctc_locked.sh : the Kimmel lead-in wordings + the sound at 14.4-16.4, scored by ctc_pick.py (CPU) under .asr-lock + gpu.lock, headroom >= 4 GB.
cd "$(dirname "$0")/.." || exit 1
ROOT="/x/Claude Projects/video-editor-client/video-editor"; A="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"; G="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"; me="$$ aw-doom-rdj asr (ctc cpu)"
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 5; n=$((n+1)); [ $n -gt 240 ] && { echo "LOCK WAIT > 20 min ($(cat "$1/owner" 2>/dev/null))"; exit 4; }; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
trap 'for d in "$G" "$A"; do grep -q "aw-doom-rdj asr (ctc" "$d/owner" 2>/dev/null && rm -rf "$d"; done' EXIT
take "$A"; take "$G"
c=$(powershell -NoProfile -Command "[int]((Get-Counter '\Memory\Commit Limit').CounterSamples.CookedValue/1MB - (Get-Counter '\Memory\Committed Bytes').CounterSamples.CookedValue/1MB)"); echo "headroom $c MB"; [ "${c:-0}" -lt 4000 ] && { echo "ABORT < 4 GB"; exit 3; }
P="$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe"
for s in "7.50 8.92" "7.50 10.20"; do set -- $s; x=""; [ "$2" = "10.20" ] && x=" I GET TO TAKE CREDIT FOR EVERYTHING"; echo "== $s"; "$P" tools/ctc_pick.py src/kim16b.wav $1 $2 "YOU KNOW WHAT'S GREAT IN HINDSIGHT$x" "YOU KNOW THAT'S GREAT IN HINDSIGHT$x" "YOU KNOW THIS GREAT IN HINDSIGHT$x" "YOU KNOW IT'S GREAT IN HINDSIGHT$x" "YOU KNOW THIS IS GREAT IN HINDSIGHT$x" "YOU KNOW IN HINDSIGHT$x" 2>&1 | grep -v -i warn | cut -c1-900; done
echo "== 14.4-16.4"; "$P" tools/ctc_pick.py src/kim16b.wav 14.4 16.4 "IT'S LIKE" 2>&1 | grep greedy
echo CTC-DONE
