# LESSONS: Afterhours faceless GTA 6 Shorts (newest first)

Format: lesson → change made → file. A lesson that repeats becomes a PLAYBOOK rule. AW lessons stay in AW's LESSONS.md.

## 2026-12-10: Short A build (job `projects/ahf-gta6-crime-calls/`)
- **A source upload can stop inside its last word** (WCNC ends mid-"s" of "suspicious"). → Check the tail of every clip that ends a
  Short before sequencing; here the hiss was extended 0.115 s from its own spectrum (`build/audio.py` `extend_hiss`), disclosed.
- **A short quote is only usable if the words around it were measured.** Kennedy's "This is anecdotal evidence" has no pause
  after it (and words before "This"), so the sequence's own rule dropped the beat: A shipped with 3 voices. → sequence from
  large-v3 word times, never a panel time.
- **A "+50%" payoff straight after a "-50%" chart reads as "it went up"** (cold read of the build). → at sequence time, cold-read
  the payoff card in order after the card before it, not on its own. **His call 10 Dec: "Keep as is"**: he read the risk and
  kept "+50%" over "A 50% SWING". Flag the cold-read risk; the wording is his.
- **Cutting a beat shortens the card that sat over it.** Without Kennedy the 6 → 3 chart had under 2 s. → re-time cards from
  words, and check the key number's hold after any beat change.
- **A derived number says so on screen** ("numbers read off the police chart's bars"); a before/after legend says the window
  ("week before / week after").
- **Trailer footage carries its own news banners and handles.** → crop the gameplay panel above them (here: nothing below source
  y765) and look at one frame per shot.
- **large-v3 word times can collapse inside a hook** (several words stacked after "down"). → cross-check with wav2vec2 forced
  alignment and the waveform before cutting or captioning.
- **A source's sound can start after its picture** (Fox clip +19 ms). → read ffprobe `start_time` per stream and offset the picture.
- **A 16:9 chart in a 9:16 split leaves an empty half for the whole beat.** → give every beat a lower-panel element at sequence time
  (here: the poster's name, then the chart's own figure as each thing is named).
- **"Drop in calls" and "dropping calls" sound the same before a "k".** A quote that reads oddly in a sequence is checked with
  large-v3 on two or three windows before it is captioned or sent for approval.
- **Rounding a caption time up leaked a one-frame caption past a cut.** → keep caption times at 6 decimals and check every cut pair.

## 2026-12-09 — pilot research
- **A viral "police data" story can be a handful of phone calls.** The Greensboro "GTA 6 cut crime 50 %" chart was calls for service,
  ~6 → ~3 robbery calls; the same department's NIBRS report for the week ending 29 Nov logged stolen cars 24 → 36. → Before any
  "data says" Short, open the PRIMARY source (the department's own post AND its own report) and check: what is counted, how many,
  which window. → PLAYBOOK § 5, README claim sheet; `research/A-crime-findings-2026-12-09.md`.
- **Plain news reading is a dead form for GTA 6 Shorts** (43 BAFTA news Shorts, 42 at ≤ 1,000). → B defaults to B1 stitched voices +
  receipts. → PLAYBOOK § 3.
- **The channel's own Shorts set the odds:** 51 Shorts, 1 at 500K+ (face-cam, June); since August 0/30. → p(500K+) ≈ 3 % for every
  pitch until the faceless cell has its own results. → PLAYBOOK § 4.
- **Tool notes:** YouTube's transcript panel (Chrome, muted) gives spoken lines with start times without any download; pulls only via
  pace.sh (HLS, sections ≤ 2 min). thegameawards.com nominee search lists categories by game title, and performers separately
  (GTA VI = 7 by title + Manni L. Perez = 8).

## 2026-12-09 (evening): what the two cold reads and the advisor caught before Affan saw it
- **A card must be exactly as true as its source.** "THE 50% WAS 3 CALLS" was only true for robbery (fights were 8 → 4). Measure
  unlabelled bars (px per unit from a labelled bar) and keep only whole numbers that also match the printed % → "ROBBERY'S 50% = 3
  CALLS". → SEQUENCES § A, findings "Chart bars measured".
- **One row from a report is a cherry-pick unless the card shows both directions.** "Stolen cars 24 → 36" sat next to "all property
  211 → 168"; dropped. The robbery row goes on screen only with its 28-day count. → claim sheet A, NEVER row.
- **A streamer's mid-stream line is not his vote.** ImDontai's "this my game of the year" (Zelda, 35:55) was followed by "wait but GTA";
  his opener says he voted GTA. Read the whole stream's start and the lines after a quote before captioning a pick. → § B beat 2.
- **Check predecessor shows.** "Rockstar never won GOTY" is only true for The Game Awards (2014 on): Spike's VGX 2013 gave GTA V
  Game of the Year. → claim sheet B.
- **Look at who is on camera before writing "speaker on camera".** WCNC's anchor is on camera only 0:00-0:09; Gutfeld sits in a box
  beside Fox's graphic; NBC's chyron must be cropped. Contact sheets (`ffmpeg fps=1/2,tile`) of each pulled clip, before sequencing.
- **Predictions are numbers from a named file.** Centre/range/P95 now come from `ah_uploads_all_2026-12-09.tsv` (last 30 Shorts:
  median 2,357, P10-P90 1,183-7,715, P95 11,472).
- **A half-scale browser look is not a frame check; the pulled file is.** B's ImDontai beat was sequenced as "his Game of the Year
  ballot at 0:08" from Chrome; the pulled 1080p frame shows the MOST ANTICIPATED page with 0/30 votes cast. Any claim about what is on
  screen waits for the pulled file at full size (or is marked unchecked), before the sequence goes to Affan. → SEQUENCES rev 3.2.
- **A YouTube /shorts/ URL autoplays on load** (10 Dec streamer sweep: one Short played ~1 s before the mute ran). → in every research brief: read Shorts by API (`videos`) or the watch-page form `/watch?v=<id>`, never open `/shorts/` in Chrome.
