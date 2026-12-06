#!/bin/bash
# postpull.sh <section.mkv> <name> <video_start_s> <audio_search_from_s> <audio_search_to_s> : silent checks on one pulled section
# (aw-speed-dec4, 4 Dec 2026): ffprobe, 16 kHz mono wav, a silent frame sheet, and two offset probes (start and end) against the RSS audio.
set -u
f="$1"; n="$2"; v0="$3"; a0="$4"; a1="$5"
D="$(cd "$(dirname "$0")/.." && pwd)"
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,start_time,sample_rate,channels -show_entries format=duration -of compact "$f"
ffmpeg -nostdin -loglevel error -y -i "$f" -map 0:a:0 -ac 1 -ar 16000 "$D/yt/$n.wav"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f" | cut -d. -f1)
ffmpeg -nostdin -loglevel error -y -an -i "$f" -vf "fps=1/2,scale=320:-1,tile=8x6" -frames:v 1 "$D/yt/${n}_sheet.jpg"
python -I "$D/tools/xcorr_offset.py" "$D/yt/$n.wav" "$D/asr/aspire_speed.wav" "$v0" "$a0" "$a1" 0 40
python -I "$D/tools/xcorr_offset.py" "$D/yt/$n.wav" "$D/asr/aspire_speed.wav" "$v0" "$a0" "$a1" $((dur-35)) 30
