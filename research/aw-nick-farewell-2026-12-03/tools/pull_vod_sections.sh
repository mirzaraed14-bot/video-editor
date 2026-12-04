#!/usr/bin/env bash
# Pull Final Day VOD video sections (1080p60), one at a time, >= 180 s apart via twpace.sh. Stops at the first error.
cd "$(dirname "$0")/../clips"
while read a b; do
  out="nickvod_2946220229_v${a}-${b}.mp4"; [ -s "$out" ] && continue
  bash ../tools/twpace.sh yt-dlp -q --no-warnings -f "1080p60/720p60/best" --download-sections "*${a}-${b}" -o "$out" "https://www.twitch.tv/videos/2946220229" || { echo "FAIL $a-$b"; exit 1; }
  echo "OK $out $(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,start_time:format=duration -of csv=p=0 "$out" | tr '\n' ' ')"
done <<'L'
32860 33321
31040 31100
31820 31930
32210 32320
L
echo ALL-DONE
