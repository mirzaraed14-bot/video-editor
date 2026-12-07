# RUN: hp-trio-almost-quit ("HP Trio almost quit × Alan Rickman", AW Short, working name)

## ▶ STATUS: resume here (7 Dec 2026, 16:35 PKT, build session, Sonnet): STOP 1 DELIVERED (all 7 beats placed, read-back PASS); WAITING for Affan's go
- Brief: `BUILD-BRIEF.md` (hub, 7 Dec). His sequence: `SEQUENCE-LOCKED.md` (7 beats, locked, verbatim). **Report: `DELIVERY-STOP1.md`.** Proof: `premiere/READBACK.md` (PASS).
  STOP 1a report: `DELIVERY-STOP1a.md` (its read-back: `premiere/READBACK.stop1a.md`).
- ABW11 > bin "HP Trio Almost Quit" > **"HP Trio Almost Quit - raw cut"** (id 9d5a4301-2738-497b-8204-90aaa2c3c146; clone of Sequence 02, 1080x1920 @60). NOT saved (he saves).
  It holds 17 V1/A1 spans (B1-B5 at 0-31.333, the Rickman half at 31.333-51.617), 4 V2 covers and 49 markers. The end is 51.617 s against his ~45 s.
- **The window ran 16:24:19-16:24:39** (`premiere/run_window.py --stop1`, log lines tagged STOP1 in `premiere/run_window.log`).
  - Pre-state = the STOP 1a + hold read-back, byte for byte.
  - `stop1_a`/`b`/`c` all printed their done lines; every key set holds; no errors (`premiere/stop1_{a,b,c}.out`).
  - Read-back `premiere/readback.stop1.tsv`, verified PASS.
  - His active sequence was this raw cut (ticks 0): restored, ticks identical. Sequence 02 untouched (26 clips).
- **Imported now (never overwrite, a re-make is `_v2`/`_v3`):** `seq_src/hpt_rth_v2.mov`, `seq_src/hpt_cos_v1.mov`, plus 2 picture-only subclips in the bin. `--stop1` is ONE-SHOT: its pre-state check
  refuses on the delivered sequence, and it must never be re-run.
- **CLEAN SOURCE (Affan 7 Dec, ~16:50: "find the actual video", the YouTube copy is filmed off a screen): `CLEAN-SOURCE.md`.** No clean upload of the segment exists on YouTube (checked by API + thumbnails, no pulls).
  The clean copy is the special itself, at ~1:01:44-1:04 of 1:42:10: on Max (a tracker lists Pakistan; unverified), the Prime Video / Google Play / Apple stores, and a US Region A Blu-ray.
  WAITING for him to drop the file in `raw/`. Then: mezzanine `_v1`, one audio-xcorr offset, every cut moved by it, edges and words re-checked, swap in one gated window.
- **Next:** his go and his calls (below). STOP 2 (labels, head locks, B-roll framing, his word picks) only on his word.
- **The plan as built:** `premiere/build_stop1.py` -> `premiere/stop1_rows.json`.
  - Beats 1-5 total 31.333 s; Rickman half shifted left 340 frames to 31.333; end 51.617 s vs his ~45 s.
  - Pieces + edges: `analysis/stop1_variants.out`. Levels: `analysis/stop1_levels.out` / `proof/LOUDNESS.md`. Words: `asr/pieces.{small,medium}.en.json` (one WAV per beat).
- `seq_src/hpt_rth_v2.mov` = v1 + static 12.0 dB audio, picture stream-copied (proof `proof/MEZZ_RTH_V2.txt`), the file STOP 1 imports. Never overwrite `hpt_rk_v1.mov`, `hpt_rk_hold_v1.mov`, or (once imported) `hpt_rth_v2.mov` / `hpt_cos_v1.mov`: a re-make is the next `_vN`.
- NEVER re-run `premiere/run_window.py --run` (the sequence exists). No more YouTube pulls today (the hub's last retry was used: pull 2 OK 15:16:35).
- **DECIDED by Affan (7 Dec):** "Keep both" ("It was" and "Yeah" stay in beat 6); "Hold Rickman" (V2 hold of his last frame, placed 15:07, moved with B7 in STOP 1).
- **Still his:** the B6 in by ear (295.200 / 295.250); the B-roll framing; the word options (B2 "that was kind of like,", B3 "I think", B4 "but"/"and", B5 "phone/film", "Like,", "are");
  the B3.2 in (no pause at his trim point); the 5 flashes; the minors covers; the length (51.6 s vs ~45). B5.1 head minors check: clear (`proof/B5_HEAD_DH2.jpg`).

## Rickman half (beats 6-7), STOP 1a layout (history: at STOP 1 the same four spans moved to tl 31.333 / 40.483 / 43.983 / 46.633, see DELIVERY-STOP1.md)
| row | tl in | src in (landed) | src out | dur | words (three readings: large-v3 hears "any doing" for "only doing it"; small.en drops "It was"/"Yeah" and adds "for"; see DELIVERY-STOP1a.md) |
|---|---|---|---|---|---|
| B6.1 | 37.000 | 295.2000 | 304.3500 | 9.150 | As much as I was only doing it, and the rest of us, for seven weeks, they were doing it 52 weeks. It was, this was their life. Yeah, from 12 to 22. |
| B6.2 | 46.150 | 306.7167 | 310.2167 | 3.500 | And you would watch it from the sidelines at times and try to |
| B6.3 | 49.650 | 311.0167 | 313.6667 | 2.650 | throw the odd lifeline in. |
| B7.1 | 52.300 | 364.9833 | 369.9667 | 4.983 | So I feel relieved that I'm not part of something that ruined three young people. |
Beat 6 = 15.300 s (source span 18.47 s; pauses cut 2.37 s + 0.80 s), beat 7 = 4.983 s, Rickman half 20.283 s. End 57.283 s with the 37 s slot.
Edges (a) 25 ms RMS vs local pause min (+-250 ms) or file floor -51.1: B6.1 in FAIL (-22.6 vs -32.2, "and" runs into "As", no pause; both readings end "and" at 295.21-295.22, 10-20 ms after the cut, so a sliver of its tail may sit at the head: his call by ear, option 295.250). The four pause-cut edges and B6.3 out sit INSIDE real pauses and pass. B7 in (-40.5 vs -41.5) and B7 out (-42.2 vs -42.9) pass only the local-minimum reading: no real pause at either (B7 in = a 30 ms dip after "way.", 10.6 dB over the file floor; B7 out = room tone ~10 ms before the laugh). Flagged with markers.
Edges (b) gapped small.en re-read: all clean. Words vs his quote: "It was" (300.16-300.52) and "Yeah" (302.45-302.70) are in the source, kept, flagged (marker + report).
Levels: B6 +4.8 dB (-17.6 LUFS, peak-capped at -1.9), B7 +2.8 dB (-17.0 LUFS, peak -2.7).
B7 end: interviewer on screen the last 8 frames (src 369.828 on); out stops before his laugh (369.98). Flagged.

## B-roll (beat 1 picture: David Yates's voice over the young Trio), on disk only
No red-carpet footage of the young Trio exists on E: or X: (sweep of every HP file; `research/deep-research-2026-11-14/hp-films/inventory.md` + the later HP jobs). Picks, best first:
- **A = Chamber of Secrets Duelling Club crowd** (`projects/harry-potter-prank/src/snape/Wizard Duel_ ... Chamber of Secrets.mp4`, 1080p 23.976, 1.37 Mb/s, 2.39:1 letterboxed): Ron, Hermione and Harry side by side laughing, age ~12. Shots (scdet 0.10): **A1 46.380-48.298 (1.92 s)**, **A2 50.509-53.470 (2.96 s)**; together 4.88 s, beat 1 is ~4 s. Crisp at 100 % (`proof/BROLL_PICKS.jpg` row 2). The other children in frame are the film's own Gryffindor extras (HP film cast). Framing: the three faces span ~1450 source px, so a 9:16 full-height crop holds one face; all three need the AW letterbox (blurred fill) or a pan: STOP 2 call.
- **B = WB official BTS "Hogwarts welcome feast"** (`projects/harry-potter-idea2/src/wbfeast/n4qSSAk8g2I.mp4`, 1080x1920 23.976, 25 Years of Magic): REAL SET footage of young Emma + Daniel at the feast table with the camera rig (top half, 16.68-20.5), film shots of Ron below. A STACKED vertical (two pictures in one frame), SD source = soft at 100 %, WB watermark top right. Many child extras (film cast).
- **C = Sorcerer's Stone wizard chess** (`projects/radcliffe-cant-watch-himself/src_best/films/f1_ss/edG_NsKjE98.mp4`): all three only in a tiny wide (0-2 s), then single close-ups, dark. Weakest.
- Not usable: `harry-potter-idea3/src/set2025/*` and `hboteaser` = the 2025 HBO series' new child cast (NOT the film cast: flagged, excluded); Collider "Making of Hagrid" (Collider logo, Hagrid-led); wbsweets (PoA dorm, no Emma, burned captions).
