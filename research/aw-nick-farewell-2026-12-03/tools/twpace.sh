#!/usr/bin/env bash
# twpace.sh <command...> : Twitch pulls ONE at a time, >= 180 s apart (the hub's Twitch pace, 30 Nov). Logs to tw/pulls.log.
stamp="$(dirname "$0")/../tw/.last_twitch_pull"; log="$(dirname "$0")/../tw/pulls.log"
last=$(cat "$stamp" 2>/dev/null || echo 0); now=$(date +%s); wait=$(( last + 180 - now ))
[ $wait -gt 0 ] && sleep $wait
date +%s > "$stamp"; echo "$(date '+%F %T') $*" >> "$log"
"$@"; rc=$?; date +%s > "$stamp"; echo "$(date '+%F %T') rc=$rc" >> "$log"; exit $rc
