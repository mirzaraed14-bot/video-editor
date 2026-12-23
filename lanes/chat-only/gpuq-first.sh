#!/usr/bin/env bash
# gpuq-first.sh = gpuq.sh with a PRIORITY ticket (AW hub, 21 Dec 2026): same lock, same memory gate, but the ticket sorts ahead of
# every normal gpuq.sh ticket, so it runs right after the CURRENT holder finishes. Use only when the hub names a job as first
# (21 Dec: Humble, on Affan's "I WANT THE HUMBLE SHORT ASAP"). It never stops or pre-empts a running holder.
# gpuq.sh <label> <command...> : run <command> holding .locks/gpu.lock, FIRST COME FIRST SERVED (AW hub, 2026-12-15).
# Why: lock.sh/glock.sh are an mkdir race, so a chain that re-takes the lock straight after releasing it starved Lucius
# (45 min) and Bubbles (1 h+) on 15 Dec. Here every caller takes a numbered ticket in .locks/gpu.queue/ and only the
# OLDEST ticket may take the lock. Calling gpuq.sh again for your next step puts you at the BACK of the queue.
# - One GPU step per call. Never wrap a CPU-only step (stage A, ffmpeg finish) in it.
# - Waiters touch their ticket every 2 s; a ticket untouched for 120 s (dead waiter) is dropped.
# - A gpu.lock older than 90 min is treated as left behind by a killed run (same as lock.sh).
# - The head ticket polls every 0.2 s (others every 2 s) so it wins the release race against old mkdir-loop waiters.
# - MEMORY GATE (16 Dec): the head ticket takes the lock only when Windows commit headroom >= GPUQ_MIN_COMMIT_MB (default 6000)
#   and free RAM >= 2000 MB (checked every 5 s via memfree.py); it keeps its head place while it waits, and .locks/gpu.memwait
#   says so (reading + head label; removed once memory is back). A failed probe counts as no memory. GPUQ_MIN_COMMIT_MB=0 turns it off.
# - GPUQ_NAME=<name> uses another lock name (tests only).
set -u
[ $# -ge 2 ] || { echo "usage: gpuq.sh <label> <command...>" >&2; exit 64; }
label=$1; shift
name=${GPUQ_NAME:-gpu}
L="/x/Claude Projects/video-editor-client/video-editor/projects/_onyx-batch2-2026-10/.locks"
lock="$L/$name.lock"; q="$L/$name.queue"
mkdir -p "$q"
safe=$(printf '%s' "$label" | tr -c 'A-Za-z0-9._-' '_')
t="$q/0_$(date +%s%N)_$$_$safe"   # PRIORITY ticket: "0_" sorts ahead of every normal ticket
echo "$$ $(date '+%F %T') $label: $*" > "$t"
trap 'rm -f "$t"' EXIT
trap 'rm -f "$t"; exit 130' INT TERM
said=0
memok_at=0
memsaid=0
HERE="$(cd "$(dirname "$0")" && pwd)"
while :; do
  touch "$t"
  now=$(date +%s)
  for f in "$q"/*; do
    [ -e "$f" ] || continue
    m=$(stat -c %Y "$f" 2>/dev/null || echo "$now")
    [ $((now - m)) -gt 120 ] && rm -f "$f"
  done
  head=$(ls -1 "$q" 2>/dev/null | sort | head -1)
  if [ "$head" = "$(basename "$t")" ]; then
    if [ "${GPUQ_MIN_COMMIT_MB:-6000}" -gt 0 ] && [ $((now - memok_at)) -ge 5 ]; then
      read -r av hr < <(python -I "$HERE/memfree.py" 2>/dev/null | tr -d '\r')
      if [ "${hr:-0}" -lt "${GPUQ_MIN_COMMIT_MB:-6000}" ] || [ "${av:-0}" -lt 2000 ]; then
        [ $memsaid -eq 0 ] && echo "gpuq.sh: head, waiting for memory (commit headroom ${hr:-?} MB, RAM ${av:-?} MB): $label" >&2 && memsaid=1
        echo "$(date '+%F %T') PAUSED for memory: commit headroom ${hr:-?} MB (need ${GPUQ_MIN_COMMIT_MB:-6000}), RAM ${av:-?} MB (need 2000); head: $label" > "$L/$name.memwait"
        sleep 5; continue
      fi
      rm -f "$L/$name.memwait"; memok_at=$now
    fi
    if mkdir "$lock" 2>/dev/null; then break; fi
    age=$(( now - $(stat -c %Y "$lock" 2>/dev/null || echo "$now") ))
    if [ "$age" -gt 5400 ]; then rm -rf "$lock"; continue; fi
  elif [ $said -eq 0 ]; then
    pos=$(ls -1 "$q" | sort | grep -n -F "$(basename "$t")" | cut -d: -f1)
    echo "gpuq.sh: queued for $name.lock at position ${pos:-?}: $label" >&2; said=1
  fi
  if [ "$head" = "$(basename "$t")" ]; then sleep 0.2; else sleep 2; fi
done
rm -f "$t"
echo "$$ $(date '+%F %T') $label: $*" > "$lock/owner"
# HEARTBEAT + OWNER CHECK (21 Dec): a render that ran past 90 min was treated as dead, so the next job started on top of it,
# and the first one's exit then deleted the second one's lock. The holder now touches the lock every 60 s and only removes its own.
mine() { [ "$(cut -d' ' -f1 "$lock/owner" 2>/dev/null)" = "$$" ]; }
( while sleep 60; do kill -0 $$ 2>/dev/null || exit 0; mine || exit 0; touch "$lock"; done ) </dev/null >/dev/null 2>&1 &
hb=$!
trap 'kill $hb 2>/dev/null; mine && rm -rf "$lock"' EXIT
trap 'exit 130' INT TERM
"$@"; rc=$?
exit $rc
