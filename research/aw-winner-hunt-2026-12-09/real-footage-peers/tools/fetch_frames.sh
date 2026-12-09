#!/usr/bin/env bash
# Fetch YouTube static auto-frames for "<id>/<frame>" tokens (frame = hq1|hq2|hq3), 1.5 s apart, inside ONE pace.sh youtube slot.
# Hub rule (9 Dec): i.ytimg stills only, one paced slot, <= 40 images, no other endpoints. Stops on 403/429 and writes the flag.
set -u
out="$1"; shift
[ "$#" -le 40 ] || { echo "more than 40 images: refused"; exit 2; }
locks="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks"
for tok in "$@"; do
  id=${tok%/*}; f=${tok#*/}
  code=$(curl -s -o "$out/${id}_$f.jpg" -w '%{http_code}' --max-time 20 "https://i.ytimg.com/vi/$id/$f.jpg")
  echo "$(date '+%T') $id $f $code"
  if [ "$code" = "429" ] || [ "$code" = "403" ]; then
    echo "$(date '+%F %T') hp-speed(real-footage-peers) i.ytimg.com $f.jpg HTTP $code on $id" > "$locks/youtube.BLOCKED"
    echo "BLOCKED $code"; exit 3
  fi
  sleep 1.5
done
echo DONE
