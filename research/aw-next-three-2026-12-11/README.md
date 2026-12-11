# AW: next three Shorts (research only, text only)

## ▶ STATUS: resume here (11 Dec 2026)

Task from the AW hub session: three word-for-word sequences, no builds, sent to the hub one at a time.
Limits: 8 YouTube pulls (5 used), 15 API searches under label `aw-next-three` (11 used; a 12th was refused, daily quota gone), about 2.5 % of the week (~$55).

| Slot | State (11 Dec, ~18:35) |
|---|---|
| 1 Roast | **As asked (the brothers): no pick.** **Offered and now finished instead:** `SEQ-1-janet-dunk.md`, "Michael Jackson Called Janet DONKEY", 45.0 s, final order 11 Dec ~18:50, cold read and advisor done, waiting for Affan. First draft: `SEQ-1-janet-dunk.draft1.md` |
| 2 Strange choice | **FINAL, sent to the hub 11 Dec evening:** `SEQ-2-thriller-prank.md`, "Michael Jackson TERRIFIED His Kids", 30.0 s, four interviews and films, all on disk. Another channel told the story in 2024 (`hymsHNAuGPE`, 712,320 views). `SEQ-2-toy-stores.md` = the dropped alternative |
| 3 Real event | **Cancelled for this session by the hub** (an Avengers: Doomsday session took it). Left over for anyone who wants it: Columbus word times (GQ `xtWjPRzwClU` 113-210 s, has the official screen test) and `dl/radWIRED_s501-621.mkv` (Radcliffe, WIRED 2019, not read yet) |

Open on both: nobody has listened to the lines. Slot 2: the advisor has not seen the last order.

Web research by Codex (gpt-6-luna): `web/dns-answer-n3a.md`, `web/dns-answer-n3b.md`.

## Tools in this folder
- `tg.py "<file regex>" "<text regex>" [max]`: searches 1.8M transcript lines on disk (`tscan.pkl`). Run with `PYTHONUTF8=1`.
- `ys.py <tag> <viewCount|relevance> <short|any|medium|long> "query" [extra=..]`: YouTube API search, saved to `api/`.
- `lists.py`: AW's last 50 uploads and everything posted in 2026.

## Sources already proven
- Columbus, GQ: `research/aw-rickman-rowling-2026-12-09/dl/xtWjPRzwClU_s25-145.mkv` and `_s145-267.mkv`; lines in the `asr/` folder next to it. https://www.youtube.com/watch?v=xtWjPRzwClU (real time = file time + 25 s, or + 145 s).
