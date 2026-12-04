#!/usr/bin/env bash
# Nick's Final Day Twitch clips, one at a time, >= 180 s apart via twpace.sh (after pull_vod_sections.sh). Stops at the first error.
cd "$(dirname "$0")/../clips"
while read name url; do
  [ -z "$name" ] && continue; [ -s "nick_tw_$name.mp4" ] && continue
  bash ../tools/twpace.sh yt-dlp -q --no-warnings -o "nick_tw_$name.mp4" --write-info-json "$url" || { echo "FAIL $name"; exit 1; }
  echo "OK nick_tw_$name.mp4 $(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of csv=p=0 nick_tw_$name.mp4 | tr '\n' ' ')"
done <<'L'
ggGranny_3454637627 https://www.twitch.tv/nickeh30/clip/SaltySleepyArugulaHotPokket-Lqltxkd1iZTAVJXP
execMethod_2607255472 https://www.twitch.tv/nickeh30/clip/RockyArtsySkirretPeteZarollTie-HdDMGMUKX43uNkCS
nickCrazy_1730676914 https://www.twitch.tv/nickeh30/clip/BeautifulEnergeticBottleKappaRoss--Ga9p90VSOmJyxhr
L
echo TW-DONE
