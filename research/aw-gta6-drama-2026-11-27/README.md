# AW GTA 6 drama news Short (Mandy's actor + the Lucia writer): research 27 Nov 2026

## ▶ STATUS: resume here (27 Nov ~08:25 PC clock): WRITER pass DONE, reported to the hub, STOPPED for Affan's OK
- **PITCH-writer.md**: W2 "the GTA 6 writer's blog, actually read" (~34 s), locked 25K = NO PICK at 150K; written up because he picked it.
  NOT max effort: a silent card turn (no on-camera voice reads the post), no ear-check, YouTube BOT CHECK hit at 07:58 (flag written;
  one more section ran after it), Instagram partial. Her credit is now PRIMARY: the game's opening credits, "Written By" (one of four), `proof/credit_written_by.png`.
- Evidence: Asmongold is the only streamer on camera on the writer; IG = image posts (top 27.7K likes), 3 reels (≤ 5K views); writer
  Shorts ≤ 2.3K; X 2.1M / 2M / 707K / 674K; ARAKO 525K (faceless).
- Raw archived post: `archive_raw/`. New clips: Asmongold official writer segment, X re-cuts, Lucia 4K intro mezzanine, ARAKO (never used).
- Cold read (10 defects) + final advisor (6) applied: `tools/fix4.py`, `tools/fix5.py`. Proof images showing the writer's photo/handle deleted; the raw clips (`src/asmon_writer_*`, `src/x_*`, `src/arako_*`) still carry them.
- Meter: 83 % at the start of the writer pass, 85 % at ~08:00, see the report for the end.
- Earlier (Mandy pass, not picked): PITCH.md A2 40K; FACTS/SOURCES cover both.

## Rule slip (hub, 27 Nov)
- 07:58: a hand-written for-loop ran one more YouTube section after the first bot page. Fix: every pull now goes through
  `tools/pull1.sh` (checks `youtube.BLOCKED` before the pull, writes it after a bot/403/429, exit 75), and loops use `|| break`. `dl2.sh`
  already checked the flag at the top of every row.

## Layout
- `notes/` sub-agent fact files (Mandy, writer, blog archive, social proof). `api/` raw YouTube API JSON (contains a personal IG URL inside
  a stream description: never copy it out). `src/` clips. `asr/` transcripts. `proof/` frame sheets. `tools/asr.py`, `tools/asr.sh`, `dl2.sh`.
