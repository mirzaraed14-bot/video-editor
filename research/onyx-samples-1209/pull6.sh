#!/usr/bin/env bash
# Ninjas ep 220 (6gtLSwMyQ3c): AUDIO section 37:00-55:00 around chapter "40:00 AI Bots Secretly Communicating", then transcribe.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1209"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
LOCK="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/lock.sh"
TX="/x/Claude Projects/video-editor-client/video-editor/.claude/skills/rough-cut/scripts/transcribe.sh"
id=6gtLSwMyQ3c; d="$R/ninjas/$id"; mkdir -p "$d/raw"; cd "$R"
echo "$(date -u '+%F %T') pull ninjas ep220 section 2220-3300"
bash "$PACE" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs --write-info-json -f 'ba[format_note*=original]/ba[language^=en]/ba/18' \
   --download-sections "*2220-3300" -o "$d/raw/$id.%(ext)s" -- "$id" > "$d/pull.log" 2>&1
rc=$?
if [ $rc -eq 75 ] || grep -qi "confirm you.re not a bot" "$d/pull.log"; then echo "STOP blocked"; touch "$R/STOPPED"; exit 75; fi
[ $rc -ne 0 ] && { echo "FAIL rc $rc"; exit 1; }
mv "$d/raw/$id.info.json" "$d/" 2>/dev/null
f=$(ls "$d/raw/$id".* | head -1); case "$f" in *.mp4|*.mkv|*.mov|*.m4v) ;; *) ffmpeg -v error -y -i "$f" -map 0:a:0 -c copy "$d/raw/$id.mkv" && mv "$f" "$d/";; esac
touch "$d/PULLED"; echo "$(date -u '+%F %T') ok $id section (offset 2220 s)"
bash "$LOCK" gpu bash "$TX" "$d" > "$d/tx.log" 2>&1 && echo "$(date -u '+%F %T') tx ok $id" || echo "$(date -u '+%F %T') tx FAIL $id"
