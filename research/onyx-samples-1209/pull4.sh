#!/usr/bin/env bash
# Speaker checks: small PICTURE-ONLY sections (<=480p, no audio) of beats outside the permitted Shorts. One paced stream via pace.sh youtube.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1209"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
cd "$R"; while [ ! -f "$R/PULLS2-DONE" ]; do [ -f "$R/STOPPED" ] && exit 75; sleep 30; done
while IFS=$'\t' read -r slug id secs; do
  [ -z "$slug" ] && continue
  d="$R/$slug/$id/pic"; mkdir -p "$d"
  [ -f "$d/PULLED" ] && { echo "skip $id pic"; continue; }
  args=(); for s in $secs; do args+=(--download-sections "*$s"); done
  echo "$(date -u '+%F %T') pic $slug $id $secs"
  bash "$PACE" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs -f 'bv*[height<=480]/b[height<=480]' "${args[@]}" \
      -o "$d/%(id)s_%(section_start)s.%(ext)s" -- "$id" > "$d/pull.log" 2>&1
  rc=$?
  if [ $rc -eq 75 ] || grep -qi "confirm you.re not a bot" "$d/pull.log"; then echo "$(date -u '+%F %T') STOP: blocked on $id"; touch "$R/STOPPED"; exit 75; fi
  [ $rc -ne 0 ] && { echo "$(date -u '+%F %T') FAIL $id rc $rc"; continue; }
  touch "$d/PULLED"; echo "$(date -u '+%F %T') ok $id: $(ls "$d" | tr '\n' ' ')"
done < pics.tsv
echo "$(date -u '+%F %T') pics done"; touch "$R/PICS-DONE"
