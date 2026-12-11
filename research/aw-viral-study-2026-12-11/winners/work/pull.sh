#!/usr/bin/env bash
# one AW Short at a time through the shared queue; stops at the first bot page / 429 / 403
cd "X:/Claude Projects/video-editor-client/video-editor"
L="X:/Claude Projects/video-editor-client/video-editor/research/aw-viral-study-2026-12-11/winners"
B="projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED"
while [ -n "${WAITPID:-}" ] && kill -0 "$WAITPID" 2>/dev/null; do sleep 5; done
for id in FKr-ntxhCXA oDNWD8cfr4Q 1Xpr2Lc1FfM CDLI_ff2AQc GucTAOLPWLo K9EVU1xwyv8 daZnu55Jp6I -7mDkjhQqPs DVp1dcrtClk vkkAdQ3pDYI 5pAkl-XWGH0 tdQWh5hutpI OJvwtaDtezE M0AyiRBU_E8 05LDUBumoH8 LM3_gboKx1Q; do
  [ -f "$L/pulls/STOP" ] && { echo "STOP file"; exit 0; }
  ls "$L/pulls/$id".m* >/dev/null 2>&1 && continue
  echo "$(date '+%T') queue $id" >> "$L/pulls/LOG.txt"
  bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp --no-warnings --no-playlist -f "bv*[protocol^=m3u8][vcodec^=avc1][height<=1280]+ba[protocol^=m3u8]/bv*[protocol^=m3u8][height<=1280]+ba[protocol^=m3u8]/b[protocol^=m3u8]" --merge-output-format mkv -o "$L/pulls/%(id)s.%(ext)s" -- "https://www.youtube.com/watch?v=$id" > "$L/pulls/last.log" 2>&1
  rc=$?; echo "$(date '+%T') $id rc=$rc $(tail -1 "$L/pulls/last.log" | cut -c1-200)" >> "$L/pulls/LOG.txt"
  if [ $rc -ne 0 ]; then echo "STOPPED on rc=$rc" >> "$L/pulls/LOG.txt"; cp "$L/pulls/last.log" "$L/pulls/err_$id.log"; grep -qiE "not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "$L/pulls/last.log" && echo "$(date "+%F %T") aw-study-winners $(grep -iE "not a bot|429|403|Too Many" "$L/pulls/last.log" | head -1 | cut -c1-200)" > "$B"; exit $rc; fi
  if [ $rc -eq 75 ]; then echo "BLOCKED already" >> "$L/pulls/LOG.txt"; exit 75; fi
  if grep -qiE "not a bot|HTTP Error 429|HTTP Error 403|Too Many Requests" "$L/pulls/last.log"; then
    echo "$(date '+%F %T') aw-study-winners $(grep -iE 'not a bot|429|403|Too Many' "$L/pulls/last.log" | head -1 | cut -c1-200)" > "$B"; echo "WROTE FLAG" >> "$L/pulls/LOG.txt"; exit 75; fi
done
echo "ALL DONE $(date '+%T')" >> "$L/pulls/LOG.txt"
