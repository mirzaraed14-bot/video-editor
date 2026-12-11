#!/bin/bash
# wait for the SFX section, then frames + ASR (aw-doom-cast)
cd "$(dirname "$0")/.." || exit 1
tag=$1; off=$2
for i in $(seq 1 110); do
  grep -qE "OK .*_$tag\.mkv" src/queueS.log && break
  grep -qE "BLOCKED|FAIL|PACE REFUSED" src/queueS.log && { cat src/queueS.log; exit 3; }
  sleep 5
done
f=src/3rYcQyl2swI_$tag.mkv; [ -f "$f" ] || { echo "not landed"; cat src/queueS.log; exit 4; }
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration,bit_rate -of csv=p=0 "$f"
ffmpeg -v error -y -i "$f" -vf "fps=1/4,scale=320:-1,tile=6x5" -frames:v 1 proof/sfx_${tag}_sheet.jpg
ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 asr/sfx_$tag.wav
bash tools/asr_when_free.sh asr/sfx_$tag.wav >> asr/asr_wait.log 2>&1
cat asr/sfx_$tag.wav.lines.txt
