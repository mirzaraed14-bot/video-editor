#!/usr/bin/env bash
# hq2 for every pick, one paced slot, 1.5 s apart
d="$1"; mkdir -p "$d"; n=0
while read -r id s; do [ -z "$id" ] && continue; n=$((n+1)); [ $n -gt 38 ] && break
 c=$(curl -s -o "$d/$id.jpg" -w '%{http_code}' "https://i.ytimg.com/vi/$id/hq2.jpg"); echo "$(date '+%T') $id $c"; sleep 1.5; done < "$2"
