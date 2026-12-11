#!/usr/bin/env bash
# pull2.sh <id> <start> <end> <tag> : one section through the shared queue. DON'T EDIT WHILE A PULL RUNS (that broke pull.sh: rc=127).
cd "X:/Claude Projects/video-editor-client/video-editor/research/aw-doom-story-2026-12-11/src" || exit 1
out="${1}_s${2}-${3}_${4}"
bash "X:/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/pace.sh" youtube yt-dlp --no-warnings --no-playlist -f "bv*[protocol^=m3u8][vcodec^=avc1][height<=1080]+ba[protocol^=m3u8]/bv*[protocol^=m3u8]+ba[protocol^=m3u8]/b[protocol^=m3u8]" --download-sections "*${2}-${3}" --merge-output-format mkv -o "${out}.%(ext)s" -- "https://www.youtube.com/watch?v=$1"
rc=$?; echo "$(date '+%F %T') $1 $2-$3 $4 rc=$rc" >> ../PULLS.log; exit $rc
