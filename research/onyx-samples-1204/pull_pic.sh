#!/usr/bin/env bash
# Picture check pulls (advisor 12-04): ONLY the picked + runner-up spans, <=480p, paced through pace.sh youtube. No captions, no cookies.
set -u
R="/x/Claude Projects/video-editor-client/video-editor/research/onyx-samples-1204"
PACE="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh"
cd "$R"
while IFS=$'\t' read -r slug id secs <&3; do
  [ -z "$slug" ] && continue
  d="$R/$slug/$id/pic"; mkdir -p "$d"
  [ -f "$d/DONE" ] && { echo "skip $id"; continue; }
  args=(); IFS=',' read -ra S <<< "$secs"; for s in "${S[@]}"; do args+=(--download-sections "$s"); done
  echo "$(date -u '+%F %T') pic $slug $id $secs"
  bash "$PACE" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs -f "b[height<=480]/bv*[height<=480]+ba/bv*[height<=480]" \
     "${args[@]}" --merge-output-format mp4 -o "$d/$id.%(section_start)s.%(ext)s" -- "$id" > "$d/pull.log" 2>&1 < /dev/null
  rc=$?
  if [ $rc -eq 75 ] || grep -qi "confirm you.re not a bot" "$d/pull.log"; then echo "$(date -u '+%F %T') STOP: blocked on $id (rc $rc)"; exit 75; fi
  [ $rc -ne 0 ] && { echo "$(date -u '+%F %T') FAIL $id rc $rc"; continue; }
  touch "$d/DONE"; echo "$(date -u '+%F %T') ok $id: $(ls "$d"/*.mp4 2>/dev/null | wc -l) section file(s)"
done 3< sections.tsv
echo "$(date -u '+%F %T') pic pulls done"
