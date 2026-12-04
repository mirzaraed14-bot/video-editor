#!/usr/bin/env bash
# pull_yt.sh: aw-bond research pulls, ONE at a time through pace.sh youtube (180 s apart), sections <= 2 min, no cookies/captions.
# Stops at the first bot page / 429 / 403 and writes youtube.BLOCKED.
ROOT="/x/Claude Projects/video-editor-client/video-editor"; cd "$ROOT/research/aw-bond-pattinson"
LOCKS="$ROOT/projects/_onyx-batch2-2026-10/.locks"
pull() { id=$1; sec=$2; tag=$3
  log="src/${id}.log"
  bash "$ROOT/projects/_onyx-batch2-2026-10/pace.sh" youtube yt-dlp --no-playlist --no-write-subs --no-write-auto-subs --no-write-thumbnail \
    --download-sections "*$sec" -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 \
    -o "src/%(id)s_${tag}.%(ext)s" "https://www.youtube.com/watch?v=$id" > "$log" 2>&1
  rc=$?
  if grep -q -i -E "confirm you.re not a bot|HTTP Error 429|HTTP Error 403|Sign in to confirm" "$log"; then
    echo "$(date '+%F %T') aw-bond yt-dlp $id: $(grep -i -m1 -E 'bot|429|403' "$log")" > "$LOCKS/youtube.BLOCKED"; echo "BLOCKED at $id"; exit 75; fi
  echo "$id rc=$rc $(ls src/${id}_* 2>/dev/null | grep -v log)"
}
pull K3elJwmxsRA 0:00-0:27 teaser
pull NiiN9oM-utY 0:00-1:41 rememberme
pull _ZzvpWwmU-g 0:00-0:11 craig2021short
echo ALLDONE
