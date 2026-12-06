#!/usr/bin/env bash
# Onyx samples 2026-12-04 (main session): ONE paced pull per source through pace.sh youtube (180 s, one stream).
# Shorts: picture + sound (<=1080p). Everything else: AUDIO ONLY, original language, for transcription.
# No captions/timedtext, no cookies. Any exit 75 (BLOCKED) or a bot page stops the whole run.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1204"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
cd "$R"
grep -v '^#' sources.tsv | while IFS=$'\t' read -r slug role id what; do
  d="$R/$slug/$id"; mkdir -p "$d/raw"
  if [ -f "$d/PULLED" ]; then echo "skip $id (have it)"; continue; fi
  rm -f "$d/FAILED"
  if [ "$role" = short ]; then F='bv*[height<=1080]+ba[format_note*=original]/bv*[height<=1080]+ba/b'; else F='ba[protocol^=m3u8][format_note*=original]/ba[protocol^=m3u8]/ba[format_note*=original]/ba[language^=en]/ba/18'; fi
  echo "$(date -u '+%F %T') pull $slug $role $id"
  bash "$PACE" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs --write-info-json --merge-output-format mp4 \
      -f "$F" -o "$d/raw/$id.%(ext)s" -- "$id" > "$d/pull.log" 2>&1 < /dev/null
  rc=$?
  if [ $rc -eq 75 ] || grep -qi "confirm you.re not a bot" "$d/pull.log"; then echo "$(date -u '+%F %T') STOP: blocked on $id (rc $rc)"; touch "$R/STOPPED"; exit 75; fi
  [ $rc -ne 0 ] && { echo "$(date -u '+%F %T') FAIL $id rc $rc (see $d/pull.log)"; touch "$d/FAILED"; continue; }
  mv "$d/raw/$id.info.json" "$d/" 2>/dev/null
  # transcribe.sh reads only .mov/.mp4/.mkv/.m4v: rewrap an audio-only pull into .mkv (stream copy), keep the original beside raw/
  f=$(ls "$d/raw/$id".* | head -1)
  case "$f" in *.mp4|*.mkv|*.mov|*.m4v) ;; *) ffmpeg -nostdin -v error -y -i "$f" -map 0:a:0 -c copy "$d/raw/$id.mkv" && mv "$f" "$d/";; esac
  touch "$d/PULLED"
  echo "$(date -u '+%F %T') ok $id: $(ffprobe -v error -show_entries stream=codec_type -of csv=p=0 "$d/raw/$id".* | tr '\n' ' ')"
done
echo "$(date -u '+%F %T') pulls done"; touch "$R/PULLS-DONE"
