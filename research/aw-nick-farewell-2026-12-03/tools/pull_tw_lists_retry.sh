#!/usr/bin/env bash
# v0.8 (hub, 3 Dec): ONE retry of the two 7-day clip listings that came back empty at 09:56 (xQc, CaseOh), through twpace.sh (180 s apart).
cd "$(dirname "$0")/../tw"
for ch in xqc caseoh_; do
  bash ../tools/twpace.sh yt-dlp --no-warnings --flat-playlist --print "%(id)s|%(title)s|%(duration)s|%(view_count)s|%(timestamp)s|%(url)s" \
    "https://www.twitch.tv/$ch/clips?filter=clips&range=7d" > "clips7d_${ch}_retry.txt" 2> "clips7d_${ch}_retry.err"; rc=$?
  echo "$ch rc=$rc lines=$(wc -l < "clips7d_${ch}_retry.txt") err=$(tail -1 "clips7d_${ch}_retry.err" | cut -c1-160)"
done
echo TW-DONE
