#!/usr/bin/env bash
# queue14 (11 Dec 2026): the 32 s Short quoting Downey "There's no Marvel Cinematic Universe without me. Yeah, I did everything" (to identify its source clip and hear the words).
D="$(cd "$(dirname "$0")/.." && pwd)"
rm -f "$D/src/STOP"
bash "$D/tools/pull.sh" J2w2JCL-DWM 0:00-0:32 full
