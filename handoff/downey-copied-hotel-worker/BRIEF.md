# BRIEF: Downey Copied A HOTEL Worker (AW Short, full edit)

## ▶ STATUS: resume here (18 Dec, ~03:30 PKT)
Code build running (RUN.md has the step list). No Premiere writes. His live cut re-read 03:22, identical to 02:04.

## 1. What was ingested
- Tella `https://www.tella.com/video/affans-video-au2g4ym0` (235 s, silent fetch, never played) -> `tella/` (guide.mp4, guide_16k.wav, tella.words.json, frames, sheets).
- His live timeline, read 18 Dec 02:04 (read-only) -> `premiere/readback.his.tsv` (V1 18 / V2 2 / A1 19, 34.767 s, nothing on other tracks).
  He was PLAYING "They're Literally Harry, Ron, Hermione - raw cut" at that moment (playhead +2 s in 2 s). Our read does not move anything.
- Route: **code-built .mov from his cut**, the Giraffe precedent (`mj-giraffe-money/BRIEF.md` § 8). No Premiere sequence is created or written; export stays his.

## 2. His notes, resolved (Tella s -> his timeline s)
| # | Tella | He said (short) | Timeline | What the edit does |
|---|---|---|---|---|
| 1 | 8-15 | "extend this a little bit because the camera is snapping" | opening V2 cover 0-2.067 | The camera switch is at media 61.30: 1 stray wide-shot frame after the cover (verified, `proof/his/snap.jpg`). The cover now runs to the switch. |
| 2 | 30-37 | "the most sickest, highest quality Dr. Doom, most menacing overlay" (his V2 lift) | 9.750-11.217 | Full-frame Doom picture over "that's what Dr. Doom should sound like"; Downey's audio stays. |
| 3 | 57-65 | "when he changes his accent, go from colorful to zero saturation ... come back" | "I'm hearing this guy speaking" 7.39-9.25 | B&W |
| 4 | 73-78 | "go back to zero saturation here ... come back" | "well hold on, hold on please" 17.95-19.70 | B&W |
| 5 | 87-95 | "again zero saturation ... come back" | "you want to record my voice? ... management" 21.69-25.083 | B&W |
| 6 | 101-200 | "footage of Robert Downey Jr. as Doom accent" ... "'perhaps you may consider the alternative of perhaps joining the family of Doom' ... we need that part in higher quality" ... "after this we're going to put that part here" | insert at 28.833, after "actual dialect." | A/V row with ITS SOUND: RDJ doing the Doom voice at Comic-Con 2026, clean HQ (no phone shot, no burned captions). Replaces the trailer row he deleted. |
| 7 | 209-216 | "a little bit of a hard zoom on ... Robert Downey Jr. saying absolutely not" | ~34.1 | hard punch-in on "Absolutely not" (his ask overrides the no-punch-in default) |
| 8 | 217-226 | "make sure Jimmy's is in the middle-ish because the caption will be in the middle ... not all the way up top" | Jimmy shots 28.83-32.88 | His own framing on the second Jimmy clip (scale 375.67, pos -0.4728/0.8422) is the reference; the first Jimmy clip (same camera) gets the same. The black band above gets a blurred fill. |
| 9 | 227-233 | "pretty easy to make creative. Start the build of this as well." | all | base AW style + creative layer |

Zero-saturation edges come from where he paused his playhead, snapped to word gaps / cuts: mapped, not heard.
His deletions (decisions): the trailer voice row 6 and row 8 (jersey bit). The Short ends on "Absolutely not."

## 3. His cut as words (base)
Row 1 Kimmel "how did you come up with the accent?" -> "It's so crazy. I'm staying at this resort near where we're shooting [in] England, and I'm hearing this guy speaking. I was like, that's what Dr. Doom should sound like. I'm going to call him over. I go, what's your name? And it turns out he's from Latvia. He worked at the hotel, and he was really cool. And I was like, dude, come to my room. And he's like, well, hold on, hold on, please. And I go, come on, I just want to record. He's like, you want to record my voice? Let me check with management. And I completely copped this guy's actual dialect." -> [NEW: Doom voice at Comic-Con] -> Kimmel "Does the Latvian accent guy get a credit at the end of the film?" -> Downey "Absolutely not."

Hub fix kept: row 2 "It's" is re-cut from the source (in point 61.000 -> 60.883, 7 frames earlier; the cover is extended to match).

## 4. Text sequence of the full edit (~40 s)
Base = house AW kit: template engine (Topaz on soft faces, head lock, one push per shot change, AW grade, glow bars where letterboxed, Gretaros captions with the CapCut morph, max 3 words, 1 in 3 coloured, host line italic), labels low ("ROBERT DOWNEY JR." after the opening cover, "DOCTOR DOOM VOICE · COMIC-CON 2026" or the source's own event name on the insert, "JIMMY KIMMEL"), two SUBSCRIBE pills (re-placed: not in the first 5 s, not over an overlay or label, not on the payoff), voice chain, soft premium SFX on each entrance, no music.

## 5. Catalog pass
Read all of `research/effects-catalog/CATALOG.md` (FX-01..84) and looked at all 140 stills as 4 contact sheets (`proof/catalog/s0..s3.jpg`), not each at full size.
- **Creative layer as built:**
  1. **The accent drains the colour:** zero saturation on his three accent spans (his ask), colour snaps back.
  2. **Doom reveal:** hard cut into the menacing trailer mask with a green flash and a deep impact (his overlay ask). The planned E05 eye-line match cut was dropped: the two faces do not line up.
  3. **Waving country flags** on the ENGLAND and LATVIA tags (replaces the FX-24 map: no map data on disk, and two flags read faster).
  4. **Paparazzi flashes** (E10a) into the Comic-Con stage.
- His own moves: the colour spans, the hard punch-in on "Absolutely not", the Doom overlay, the stage insert.
- Stage clip: TheMovieReport.com's 4K upload of Comic-Con 2026 Hall H (`CTPNIQHMxC4`, 196.80-210.55, 13.75 s), Marvel's screen feed; framed so the uploader's date box and watermark never show.
- Better than the last (Giraffe): the look itself tells the joke (colour drains every time he does the man's voice), and the payoff voice is shown from a real HQ source.
- Length ~48.6 s.

## 6. Locks and rules
Silence (ffmpeg/ffprobe/ASR only). Nothing on C: except the venv. No Premiere write, save or export. No git commit. Writes only in this job folder (+ a review copy in `X:\Claude Projects\Exports\`). YouTube only through pace.sh with the block flag. Report to the hub only.

## 18 Dec ~05:10, his notes on the preview (PREVIEW v1) — apply to the next export

1. The Doom-voice stage part drags: **cut his pauses in half**, not a tight cut. Done as: 8 pauses, 3.57 s removed, stage line 13.75 s -> 10.0 s (build/insert.json 'segments'), 3-6 frame dissolve at each join, 60 ms audio crossfade, captions remapped.
2. Head-to-toe shots: his face sits far above the captions, **pull him down**. Done as: both wides moved down 330 px (face y ~440 -> ~770), blurred fill + white edge line above (the Jimmy treatment), push-in on his face.
3. **Fix the four faults** from the first export: two stray frames, late "I go", flash washing his face.
