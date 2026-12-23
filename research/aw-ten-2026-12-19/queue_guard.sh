#!/usr/bin/env bash
# One-off queue guard (AW hub, 21 Dec 2026 22:3x). Mackie's render (wrapper 1126) and Paris's stills (wrapper 1980) overlap because the
# old gpuq.sh expired a live lock after 90 min. This kills nothing: it takes the front ticket, holds the lock until BOTH are done,
# then lets the queue go on one at a time. It also keeps the lock fresh for the waiters still running the old script.
set -u
L="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks"
lock="$L/gpu.lock"; q="$L/gpu.queue"; t="$q/0_$(date +%s%N)_$$_hub-guard"
is(){ tr '\0' ' ' < /proc/$1/cmdline 2>/dev/null | grep -q -- "$2"; }
both(){ is 1126 mackie-finish || is 1980 paris-stills; }
old(){ is 2310 kai-stills || is 2532 dumbledore-refit || is 324011 tucker-finish; }
owner(){ cut -d' ' -f1 "$lock/owner" 2>/dev/null; }
beat(){ o=$(owner); [ -n "$o" ] && kill -0 "$o" 2>/dev/null && touch "$lock"; }
trap 'rm -f "$t"; [ "$(owner)" = "$$" ] && rm -rf "$lock"' EXIT
trap 'exit 130' INT TERM
echo "$$ $(date '+%F %T') hub-guard: hold until Mackie and Paris are both done" > "$t"
end=$(( $(date +%s) + 43200 )); n=0
while both && [ "$(date +%s)" -lt $end ]; do
  touch "$t"   # the front ticket stays in the queue the whole time, so nobody else can become head
  if mkdir "$lock" 2>/dev/null; then echo "$$ $(date '+%F %T') hub-guard: holding for Mackie/Paris" > "$lock/owner"; echo "$(date +%T) guard holds the lock"; fi
  n=$((n+1)); [ $((n % 120)) -eq 0 ] && beat; sleep 0.5
done
rm -f "$t"; [ "$(owner)" = "$$" ] && rm -rf "$lock"
echo "$(date +%T) overlap over; queue runs one at a time"
while old && [ "$(date +%s)" -lt $end ]; do beat; sleep 60; done
echo "$(date +%T) no old-script jobs left; guard done"
