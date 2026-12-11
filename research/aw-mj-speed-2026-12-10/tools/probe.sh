#!/usr/bin/env bash
# probe.sh <file> <tag> : silent checks on a pulled section (aw-mj-speed, 10 Dec 2026). Nothing plays.
# -> proof/<tag>_sheet.jpg (1 fps contact sheet, 320 px tiles), proof/<tag>_probe.txt (streams + EBU R128 + silences), asr/<tag>.wav (16k mono for ASR)
set -u
f=$1; tag=$2
D="/x/Claude Projects/video-editor-client/video-editor/research/aw-mj-speed-2026-12-10"
{ ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate:format=duration,bit_rate -of default=nw=1 "$f"
  echo "--- ebur128"; ffmpeg -hide_banner -nostats -i "$f" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary:"
  echo "--- silences (-40 dB, 0.3 s)"; ffmpeg -hide_banner -nostats -i "$f" -map 0:a:0 -af silencedetect=n=-40dB:d=0.3 -f null - 2>&1 | grep -E "silence_(start|end)" | head -60
} > "$D/proof/${tag}_probe.txt"
ffmpeg -hide_banner -loglevel error -y -i "$f" -vf "fps=1,scale=320:-1,tile=8x16" -frames:v 1 -q:v 3 "$D/proof/${tag}_sheet.jpg"
ffmpeg -hide_banner -loglevel error -y -i "$f" -map 0:a:0 -ac 1 -ar 16000 "$D/asr/${tag}.wav"
echo "probe done $tag"
