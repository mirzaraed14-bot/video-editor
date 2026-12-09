#!/usr/bin/env bash
# probe.sh <src/file.mkv> <tag>: ffprobe line, a 16-tile frame sheet, a 16 kHz wav, then ASR (medium.en under gpu.lock).
set -u
f="$1"; tag="$2"
D="X:/Claude Projects/video-editor-client/video-editor/research/aw-hp-newcast-2026-12-09"
cd "$D" || exit 1
mkdir -p asr proof
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate:format=duration,bit_rate -of compact=p=0 "$f"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
step=$(python -I -c "print(max(1.0, float('$dur')/16))")
ffmpeg -v error -y -i "$f" -vf "fps=1/$step,scale=320:-1,tile=8x2" -frames:v 1 "proof/sheet_$tag.jpg"
ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 "asr/$tag.wav"
bash tools/asr_run.sh "$D/asr/$tag.wav" 2>&1 | tail -1
cat "asr/$tag.wav.lines.txt" 2>/dev/null
