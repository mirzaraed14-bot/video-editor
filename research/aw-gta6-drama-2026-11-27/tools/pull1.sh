#!/bin/bash
# pull1.sh <url> <outname> [section] [format]: ONE paced YouTube pull. Checks the block flag BEFORE the pull and writes it on a bot
# page / 403 / 429 AFTER, so any loop calling it stops at the FIRST bot page (rule slip 27 Nov 07:58: a for-loop ran one more section).
R="/x/Claude Projects/video-editor-client/video-editor"; LK="$R/projects/_onyx-batch2-2026-10/.locks"; cd "$(dirname "$0")/.."
[ -e "$LK/youtube.BLOCKED" ] && { echo "youtube.BLOCKED present: no pull" >&2; exit 75; }
X=(); [ -n "${3:-}" ] && X=(--download-sections "$3" --force-keyframes-at-cuts)
bash "$R/projects/_onyx-batch2-2026-10/pace.sh" youtube yt-dlp --ignore-config --no-update -q --no-warnings --no-playlist \
  -f "${4:-bv*[height<=1920][width<=1920][vcodec^=avc1]+ba/bv*[height<=1920][width<=1920]+ba/b}" --merge-output-format mp4 "${X[@]}" \
  -o "src/$2.%(ext)s" -- "$1" > "/tmp/pull1.$$.log" 2>&1; rc=$?; cat "/tmp/pull1.$$.log" >> dl.log
if grep -qiE "not a bot|Sign in to confirm|HTTP Error 403|HTTP Error 429" "/tmp/pull1.$$.log"; then
  [ -e "$LK/youtube.BLOCKED" ] || echo "$(date '+%F %T') gta6-drama bot/403/429 on $2" > "$LK/youtube.BLOCKED"; rm -f "/tmp/pull1.$$.log"; exit 75; fi
rm -f "/tmp/pull1.$$.log"; exit $rc
# Loops MUST be: for x in ...; do bash tools/pull1.sh ... || break; done
