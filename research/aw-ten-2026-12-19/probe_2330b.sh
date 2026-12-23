#!/bin/bash
# AW hub: one spaced YouTube probe at 08:20 PKT, 21 Dec (rerun) 2026. Clears the flag only on a clean -F listing.
target=$(date -d "today 23:30" +%s)
cd "/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10" || exit 2
L=.locks; LOG="../../research/aw-ten-2026-12-19/hub_probe_2026-12-21f.log"
while [ "$(date +%s)" -lt "$target" ]; do   # wakes early when Affan's own check cleared the flag
  [ ! -f $L/youtube.BLOCKED ] && [ ! -f $L/youtube.BLOCKED.probing ] && { echo "CLEARED BEFORE 23:30 (seen $(date '+%T'))"; exit 0; }
  sleep 20
done
age=$(( ( $(date +%s) - $(stat -c %Y $L/youtube.BLOCKED 2>/dev/null || echo 0) ) / 60 ))
[ "$age" -lt 45 ] && { echo "SKIPPED: last check only $age min ago"; exit 0; }
[ -f $L/youtube.BLOCKED ] || { echo "NOFLAG: flag already gone at $(date '+%T')"; exit 0; }
mv $L/youtube.BLOCKED $L/youtube.BLOCKED.probing
bash pace.sh youtube yt-dlp -F "https://www.youtube.com/watch?v=dFLzfpVOkvI" > "$LOG" 2>&1
n=$(grep -c -E "^[0-9a-z-]+ +(mp4|webm|m4a)" "$LOG")
if [ "$n" -gt 0 ] && ! grep -q -i -E "429|not a bot|HTTP Error 403" "$LOG"; then
  { cat $L/youtube.BLOCKED.probing; echo "$(date '+%F %T') cleared by the AW hub: one -F probe of dFLzfpVOkvI via pace.sh listed $n formats, no 429/bot/403 ($LOG). Builds pull one at a time through pace.sh."; } > $L/youtube.BLOCKED.cleared-2026-12-21b
  rm $L/youtube.BLOCKED.probing; echo "CLEAR: $n formats at $(date '+%T')"
else
  { cat $L/youtube.BLOCKED.probing; echo "$(date '+%F %T') AW hub probe 7 (-F dFLzfpVOkvI): still blocked ($LOG). Flag kept."; } > $L/youtube.BLOCKED
  rm $L/youtube.BLOCKED.probing; echo "BLOCKED at $(date '+%T')"; grep -i -E "429|bot|403" "$LOG" | head -2
fi
