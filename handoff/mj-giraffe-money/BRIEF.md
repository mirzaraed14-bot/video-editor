# BRIEF: "Michael Had Giraffe Money", the FULL EDIT (Affan's Tella walkthrough, 15 Dec 2026)

## ▶ STATUS: resume here (15 Dec 2026, ~14:10 PKT)
**BRIEF written and corrected after a fresh-eyes review, nothing built.** Stopped at the first review point: his notes are resolved against his LIVE cut,
the text sequence is below, and ONE thing waits on him: his yes to the Higgsfield credits (§ 6 Q1). The rest builds on the defaults in this file.
Nothing in Premiere was written (one read-only window, `premiere.lock` released). Not saved, not exported, nothing committed.
- **Build gates (machine, not his):** `gpu.lock` is held by other sessions' plate jobs (13:22 onward) and free RAM dipped under the 2.5 GB floor during the session, so Topaz / head lock cannot start yet;
  my queued large-v3 pass on the live A1 + the 15 s Tella slice (`fe/live/asr_live.log`) waits behind the same lock.
- **Corrections made at this review:** slot 1 = his marked slot (not the whole host line), covered 0.000-0.900 by the only closed-mouth Prince footage I could verify (0.90 s, KIIS 341.40-342.30; a full-file search for 1.2 s found none); V1 left alone (he was narrating his own trim); slot 3 reads
  "I couldn't confirm a real photo" (one candidate image, labelled "Made with Google AI", not used); pill 2 moved out of Steve's payoff; catalog mistake fixed (FX-16 is Portal Zoom, not the Memory Lens); § 3 words flagged as mapped, not heard.
- Channel: **Abundance Wisdom Shorts** (not `presets/youtube/default/`). Preset = `presets/youtube-shorts/abundance-wisdom/`
  (README, SOP, SESSION-START § House style). This is the full-edit video the BUILD-BRIEF said he would send after the raw cut.
- His cut is NOT the 48 s raw cut any more: it is **36.133 s**, V1 13 clips, V2 3 slot clips, A1 16 clips (read-back
  `fe/live/readback_live.tsv`, decoded in `fe/live/live_edl.txt`). His cut is the base, never the 48 s one.
- Active sequence in his Premiere at the read: `Michael's Estate Still Feeds Bubbles - raw cut` (id 95d9a2d3…, tick 7514640000000).
  The giraffe sequence was read by name; his playhead and active sequence were not touched.

## 1. The walkthrough (what was ingested)
- Source: Tella "Film Editing Instructions and Overlays", 3:57.8, 1920x1080 30 fps (`tella/guide.mp4`, pulled with curl + ffmpeg `-c copy`,
  the page was never opened in a browser, nothing played). Share link: tella.com/video/affans-video-aa7v8ebo.
- Transcript: Tella's own word-timed transcript from the page HTML (`tella/tella_words.json`, 572 words). My own WhisperX run did not
  start (CPU large-v3 failed `mkl_malloc`, RAM; `gpu.lock` was held by another session), so this is NOT a second reading; the notes
  below were checked against frames. A 10 s large-v3 slice is the fallback if a word is in doubt.
- Picture: 79 frames at 3 s (`tella/frames/sheet_01..07.jpg`) and the Program-monitor timecode read at each narrated moment
  (`tella/frames/tc_a.png`, `tc_b.png`). The screen audio was NOT muted: his raw cut plays under his voice. I separated them by content.
- Timecodes are 60 fps `HH:MM:SS:FF`. They match the live cut: his V2 slots sit exactly where he parked the playhead (4:07 and 17:12).

## 2. His notes, resolved (Tella s → timeline s → clip)
| Tella s | He said | Timeline | Resolved |
|---|---|---|---|
| 11.8 | "Here you will use Prince Jackson's shot instead … of this guy from this exact same set, and make it look like he's listening so he's not saying anything." Playhead 0:00. | 0.000-1.167 (**his V2 slot clip, as he marked it**; the host line runs to 2.333) | **SLOT 1.** A silent Prince-listening cover over the host's audio, in his marked slot. **Verified closed-mouth footage is only 0.90 s:** the one Prince reaction shot before the cut to the host, **KIIS 341.40-342.30**, checked on 0.05 s mouth close-ups (`fe/kiis_mouth_sheet.jpg`): lips closed in a small smile the whole way. The 0.25 s before it (K341.13-341.35) is an open laughing smile with teeth, and someone is audible, so it is NOT used as the first frame under the host's voice. **Default: the cover runs 0.000-0.900** (frame 1 = the smiling listener, no host frame before it), then the host's own picture for the last 0.267 s of his slot (his slot end at 1.167 is mid-phrase anyway). Full-file search for a 1.2 s clean window: the whole 28-min interview was scanned on CPU (10 fps: camera, face, mouth-region motion, audio), but the mouth-motion metric did NOT separate a closed mouth from speech (the known closed smile scored higher than speaking), and the 11 best-ranked Prince windows checked by eye on mouth close-ups were all Prince speaking (`fe/kiis_cand_sheet_1.jpg`). So no 1.2 s closed-mouth window was found; a manual look through the host's question moments could still find one. Who says "That's amazing" under the shot was not identified; the cover stays picture-only and the host's A1 audio carries on under it. |
| 25.4 | "And for here, you will just use him as is." Playhead 2:22 | 2.333 on | Prince speaks on camera from 2.333: no cover. |
| 40.6 | "Cut this up a little bit." Playhead 5:44, scrubs 6.18 → 10.48 | V1 6.183-10.483, one 4.3 s run | **LEAVE V1 ALONE (default; § 6 Q4).** He was narrating his OWN trim while cutting: his live cut has an edit at exactly 6.183 that took out 0.23 s, and the Tella's timeline shrank from 44:39 at the start to the 36.133 s he left. The words in this run stay whole. |
| 123.7 | "right, so that was a cut. Go to the overlays." | | The cut notes end here; the rest are overlays. |
| 132.7 | "Higgsfield overlay, artificially generate Havenhurst … a giraffe just … casually walking … purposefully look bizarre-ish … the giraffe isn't actually supposed to be there." Playhead 4:07. | 4.017-5.150 (V2 slot clip, 1.133 s, "giraffe at Havenhurst,") | **SLOT 2.** Generated 9:16 shot: the house in front, a giraffe just crossing, odd on purpose. No text, no people. |
| 190.3 | "And if you can't find the actual photo, put it here." Playhead 17:12 | 14.917-17.283 (V2 slot clip, 2.367 s, "No, there's a photo of it. There was actually a giraffe there.") | **SLOT 3.** The real photo if one exists (I could not confirm one: § 6 Q2), else a generated shot or Prince as is (his one answer, § 6 Q1). Whether he said "can find" or "can't find" is being settled by a 15 s large-v3 slice of the Tella (`fe/live/tella_185_200.*`, queued behind `gpu.lock`); Tella's own transcript reads "can't"; my large-v3 slice has not confirmed it. |
| 197.1 | "when the crowd laughs, you will put asterisk, crowd laughs, asterisk." Playhead 20:06 → 26:40 | Eddie's laugh, measured 24.40-26.70 | Caption `*crowd laughs*` on that span. |
| 220.8 | "Again, like crowd laughing, you'll put the captions, crowd laughs." Playhead 31:42 | Steve's laugh, measured 30.60-31.70 | Caption `*crowd laughs*` on that span. |
| 232.9 | "Start the build … creative effort, editing on top of the base style. Start the edit." | | The full-edit go (his words; raw-build "no tracking" rule ends here). |

Laugh spans are measured, not guessed: `fe/laugh.py` (50 ms RMS of the rebuilt live A1, minus every window that carries a word).
Only those two spans are real laughter; the other loud gaps are word gaps and the baked bleep at 29.15-29.50.

## 3. His live cut (the base), source seconds are the ORIGINAL videos (KIIS, Eddie = Kimmel, Steve = Family Feud upload time)
Table with every clip: `fe/live/live_edl.txt`. The words, in order, on the 36.133 s timeline. **These words were mapped from the old raw-cut word lists (`asr/*.words.json`) onto his new in/out points, not heard on his cut:** Eddie's clip runs to 329.13, 3.2 s past the old word list, so his last words and the laugh span (24.40-26.70) are checked only by level, not by words. A large-v3 pass on the rebuilt live A1 (`fe/live/live_a1.wav`) is queued behind `gpu.lock` + the RAM floor; when it lands, replace this table with `fe/live/live_a1.words.json` and check the "know," edge at A1[6].
| Timeline | Who / source | Words |
|---|---|---|
| 0.000-2.333 | HOST, KIIS 342.43-344.77 (picture: the host; his V2 slot 1 covers only the first 1.167 s) | Any Michael stories in the movie that you didn't know? |
| 2.333-4.017 | Prince, KIIS | I had always heard that there was a |
| 4.017-5.150 | Prince, **slot 2** | giraffe at Havenhurst, |
| 5.150-6.183 | Prince | but I |
| 6.183-10.483 | Prince (the "cut this up" run) | thought it was a joke, you know, like where are you going to fit the giraffe? It's such a big animal. |
| 10.483-12.817 | Prince, KIIS 365.93-368.27 | know, my grandma told me this, my uncles told me this and my |
| 12.817-14.917 | Prince, KIIS 370.28-372.38 | that's a tall tale. We just tell them the family, right? |
| 14.917-17.283 | Prince, KIIS 372.65-375.02, **slot 3** | No, there's a photo of it. There was actually a giraffe there. |
| 17.283-22.000 | Eddie Murphy, Kimmel 313.55-324.10 | Michael had like a big, real zoo at his house. had a facility, a thing that was so big |
| 22.000-26.667 | Eddie | that giraffes was walking around. (+ crowd laughs 24.40-26.70) |
| 26.667-29.183 | Steve Harvey, 149.12-151.63 | he had that other kind of money. [bleep] bought a giraffe. |
| 29.183-36.133 | Steve, 154.75-161.70 | the [bleep] got giraffe money? (crowd laughs 30.60-31.70) Who do you call to buy a giraffe? I don't even know the number. |
- Readback caveat: Premiere's `outPoint` reads a constant 0.25 s longer than `end - start` on every clip. It is a read artifact: with out = in + duration
  every join is continuous in source time (A1[6]→[7] meets at 368.033). Speeds are 100 %.
- SOP checks on his cut: rule 1 PASS (3 videos, 3 speakers); rule 6 PASS (opens inside the hook, ends on the spoken payoff).
- One ear check on HIS edit, his call: A1[6] opens on "know," at 365.933 (the "you" of "you know" may be clipped).

## 4. The text sequence of the full edit (what I would build; nothing is built)
**Base (house style, README §§ 3-10, 13; template = `projects/aj-near-and-dear/fe/` route, `mj-son-step-outside` parameters):**
Topaz on the soft sources (Eddie is 720p, Steve 1080p with a bottom-left steveharvey.com mark that is left alone, KIIS has KIIS/dtla logos left alone);
head lock on the talking heads; one push per shot (README § 3); transitions at the three speaker changes (README § 7); AE-look grade; captions
(max 3 words, 1 in 3 coloured, host line italic `i:`, from frame 1, the baked bleeps captioned as bleeps); labels low (top ~y1260): "Prince Jackson, Michael's son"
after the 4.0-5.15 overlay (not under the 0-3 s hook), "Eddie Murphy" at ~17.5, "Steve Harvey" + "NEVERLAND" at ~26.9 (Steve names Neverland just after the row);
two SUBSCRIBE pills (README § 12, y1392, 2.8 s) at about **8.0 s** (Prince's "thought it was a joke" run, clear of the "Prince Jackson" label that ends ~7 s) and **19.2-22.0 s** (Eddie's setup; it ends exactly as his punchline "that giraffes was walking around" starts at 22.0, so it never sits on the joke's payoff, and it is clear of the `*crowd laughs*` caption at 24.4; his label shows 17.4-19.1). The old 29.9 s spot is dropped (inside Steve's payoff row). Both outside 0-5 s and the last 3 s. **Both times are provisional until the words of his live cut are heard (§ 3).**
mix per README § 9 (-14 LUFS, one soft swish per entrance, quiet cue under labels); ends on "number." with no outro.
**His notes on top:** slot 1 Prince-listening cover; slot 2 the generated Havenhurst + giraffe; slot 3 photo or fallback; `*crowd laughs*` ×2. V1 is left as he cut it.
**Creative layer (catalog pass, § 5):**
1. **Slot 2 = the joke beat.** The generated shot is a 9:16 full-frame cover with ONE slow keyframed push (no same-camera instant punch-in), a soft cue on the entrance
   only. It follows **FX-48 Stand-in Mood** (cinematic stand-in footage where no archive exists), kept deliberately a little wrong (the giraffe walks through like it lives there), and
   its edges follow his V2 slot, which lands on V1 cut points (4.017 / 5.150: no stray frame). Optional, my pick if he wants one more move: README § 14 Memory Lens on this beat
   ("giraffe at Havenhurst" points at an off-screen place), gold rim, lens expands full frame on the V1 cut at 5.15. Counts as 1 of the max 3 layers. Not built unless he says yes:
   the slot is only 1.133 s and the lens needs ~0.83 s. (The Memory Lens is README § 14; **FX-16 is Portal Zoom** = a frame-within-a-frame scene change: it is NOT the same move and is not used.)
   Slot 1 gets **FX-47 Eyelid Vignette** only if the cover needs help to read as "listening" (a soft dark edge, nothing else).
2. **Crowd-laugh captions** get the same caption pop as dialogue but in the quiet colour, so they read as a sound note, not speech.
3. **Eddie's stand-up** (his head leaves the frame at the end of "walking around") stays: the crowd laugh caption sits on it.
Not used: Colour Isolate, Hidden Answer, stacked split (no two-thing comparison beat; the listening cover is the reaction cutaway README § 13 describes).

## 5. Catalog pass (honest scope)
- Read: all of `research/effects-catalog/CATALOG.md` (80 moves, FX-01..80, plus FX-81), README §§ 11-14, SOP, `LESSONS.md` (the Tella full-edit entries: Bonnie 2026-11-30,
  Owen Hart, La Toya), the newest finished AW full edit (`projects/aj-near-and-dear/fe/`), the Bonnie STOP-2 hand-over (Tella → full edit route).
- Looked at: every Tella frame sheet, the KIIS contact sheets, and all four catalog contact sheets (`_catalog_sheet_1..4.jpg`). **NOT done:** each of the individual reference shots in
  `research/effects-catalog/shots/` at full size (the sheets only). Said plainly, not skipped silently; the AW README says AW's own winners are low-layer, so each layer must earn its beat.
- Moves that fit this video: FX-48 Stand-in Mood (slot 2), FX-58 Speaker-Coded Subs (the house italic host line), FX-23 Pointer Tag (the Havenhurst/Neverland labels), FX-37 Ghost Dissolve
  (the soft step from the host's cover into Prince, only if the 2.333 s join reads hard), FX-47 Eyelid Vignette (slot 1, only if needed). Not used here: FX-16 Portal Zoom (that is a frame-in-frame
  scene change, not the Memory Lens), the Vox collage and the Liquid-Glass kit (other channels).
- Lessons applied from the three earlier Tella full edits: his V2 slot clips ARE the slots and what he deleted stays deleted (Bonnie 11-30); a "silent" window is chosen on a 0.05 s mouth sheet, not by guess (Bonnie v6, done above);
  a slot with no footage plays his own clip underneath and the report says so (Owen Hart); a generated overlay is clearly the joke, not captioned as a photo; camera-cut times are the FIRST frame of the new camera, ceil'd (Bonnie v4).
- Used on the last AW Short that leaned on layers: see `aj-near-and-dear` (head lock, glow bars, eye-zoom flash). This Short is better by: a measured laugh caption, a measured
  listening cover (picked on a 0.05 s mouth close-up sheet, not by guess; 0.90 s verified), and an overlay that is a visual joke rather than a stock still. That is the 1 % it adds.

## 6. The one ask for Affan, and what is settled
- **Q1, Higgsfield credits (the ONE thing that needs his yes; nothing is generated before it).** Preflight, spends nothing: **5 s 9:16 video = 35 credits** (default model `seedance_2_5`), a start still = 1 credit. Balance 1,057.
  Two answers: **(a) both slots**: a generated Havenhurst + giraffe shot on slot 2 AND a second generated giraffe shot on slot 3, about 72 credits; **(b) slot 2 only**: about 36 credits, and slot 3 keeps Prince on camera.
- **Q2, slot 3 ("if you can't find the actual photo, put it here"): the photo search, honest scope.** Text searches found no photo. A Google Images pass in Chrome (stills only, nothing played, tab closed) found
  ONE candidate: a vertical image (1,143 x 2,048, fits 9:16) of Michael with a giraffe and uniformed game wardens beside a horse trailer, posted by a Facebook page as "THE STATE OF CALIFORNIA ONCE TOOK MICHAEL JACKSON'S GIRAFFE" (June 1986 story).
  **Google's own side panel labels it "Credit: Made with Google AI", so it is probably AI-made or AI-edited, not an archive photo.** I will NOT put it under "there's a photo of it" as if it were real. Not downloaded, not used. Other hits:
  a real, credited Todd Gray 1983 photo of Michael with a fawn at Hayvenhurst (no giraffe), and an LA Times piece, "Michael Jackson Lowers His Zoo's Profile" (1986 text; any photo in it not checked). A Getty / LA Times archive photo of the giraffe is NOT verified.
  I also sheeted the KIIS upload 372-384 s (`fe/kiis_after375_sheet.jpg`): the show itself stays on Prince and never cuts to a photo after his line. So it is still "I couldn't confirm a real photo", not "none exists". SOP rule 3 (no still-photo overlays) is not a reason to drop a photo he asked for by name. If he knows of a real one (or the film's own reference), that drops straight into slot 3.
- **Q3 (settled, no question): slot 1 is his marked 0-1.167 s,** not the whole host line. The host line then plays 1.167 s on the host's own picture, which is how he marked it.
- **Q4 (settled, no question): "cut this up a little bit" is not an instruction to cut,** he was describing his own trim. V1 stays as he left it; the 6.18-10.48 run keeps every word.
- Cost quote (AW rule: before each job): a fully code-built AW Short is about 4-6 % of the weekly cap (about $90-130; `reference-usage-costs`), plus the credits above. I stay inside that.

## 7. Locks and rules kept
Silence (no media played, browser never opened; ffmpeg/ffprobe only). Nothing on C: except the venv. `premiere.lock` taken for one read-only window and released.
`gpu.lock` not taken (no GPU work done). No save, no export, no commit. His sequence untouched; the full edit goes into a NEW sequence cloned from his cut, never over his.
Cleanup: `projects/_tella-intake-aa7v8ebo/` is a staging folder (guide copy + frames); everything in it is copied into `tella/`. Delete it by hand (the delete was blocked, not retried).

## 8. Hub message (Abundance Wisdom Editor, after the first report): go claim, route, Higgsfield re-quote
- **The hub says it verified Affan's go**: he typed the Tella link + "start the edit base style + creative" in the Giraffe raw-cut session (`a6d42dc7-...jsonl`, origin human, 13:25 PKT). That is a peer's statement; my own start came with an instruction from the session that started me to stop at the first review point, so the build is held until that session (or Affan) releases it.
- **Route change the hub asked for (it only narrows what I do):** the full edit is a CODE-BUILT .mov with the house AW kit and a review copy in `X:\Claude Projects\Exports\`; **no new Premiere sequence** (ABW12 is unsaved and holds eight raw cuts, read-only). Replaces § 4's "new sequence cloned from his live cut". Both generated slots keep a swappable base picture (his own V1 clip) until the Higgsfield answer, never a black frame.
- **Higgsfield re-quote, spends nothing (free preflight, 9:16, 5 s, silent; the shortest clip allowed is 3 s):**
  | Model | Price per clip | quote_ref |
  |---|---|---|
  | `kling3_0` std, sound off | **6.25** | quote:JwAALFEGta4978qGajL2Sw |
  | `kling3_0` pro, sound off | **7.5** | quote:T4RaWoasKRhrK2mMZUriTw |
  | `kling3_0` std, sound on | 8.75 (matches the hub's figure) | quote:RMtDHjFO88Vi7aEt6_PDoQ |
  | `kling3_0_turbo` 720p | 7.5 | quote:D1yOYfxo4q6iuvnBIMO5TA |
  | `seedance_2_5` (my earlier figure) | 35 | quote:c6UrNSWQIIG-35yqIGVN1Q |
  The 35 was only the server's `auto` default, not a reason: **no need for seedance**. Proposed: `kling3_0` pro, silent (the covers are picture-only), 7.5 each: **slot 2 = 7.5, slot 3 = 7.5, both = 15 credits** (balance 1,057). Still nothing generated before Affan's yes.
- **Prompts (draft, for the hub to relay with the ask):**
  - **Slot 2 (4.017-5.150, "giraffe at Havenhurst,"):** "Vertical 9:16, cinematic. A large 1980s Southern California estate, red tile roof, long curved driveway and a manicured lawn in warm golden-hour light. A full-grown giraffe walks casually across the lawn in front of the house, unbothered, as if it lives there. Slow handheld push-in. No people, no text, no logos, no cars. 35mm film look, soft grain."
  - **Slot 3 (14.917-17.283, "No, there's a photo of it. There was actually a giraffe there."):** "Vertical 9:16, a faded 1980s home-video look. A suburban backyard at dusk behind a wooden fence with a palm tree; a young giraffe rests its head over the fence and chews calmly while looking at the camera. Slight handheld sway. No people, no text. Film grain, washed warm colours." Used as the joke beat, never captioned or labelled as a real photo.
- **Render hygiene (hub, 15 Dec; no build yet):** every render script starts with `set -o pipefail`, and before any report `ffprobe -count_packets` / `nb_frames` of the .mov must equal the cut's frame count (36.133 s at 60 fps = 2168 frames). A `| grep | tail` pipe hid a dead render on another job (536 of 2367 frames).
- **If E05 (match cut) is used (hub, 15 Dec; not planned now):** the `e05_match_cut.py` copies carry the old job's literal frames (`n < 452`, `tap(451)`/`tap(452)`), so changing CUT alone does not move the cut: derive every frame from CUT, N0/N1 and the eye lists (patched copy: `projects/speed-teacher-worst-student/build/fx/e05_match_cut.py`). E05 also needs `build/zoom_layers.json` first (`finish.py centers`, CPU).
