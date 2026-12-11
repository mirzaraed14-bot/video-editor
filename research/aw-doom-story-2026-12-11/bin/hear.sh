#!/usr/bin/env bash
# hear.sh <mkv> <short>: silent wav + medium.en words
cd "X:/Claude Projects/video-editor-client/video-editor/research/aw-doom-story-2026-12-11"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate:format=duration -of csv "file:$1"
ffmpeg -v error -y -i "file:$1" -ac 1 -ar 16000 src/$2.wav && bash bin/asr_run.sh src/$2.wav | grep -E "done|ABORT|LOCK"; cat src/$2.wav.lines.txt
