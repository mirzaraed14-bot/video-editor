#!/usr/bin/env bash
# Fetch YouTube's static mid-video auto-frame (hq2.jpg, about 50 %) for each id, 1.5 s apart, inside ONE pace.sh youtube slot.
# Stops on the first 403/429 and writes the youtube.BLOCKED flag (own error only).
set -u
out="$1"; shift
locks="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks"
for id in "$@"; do
  for f in hq2; do
    code=$(curl -s -o "$out/${id}_$f.jpg" -w '%{http_code}' --max-time 20 "https://i.ytimg.com/vi/$id/$f.jpg")
    echo "$(date '+%T') $id $f $code"
    if [ "$code" = "429" ] || [ "$code" = "403" ]; then
      echo "$(date '+%F %T') hp-speed(mj-one-act format check) i.ytimg.com $f.jpg HTTP $code on $id" > "$locks/youtube.BLOCKED"
      echo "BLOCKED $code"; exit 3
    fi
    sleep 1.5
  done
done
echo DONE
