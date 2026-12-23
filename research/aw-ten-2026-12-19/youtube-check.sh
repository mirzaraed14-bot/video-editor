#!/bin/bash
# Affan's own YouTube check (hub, 21 Dec 2026). One listing of one video through pace.sh, never a download.
# It can't lift YouTube's block. It asks once, and only on a clean answer does it take down our own stop flag.
# Usage: youtube-check.sh        refuses if the last check was under 30 min ago (repeat asks can stretch the block)
#        youtube-check.sh now    use right after the internet connection changed (router restart / phone hotspot)
R="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10"
L="${PACE_BASE:-$R/.locks}"; F="$L/youtube.BLOCKED"; P="$F.probing"
LOG="${CHECK_LOG:-/x/Claude Projects/video-editor-client/video-editor/research/aw-ten-2026-12-19/affan_check_$(date +%F_%H%M%S).log}"
if [ -f "$P" ]; then echo "Another check is running right now. Wait 5 minutes and try again."; exit 1; fi
if [ ! -f "$F" ]; then echo "CLEAR ALREADY: nothing is blocked on our side."; exit 0; fi
age=$(( ( $(date +%s) - $(stat -c %Y "$F") ) / 60 ))
if [ "$age" -lt 30 ] && [ "${1:-}" != "now" ]; then
  echo "NOT CHECKED: the last check was $age min ago. Wait until it has been 30, or add the word now if you just changed the internet connection."; exit 1
fi
echo "Asking YouTube once. This takes under a minute..."
mv "$F" "$P" || exit 2
trap '[ -f "$P" ] && mv "$P" "$F"' EXIT INT TERM
PACE_YT_COOLDOWN=${PACE_YT_COOLDOWN:-15} bash "$R/pace.sh" youtube yt-dlp -F "https://www.youtube.com/watch?v=dFLzfpVOkvI" > "$LOG" 2>&1
n=$(grep -c -E "^[0-9a-z-]+ +(mp4|webm|m4a)" "$LOG")
if [ "$n" -gt 0 ] && ! grep -q -i -E "429|not a bot|HTTP Error 403" "$LOG"; then
  echo "$(date '+%F %T') cleared by Affan's youtube-check.sh: one -F of dFLzfpVOkvI listed $n formats, no 429/bot/403 ($LOG)" >> "$P"
  mv "$P" "$F.cleared-$(date +%F_%H%M)"
  echo "CLEAR: YouTube is letting us in again. The Shorts can get their real clips now."
elif grep -q -i -E "429|not a bot|HTTP Error 403" "$LOG"; then
  echo "$(date '+%F %T') Affan's youtube-check.sh (-F dFLzfpVOkvI): still blocked ($LOG). Flag kept." >> "$P"; mv "$P" "$F"
  echo "STILL BLOCKED: YouTube is still refusing this internet connection. Leave it at least 30 minutes, or change the connection and run it with the word now."
else
  mv "$P" "$F"; touch -d "@$(( $(date +%s) - age*60 ))" "$F"
  echo "NO CLEAR ANSWER (internet or tool problem, not the block). Tell Claude. Details:"; tail -2 "$LOG"
fi
