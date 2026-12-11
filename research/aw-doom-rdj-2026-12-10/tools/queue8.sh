#!/usr/bin/env bash
# queue8 (11 Dec 2026): endings for the Downey credit Short. Kimmel 2016 + EW Jul 2026 (why Evans said yes), GQ 2023 ("We already had Downey"), BuzzFeed 2022, then Shanghai.
cd "$(dirname "$0")/.." || exit 1
bash tools/pull.sh \
  8XISNKa_q-g 0:00-1:23 full GQHkEYUG4cs 0:00-0:55 full \
  tT7IQe_i3N8 1:44-3:44 s0144 tT7IQe_i3N8 3:44-5:14 s0344 \
  lK7-zwOjb6Y 0:00-2:00 s0000 lK7-zwOjb6Y 2:00-4:00 s0200 \
  2dPogeNhEoQ 7:18-7:50 s0718 \
  xYyU3bIwZhk 0:50-2:50 s0050 xYyU3bIwZhk 2:50-4:50 s0250 xYyU3bIwZhk 4:50-6:50 s0450 xYyU3bIwZhk 6:50-8:50 s0650 \
  xYyU3bIwZhk 26:30-28:30 s2630 xYyU3bIwZhk 28:20-30:20 s2820
