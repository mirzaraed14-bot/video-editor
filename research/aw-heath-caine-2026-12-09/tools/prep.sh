#!/usr/bin/env bash
# prep.sh <tag> [...]: for each downloaded dl/*_<tag>.mkv|mp4 -> probe line, asr/<tag>.wav (16 kHz mono), proof/sheet_<tag>.jpg (1 frame / 4 s, 4x3). Silent (files only).
cd "$(dirname "$0")/.." || exit 1
for t in "$@"; do
  f=$(ls dl/*_"$t".mkv dl/*_"$t".mp4 2>/dev/null | head -1); [ -z "$f" ] && { echo "$t: no file"; continue; }
  echo "$t: $(cat "${f%.*}.info.txt" 2>/dev/null | head -1) | $(ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 "$f" | tr '\n' ' ')"
  ffmpeg -nostdin -loglevel error -y -i "$f" -vn -ac 1 -ar 16000 "asr/$t.wav"
  ffmpeg -nostdin -loglevel error -y -i "$f" -vf "fps=1/4,scale=400:-1,tile=4x3" -frames:v 1 "proof/sheet_$t.jpg"
done
