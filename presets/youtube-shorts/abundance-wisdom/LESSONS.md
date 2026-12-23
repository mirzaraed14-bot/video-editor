# Abundance Wisdom — LESSONS

One entry per thing a job taught. Newest first. Numbers belong in [README.md](README.md),
procedure in [PLAYBOOK.md](PLAYBOOK.md).



## 2026-12-16 · Affan's hub reviews: Giraffe v4 bulbs, Bubbles v3c 'yes' + stray frame
- **Speed teacher v2: echo and background noise under the voices.** Affan: the picture "looks good", but he wants "the actual speaker audios and the sound effects for the transition that's it". This is the same family as the Lucius music bleed: a source clip's own bed (music, crowd, room) rides under the voice, and the static chain raises it with the voice. → Change: `workflows/vocal-stem.py` (htdemucs voice stem from the SOURCE audio, per piece), then the fixed-profile `denoise_voice.py` for the floor. Measure the gap floor and the echo tail of the FINAL mix before posting. Open: the vocal stem keeps room echo and other voices, so a dereverb is still unsolved here; it is reported with numbers, never stacked. → File: workflows/vocal-stem.py. **Result 16 Dec (v3b):** htdemucs + the fixed-profile denoise removed MUSIC and hiss only. Classroom chatter, other voices and room echo all count as "vocals", so they stayed. A music separator is the wrong tool for a noisy room; it needs a speech-enhancement or dereverb model, which this PC does not have.
- **Giraffe v4: "the lights behind steve harvey are doing some artifacts".** Chronos in-between frames melt blinking or chasing bulbs into blobs. Change: on a plate with blinking lights, the background comes from REAL frames only (a person-masked composite, or no interpolation). Before delivery, check any shot with point lights or LED walls at 1:1 over 6+ consecutive frames. File: lanes/chat-only/lab-notes.md (a candidate for the gate). **Correction 16 Dec ~05:15 (v5 trace):** the melt was born in our own stage-A optical-flow in-betweens of a 30p source, not in Chronos. The fix that passed: cross-fade the two real frames for the in-between on a locked-off shot (a masked flow failed its gate). The trade-off is a slightly softer face on every second frame.
- **Lucius v5: "you can literally hear the base footage music background".** Interview clips with a music bed under the voice ship that music. Change: at intake, check each dialogue source for music (a noise floor in the gaps between words); if there is music, the mix uses an isolated vocal stem for that piece. No music under the voice on any AW Short, only our SFX.
- **Bubbles v3d: a word said OFF camera can't be made 'seen'.** Affan asked to see Prince say "yes", but the interview's own camera was on the host for that word. → Change: at the raw cut, check that the camera is on the speaker for every word the cut leans on (a contact strip around each key word). If it isn't, say so in the pitch; don't find out at review. → File: PITCH-CHECKLIST (hub to add).
- **Bubbles v3c: a cover overran the speaker's 'yes'.** A listening cover must end BEFORE the word he is seen saying (the word onset from wav2vec2, cut 2-4 frames before it), never after.
- **Bubbles v3c: one stray frame (the Hotboxin wall, frame 1118 at 18.633 s) at the head of a shot after a dip.** The source's own camera cut leaked one frame in. The YAVG stray-frame scan missed it (not dark). Change: every delivery gate runs a neighbour-difference spike test (a frame unlike both neighbours) over every cut. It repeats [[feedback-no-stray-frames-at-overlays]].

## 2026-12-16 · Marlon v4 reviewed by Affan in the hub: jittery walk/body overlays, low-quality swarm, Higgsfield missing
His words: "overlay selection It's fine when the the body language and the other overlay pops up but it's too jittery ... those two overlays which are together they are too jittery that that needs to be fixed and the last overlay the very last overlay is not good it's just very low quality just doesn't feel right There has to be something where he's just getting mobbed ... in much higher quality than that Otherwise it looks fine and I think you didn't do the Hicks field ... I told it to incorporate some Higgs field animated type overlays in this"
1. **The jitter metric passed what his eye rejects.** v4's S14/S15 (a 24/25 fps 2009 news clip with blend in-betweens to 60) measured 2.5/0.9/1.3 px/f² and passed, but he still saw judder. Acceleration RMS misses an UNEVEN cadence (alternating step sizes from 24→60 blends) and the source camera's own shake. → Change: low-fps B-roll is gated on step regularity (per-frame subject displacement, ratio of consecutive steps) plus a real-speed side-by-side, not acceleration alone. → File: HUB gate item 7 + lanes/chat-only/lab-notes.md.
2. **REPEAT (AW overlays recognisable + crisp, memory feedback-aw-overlays-recognisable-crisp):** the closing swarm was 1980s SD, while his Tella asked for "the highest quality footage available". The build flagged "all real overlays SD-origin" as a known gap at v1, and it reached him anyway. → Change: an overlay below native HD is a hub-gate FAIL unless he approved that clip by name, never a note. → File: HUB gate.
3. **A held step he directed must stay in front of him.** His Tella ordered Higgsfield for AI1/AI2. The hub held it for a credit OK (correct), but the ask sat in a long list, so he thought the session had skipped it. → Change: any held step he directed goes on LINE 1 of every delivery message for that Short, with the amount and one yes/no. → File: HUB.md.
4. **Process (his words, same turn):** every Short ready for review is posted in the hub as a playable file; he reviews there and the hub forwards his notes verbatim. → memory feedback-reviews-in-the-hub.md.

## 2026-12-15 · Toy Stores v3 sent back by Affan: weak zooms, black letterbox gaps, too few transitions (lesson → change made → file)
His words (to the Toy Stores session, origin human 16:09:31Z in d4ea0e83, verified by the hub): "why are zooms so weak now you made zooms so weak and on the letterbox formats i can still see black spaces and transitions are fewer as well come on man".
- **Fixing jitter never means weaker zooms (REPEAT of the 2 Dec Buffett lesson).** The brief's "zoom depths eased" became a 3-14 % push against the README § 3 house depth by length (0.86 ≤1.4 s, 0.78 ≤2.5 s, 0.75 ≤5 s, 0.67 longer) → v4 uses the house depth wherever the face top stays ≥ y210 (face shots 16-30 %, overlays 28-33 %); two long Prince shots are capped at 7-9 % by the safe line → per job; hub gate now checks zoom depth vs README § 3.
- **A letterbox twin must cover the whole frame.** The fixed 198 % twin covers only band height × 1.98 around the band centre, so bands under ~900 px leave black above and below → twin_scale = 2 × max(cy, 1920 − cy) / bandH × 1.04, blurred → lanes/chat-only/lab-notes.md (l).
- **A transition on every shot change, as in the Bolt template** (11 in 35 s; memory feedback-aw-transition-zoom). v3 had them only at overlay edges (4 in 33 s) → v4 has 10, none on a same-camera joint or a 0.38 s shot → per job.

## 2026-12-15 · Four code-built full edits sent back for jitter (Speed teacher, Dorka, Bubbles, Mackie) (lesson → change made → file)
His words, verbatim excerpts: "the camera is jittery AF ... does not feel 60FPS at all" (Speed); "the camera tracking is so aggressive that it makes me motion sick" (Mackie); "too damn jittery to the fact that we can't even approve this" (Bubbles); "his face feels jittery" (Dorka).
- **Head lock must glide, not chase.** The engine's lock follows the detector almost per frame (`smooth_track.py` sigma 2-3 frames at 60 fps), so the background swims → each build measures the lock offset's second difference per shot and gives the camera a smooth path (the head may drift a little) → per job `build/smooth_track.py` / `full/build.py`; the number goes into README § head lock once a fix passes his eye.
- **Topaz on faces can morph mouths.** Teacher's lips/teeth "mashing", Mackie's opening "moved in in a bad way" → 1:1 mouth A/B of source vs Chronos vs Iris before keeping a face pass → per job.
- **Lips are checked on the picture.** Captions-vs-audio passed while the teacher's mouth trailed the sound on the last line → HUB gate item 7.
- **Grade reads flat on these sources.** He wants richer and more vibrant (Bolt Motivation), never sharper, whiter or noisier; purple streaks = a grade not sitting right → per job; a preset change only after he approves one.
- **The hub gate could not see motion** (contact sheets + audio) and passed all four → HUB DELIVERY GATE item 7 (motion, lips on picture, 60 fps strips at every cut, real-speed proof clip).

## 2026-12-02 · Buffett "Buffett Still Called For Charlie" STOP 2 v1 REJECTED by Affan (lesson → change made → file)
His words (to the STOP 2 session, verbatim excerpt): "Why did you include the bit where ... the text at the beginning warren Buffett dies at 96 who the **** asked ... the position keyframe left to right ... looks absolutely horrible ... there are pretty much no zooms the video is all pixelated there's so much noise in it and there is no morphing of between the captions ... it goes fast at the beginning and then it slows down really nice and easy ... the Charlie and Warren overlay is placed so that the captions are on top of them ... these are beginner mistakes ... you have the whole damn MD file plethora of content".
- **A STOP 2 built from his walkthrough carries ONLY what he asked for, plus the house kit.** The hub's hook card "WARREN BUFFETT / DIED AT 96" was not in his Tella, and the build kept it → v2 removed it and its SFX cue → `stop2/build/make_timeline.py` (`HOOK` off). Rule: hub brief items his walkthrough does not mention are LEFT OUT and asked about in the note, never built → the hub's STOP 2 briefs.
- **A position slide is EASE-OUT: fast in the first frames, then a long soft settle.** v1 used smoothstep (slow-fast-slow, peak mid-move) → v2 `_eo(u, p=3)` with the scale keyed with the position, gated on the export by `qa_p1.py` (peak <= 3 frames after the start, never rises after) → `stop2/build/stage_a.py`, `qa_p1.py`.
- **Zooms follow README § 3 depths, never a gentle cap.** v1 capped every push at ~9 % (copied from Bonnie) → v2 depth table, floor 0.75, face pivot → `make_timeline.py` (`depth_for`, `DEPTH_FLOOR`).
- **The CapCut caption morph pass is part of every AW Short.** v1 skipped it ("no morphing between the captions") → v2 runs `captions/capcut_pass.py` → `stop2/captions/`.
- **Pixelation = Topaz Iris x2 on the face shots: house engine, not an optional extra.** CNBC 1080p shown at 178-237 % is soft and noisy. v1 and v2 skipped Topaz: the STOP 2 brief said "no Topaz unless he says so"; that was the brief's own rule, not his. Change: the hub told v3 to run it (local Topaz, no credits; a watermark test frame first) → HUB.md DELIVERY GATE item 1 already lists Topaz.
- **Captions never sit on an overlay's faces.** v1 had the captions over Charlie and Warren → v2 lifts both overlays 140 px, so the mouths sit above the caption line → `make_timeline.py` `OV_LIFT`.
- **Hub lesson: gate item 1 (STYLE) comes first and fails on sight.** The hub passed v1 on sync, captions and a frame sheet, while it had no Topaz and no CapCut pass, both named in DELIVERY GATE item 1. He had already rejected it. Change: the hub checks the engine list (Topaz, head lock, AE grade, glow bars, CapCut pass, README zoom depths, ease-out slides) BEFORE any measurement, and a missing item = FAIL → HUB.md § HUB DELIVERY GATE.

## 2026-12-02 · Bonnie "Movie Ginny Wasn't Her Fault" hub request → v6 (lesson → change made → file)
- An official YouTube SHORT of a film scene has burned-in subtitles, and the subtitle IS the line the actor speaks: inpainting it hides the text but her lips still move under Bonnie's voice → use the official FULL SCENE upload (no subtitles, 4K AV1 available) instead → `projects/bonnie-ginny-not-her-fault/dl_v6.sh` (`7qoHfKa-3pI`, 0-110 s).
- Check a "silent" window's mouth on a 0.4 s sheet before choosing it: the first DH1 window I picked (film 20.10 s) had her lips moving, the second (42.30 s) had Harry's face filling half the band → rejected, the later part of the first shot used → `build/overlay_pick.py` SPEC comments.
- Face-size consistency across overlays: `k='auto'` sets the scale from the YuNet median face height to a fixed 580 px in the band, so a 4K source and a 1080p Iris x2 source look equally tight.
- The Christmas at the Burrow full scene (HBP) keeps Ginny small and in the dark until its last seconds: not a source for a tight overlay.

## 2026-12-01 · Bonnie "Movie Ginny Wasn't Her Fault" hub delivery gate → v5 (lesson → change made → file)
- Two captions started > 0.1 s after the voice (#3 "be seen as", #21 "much change in"): the −4-frame plan shift was a median, not per caption → moved those two boundaries 5 and 6 frames earlier (first visible 133 → 128, 890 → 884 in the CapCut layer) → `projects/bonnie-ginny-not-her-fault/captions/shift_v5.py`. Check the CapCut layer's FIRST VISIBLE frame (ink-count drop) per caption, not the plan start (it is plan + 6 frames).
- The caption pop curve depends on the caption's duration → moving one boundary re-animates both neighbours slightly; the PSNR diff shows visible change only 2.10-2.30 s and 14.70-15.02 s. A v5 re-run needs only the caption layer, the finish chunks that contain it and the export (stage A untouched).

## 2026-11-30 · Bonnie "Movie Ginny Wasn't Her Fault" Tella walkthrough (STOP 2) → v4 (lesson → change made → file)
Source: `projects/bonnie-ginny-not-her-fault/STOP2-NOTES.md` (his notes, resolved against the frames and his live timeline).
- **He marks overlay slots by dragging the face clips up to V2 in his OWN cut, and deletes the covers / placeholder labels I placed.** The live read-back (`run_window.py --readback`) is the base, the V2 face clips are the slots, and the covers he deleted stay deleted (the host-cutaway stretches he left uncovered stay: his hand is a decision). → `build/make_timeline.py` `SLOTS`; read-back saved as `stop2/readback_live_20261130_2013.tsv`.
- **"Ginny overlay from the later movies, a different scene each, letterbox format, zoomed in tight."** The engine's `overlay` kind already is the AW letterbox (band 370-1470, dimmed twin, glow bars). Tight = the crop follows her face, measured per frame (YuNet), lifted so her face centre sits at y850 and the caption line (top ~1022) falls under her mouth, not on it. → `build/overlay_pick.py`, `build/overlays/picks.json`.
- **Only two later-movie Ginny scenes were on disk (HBP Burrow Short, DH2 epilogue) and `youtube.BLOCKED` (27 Nov) was up.** Built 4 distinct SHOTS alternating HBP / DH2, did not touch the flag, asked the hub. OPEN: more scenes need a probe. → BRIEF.md "NOT built".
- **A Short-format film source carries burned-in subtitles at the TOP and the BOTTOM at different moments**; a crop cannot clear both, and shortening the window forces slow motion. → inpaint the white text (Telea, per frame, top zone y300-620 + bottom y>=1330) into a lossless window file, point the pick at it. → `build/clean_burrow.py`.
- **Subscribe CTA "after 10 seconds".** First pill 12.7 s (after the host label), second 22.1 s. On a letterboxed shot the pill goes UNDER the bar: `mid_dy` 190 (his La Toya ruling, README § 12). → `make_timeline.py` `CTA_MID`, `cta.mid_dy`.
- **"Enhance it".** Topaz Iris x2 on every face shot and on the two DH2 film windows, stabiliser OFF (the head lock owns motion) and Chronos OFF (frame count and timing untouched), A/B at full size first (natural skin, crisp eyes; background poster text becomes garbled glyphs: flagged). → `build/topaz_excerpt.py`, `build/topaz_film.py`, shots carry `hd`.
- **Camera-cut times are the FIRST FRAME of the new camera; flooring them lands one source frame early.** v2 showed 3 host frames in Bonnie's framing at 7.07 s, a "held first Bonnie frame" at 17.78 s that was really a host frame (8 frames), and 3 Bonnie frames in the host cutaway at 23.53 s. Found by the frame-to-frame stray scan, NOT by the contact sheet. → exact cut frames from `ffmpeg select=gt(scene,0.15)` on the section file, `snap_up` (ceil) at every segment start after a camera cut, `floor_src` exact, and the tracker starts at the first frame of ITS camera (`stage_a.py track_shot`). Tracks went from noisy (lock error 8-12 px) to 0.7-1.7 px. → `win/stray_scan.py`.
- **A 1072-tall source at fill-height has no vertical slack, and Bonnie's nose sits at 30 % of the frame** (house nose height is 720-820 px). → source scale = fill x 1.10, `Y_override` 720, `expose_top` 150 (mirror fill inside the 200 px UI band). → `make_timeline.py`.
- **Sync, measured not listened:** A/V lag of all 15 dialogue pieces vs the section file, +6.9 ms constant (the mix chain), corr 0.90-0.97, PASS; the old lip-sync mouth-correlation tool is inconclusive on these shots (corr 0.04-0.54, mixed signs), so it is NOT used as proof. Caption sync table: first frame 0.05-0.10 s after the forced-alignment word start (the CapCut model's 6-frame lateness), 2 flagged where the voice-energy rise disagrees by > 0.1 s. → `win/av_lag_b.py`, `captions/sync_table.py`.
- **The last 3 track entries before a source camera cut belong to the OTHER camera** (the tracker reads past the shot end): S03 / S12 slid ~50 px in their last frames (biggest LK step 47.8 px/frame). Found by `win/junction_step.py` over the whole shot, not by `face_abs.py` at a few frames. → hold the last good nose for shots flagged `camcut_after`; biggest step now 8.6 px/frame. → `build/stage_a.py` `track()`.
- **A CTA pill must not sit on the beat-5 payoff line** (README § 12: never on the payoff line); CTA 2 at 22.1 s covered "we know it wasn't you / we just wanted more of you". → moved to 19.3 s under the O4 band (`mid_dy` 190). → `make_timeline.py` `CTA_MID`.
- **Forced alignment (wav2vec2) trails the voice-energy onset by a median 0.060 s and Whisper's word start by 0.167 s (n=104)**; with the CapCut layer's 6-frame lateness, 13 of 21 rows with a clear rise had the caption 0.12-0.20 s behind the word. → the plan is shifted -4 frames AFTER `make_plan.py` (`captions/shift_plan.py`, unshifted plan kept as `captions-plan.fa.json`); still 8 of 23 rows > 0.1 s late vs the energy rise (max 0.18): reported, not hidden. Report BOTH measures, not "none exceeds 0.1 s". → `captions/sync_table.py`.
- **Ginny SPEAKS in both Burrow windows under Bonnie's voice** (lips move, no sound): the HP rule fixed on Radcliffe's HBP cover is a non-speaking range. Needs other footage (YouTube flag): flagged, not fixed.
- **faster-whisper CUDA fails under `-I` in the whisperx venv (`cublas64_12.dll`)**: run the same script on CPU int8. → `lanes/premiere/lab-notes.md` 2026-11-30.

## 2026-11-05 · La Toya Betrayed review 2: what I got wrong, and the Bolt Motivation look

**Lesson → change made → file** (his note and the measurements: `projects/latoya-betrayed/REVIEW-2.md`):
1. **I "fixed" lip sync in the wrong place.** Dr. Drew's raw file was IN SYNC; my -0.16 s slip is what he saw in v1. Correlation numbers (r ≤ 0.3) prove nothing on these sources. → Read physical events frame by frame against 5 ms audio energy: lips shut on b/p/m, wide on the vowel, teeth on "th". Use several words, and a second source as the control. Voiced b/m read about -100 ms against the energy rise even in sync; only p is clean. `win/slip_probe.py` measures the slip actually baked into a render. Verify on the OUTPUT before claiming a sync fix.
2. **The "clay face" is Topaz smearing across a source cut.** A broadcast cut has 1 blended frame; a temporal model spreads it over 2-3 frames and double-exposes two faces. → Upscale each clean run between cuts separately, and fill the blended slot with the last clean frame of the outgoing run. Scan for them first: a frame that equals prev + next mixed, with a big prev-next difference.
3. **"No clean photo exists" was a thin search, and it cost him a freeze frame.** Google Images showed clean press photos at once; clicking a tile gives the original URL: Parade 1920×1592, NY Daily News 1200×924, i.redd.it 1102×727. → Open the panel and read `naturalWidth` before saying none exist. A frozen video frame is the last resort, and it gets said out loud.
4. **A voice-over can carry the b-roll's own sound inside the broadcast mix** (Barbara's question over La Toya's Tel Aviv press conference). → Measure the floor in the pauses: -35 dB here vs -60 dB elsewhere. DeepFilterNet took the pauses to -52..-67 dB with the voice level and words intact: `uv run --python 3.10 --with deepfilternet --with torch==2.2.2 --with torchaudio==2.2.2 --with "numpy<2" --with soundfile`.
5. **The twin only fills the screen if k ≥ max(cy/(cy-b0), (1920-cy)/(b1-cy)).** A short band with the default 1.98 leaves black. QA: no black rows on any shot.
6. **His bars and captions:** one band for the whole video, [370,1470] here, with the nose ON the caption line (y1061), and the zoom pivot at caption height so it stays there.
7. **Bolt Motivation is his reference for upscale + grade** (`research/bolt-motivation-look.md`). Real skin texture, sharp eyes, deep blacks, no orange. Our AE grade measured skin hue 29.7, sat .61, mids 117/88/51 against his hue 16-24, sat .44, mids ~105/95/90. → `build/bolt_look.py` + Iris x2 at his preset numbers with `blend=0.2`, on trial on La Toya v2. Don't chase his skin level (Y 118) on a dark-skinned subject: it turns her grey-beige. Only the orange comes out.
8. **A held frame must keep the OUTGOING shot's framing.** Holding the blended slot wasn't enough: the slot fell inside the next shot's setup, so a held La Toya frame showed in Barbara's framing for 2 frames, a pop. → End the outgoing shot on the first clean frame of the new one; check every frame around the cut on the file. `projects/latoya-betrayed/build/make_timeline.py`, `win/v2_checks.py`.
9. **In bolt mode, grade the placed layer BEFORE the letterbox.** The S-curve crushes a twin already dimmed: "filled" still read black. With the grade first, opacity 0.55 overshot (giant blurred lips), so 0.33 on faces + `twin_blur` 30. Gate per shot against the previous version on both bands, not by an absolute number. `finish.py frame()`.
10. **To lift a dark twin, move its centre, not its scale.** A bigger `twin_scale` narrows x as well, onto whatever dark thing is in the middle. `twin_cy` (with k 2.6-3.5) samples the bright part of the picture and stays inside the band. O8 stayed uneven: its photo is dark at the top. `finish.py letterbox()`.
11. **No grain = half the bitrate.** Without the grain, x264 CRF 12 fell from 32 to 10.9 Mb/s and failed the ≥ 20 Mb/s spec; CRF 5 gives 30.2. Any Short on this look needs it. `build/export_cta.py`.
12. **§ 12's prompt position assumes a band that ends high.** At band bottom y1470, the bar grows to about y1565 at each shot's end and the 76 px pill has about 70 px above y1620. On La Toya: under the bar, 4 frames of contact, cursor dips below y1620. **His ruling, 2026-11-05: "Keep it under the bar"**, over moving it up onto her chin. → README § 12.
14. **"Stretch this overlay till the yes" meant no face at all, and I kept half a second of her.** He said it twice, the second time angry: "I don't want her face here for like half a second. It just disturbs the viewer." → On a one-word answer under an overlay, stay on the overlay through the word into the next transition; never cut to the speaker for a beat. If a note reads two ways, take the one that removes the thing.
15. **A press-conference clip can hide a camera flash.** Extending Tel Aviv brought in a one-frame bleached flash (mean 92 vs 49 next door), with two motion spikes of 44 against a median of 5. It looks like a cut in the numbers: look at the frames. A weaker one sat earlier in the clip (frame 19, only a +3 brightness bump, a blue-white patch on her skin), and it was already in v2 unnoticed by me; the builder caught it on the sheet. A blue-minus-red shift against the two neighbouring frames finds both (+15 and +37 against a median of 0.2). Replaced each with the clean frame before it. Scan any clip that comes from a press event, even for frames already used.
13. **Test an overlay PNG on PNG.** My first prompt test showed no pill on 3 of 4 tiles: a seek between frames starts the overlay just after t=0 and `overlay -frames:v 1` outputs the base untouched. Extract the frame by `select=eq(n,N)` first. The advisor caught it, after I had already called it passed.

## 2026-11-06 · Ronaldo Retires: his Tella 1 on the raw cut, then the code build

**Lesson → change made → file:**
1. **A news package's own b-roll is not an overlay.** I kept Sky's training shots under the anchor because they were "Ronaldo's face": "I don't want just random footage of him". On a legend, every overlay is a core memory fans already carry, high quality, and it follows the exact sentence ("trace his voice and see which games"). He doesn't follow football, so Opus does the research and picks.
   - → memory `feedback-aw-overlays-recognisable-crisp`, `projects/ronaldo-retires/BRIEF.md` § OVERLAY PICKS.
2. **"Download them yourself" = one plain yt-dlp, even when a brief says BLOCKED.** It worked. After about 30 requests spaced 60 s apart (13 searches + 17 pulls) it bot-blocked; the flag + one probe after an hour cleared it. `-S res,vcodec:h264` picks the best real stream; `m3u8` "higher" formats are the same stream with a padded estimate (1.5 Mb/s both). → memory `feedback-youtube-sourcing`.
3. **Measure a source's aspect; "the face looks off" can be a stretched upload.** Eye distance / eye-to-chin is 0.50-0.54 on every honest frontal source and 0.62 on the Royal Anthem upload (1.19× too wide). → `projects/ronaldo-retires/win/face_aspect.py`. Run it on any fan upload with a close face.
4. **Fan uploads can carry a warped "sad face" edit.** Fotbolera bends his mouth into a frown on most close shots (a seam across the chin at full size). Thumbnails hide it. A fake expression on a real person is out. Look at every close-up at full size.
5. **Sheet labels from `fps=1/step` run step/2 early.** A pick from a coarse sheet can land on a different shot. Confirm every pick with a real `-ss` frame.
6. **The stills gate at the played crop caught what thumbnails didn't:** his son beside the Ballon d'Or (187.8), a head drifting out of a square crop for half a second, a sliver of score bug, baked black bars. Render one frame per slot as it plays, first and last, before spending credits.
7. **Move the letterbox, not the face (his 2026-10-28 rule, applied):** for a close face in a band, band [200,1300] put the caption on the chin; scaling the face 1.5× to clear the lips only made it soft. A very close 3/4 face keeps the caption on the nose.
8. **Cyan + purple on a 0.9 s shot still reads:** Gaussian decays fast and the dip is 0.37 s dark. Step at 10 fps before calling it a defect; a one-per-second sheet makes dips look like long blacks.
9. **beIN and other packages stick a one-frame white flash on their shot starts.** Mean-luminance per frame finds them (224 against 84). Keep spans inside.
10. **The Piers clip holds his father on camera (Norwegian TV 2004, 111-157 s).** Check long interviews for the real person before hunting a photo.
11. **AP photos via a news site's resizer:** the page's `width=1600` URL gives a clean original-framed image with plain curl; Higgsfield's 4K image upscale failed on it (no charge).
12. **`page-record.mjs` needs `CHROME_PATH` = the hyperframes headless shell here** (the installed Chrome produced nothing), and `--virtual-time-budget` screenshots come out blank. A real page through the grade goes grey: bypass the grade on that shot.
13. **Parsing the session transcript for Higgsfield's upload URLs saves about 15 KB of pasted tokens per batch.** `projects/ronaldo-retires` scratch `hf_put.py` pattern: dedupe by media_id.
14. **OPEN, record his answers:** a childhood photo for "a boy in Madeira" (brief bans it; Funchal used); the 3-frame caption smear at some changes is the normal CapCut pass but reads garbled on a stepped frame.

## 2026-11-05 · Owen Hart Wife review 1: "your overlay choice is absolutely horrendous"

**Lesson → change made → file:**
1. **An overlay must be crisp and readable at a glance. The right night is a bonus.** v1 chose factual footage from that night (Jarrett, a masked Blue Blazer, the back of Austin's head, a paparazzi-style photo) and nobody could read it. v2: Undertaker stunned, Heyman jaw-dropped, a smiling portrait. He had said it himself: "cleverly use some other overlay".
   - → memory `feedback-aw-overlays-recognisable-crisp`, `projects/owen-hart-wife/BRIEF.md` § TELLA 2.
2. **WWE footage: wwe.com/videos pages serve official clips up to 1080p with plain curl.** The file sits at `cdn5.wwe.com/wwe/<year>/<name>/<name>_1920x1080.mp4`, with no YouTube involved. Look for a brand's own site when YouTube is blocked.
   - → `projects/owen-hart-wife/win/wwe_clip.py`, `win/clip_sheet.py`, `win/harvest_images.py`.
3. **Higgsfield's image upscale rescues a single SD frame.** A 640x480 broadcast card came back crisp with perfect lettering (2 credits). For a static shot, upscale the frame, not the clip.
4. **"Jittery" can be in the source: count duplicate frames at intake.** DSOTR had 33 of 118 (every other source about 0). Fix: `tvai_fi chr-2 rdt=0.01` before the upscale. Measure on the source: a zoom hides duplicates on the final.
5. **Whisper word times are not caption times.** When WhisperX crashed on the raw cut, its faster-whisper fallback fed the captions, and 70 of 74 ran early, by up to 34 frames at 60 fps. Captions must come from wav2vec2 forced alignment: if WhisperX dies, align separately.
   - → `projects/owen-hart-wife/captions/falign.py`.
6. **The white line goes on the picture's edge, and a letterbox never shows black.** Crop a clip's own border away. A short band needs its twin scaled to fill the frame (1920 / band height); if the lower half of the shot is dark, `twin_mirror` + `twin_gain` keep it from reading as black.
   - → `projects/owen-hart-wife/build/finish.py letterbox()`.
7. **With the table zoom the band's bottom line travels up to +25 %.** A label must clear its whole path (`962 + (band_bottom - 962) / 0.8`), or sit inside the band. This corrects the Owen build's item 4 below ("y0 = band bottom"), which only held for the sine ease.
8. **Opus decisions + a Sonnet build with stills gates worked (his instruction).** The gates caught a red, too-tight Undertaker, the VICE bug and label collisions before any full render. Judge the gate frames at a size that shows them.

## 2026-11-04 · Owen Hart Wife build (Harry's kit, his re-cut as the spec): kit gotchas

**Lesson → change made → file:**
1. **`zoom_layers.json` is not written by `make_timeline.py`.** Run `finish.py centers` after every timeline change that
   touches zooms. Without it the finish crashes; with a stale one it renders the old zooms without a word.
   - → `projects/owen-hart-wife/RUN.md` § Re-run recipe.
2. **`track.raw.json` is a cache.** After any framing change in SOURCES (scale, `content_x/y`, a new Topaz excerpt), delete
   it and re-run `stage_a.py track` + `smooth_track.py`. Otherwise Stage A frames the old way.
3. **A post-grade saturation key does not fix orange skin.** TSN 1999 (Vince) measured sat 0.84 / R/G 2.07 under his grade
   with the 0.82 key. Levelling before the grade (`sat_level {'O': 0.72}`) gave 0.72 / 1.75, the same range as Harry's
   finals. This confirms 2026-10-21: run `build/skin_png.py` on the finish stills of EVERY source before the full render.
   - → `projects/owen-hart-wife/build/make_timeline.py`.
4. **A label on a letterboxed shot starts AT the band's bottom edge** (`y0` = band bottom: JR 1262, GMA 1438). Inside the
   band, the label's rule lands on the band's glow line and the name sits on the picture.
5. **The one-pass finish can die of a MemoryError when the PC is near its commit limit** (120 of 127.7 GB with his
   Premiere, PProHeadless and AME open; died at frame 300). The finish needs no audio (`export_cta.py` takes `mix.wav`),
   so render it in 500-frame chunks with a retry, then concat `-c copy`.
   - → `projects/owen-hart-wife/build/render_chunks.sh`. Copy it into the next kit. It waits for memory BEFORE it takes
     the GPU lock, so it never holds the lock idle.
   - **Stopping a background `bash script.sh | grep` (TaskStop) on Windows can leave the inner bash ALIVE.** Here the
     orphan went on rendering without the lock while another session held it, and its `trap 'rm -rf $L' EXIT` would have
     deleted THAT session's lock. After every stop, list the processes (`Win32_Process` CommandLine). Kill the tree with
     `taskkill /F /T /PID <bash>` (a hard kill skips the trap), and only then touch the lock or the chunk files.
   - **A "DONE" grep on a render log is not proof.** With stdout and stderr in one file, the readers' broken-pipe lines
     interleave into "DONE", so a good chunk was judged failed and deleted. Done = `ffprobe -count_packets` equals the
     chunk's frame count; stderr goes to its own file.
6. **BRIEF.md carries two tables keyed by the same slot times** (his § TELLA table and our § OVERLAY PICKS). Edit them
   by section, never by row prefix. A prefix patch overwrote three of his rows once; they were restored word for word.
7. **A Tella slot with no footage anywhere** ("none of the producers": nobody is on camera that night) plays his own clip
   under it, here Vince, and the report says so. A substitute that fails the frame check (the stunned crowd had children)
   is dropped, not softened.
8. **OPEN QUESTION (not ruled on): crowd fans of unclear age behind a desk shot he picked** (JR's announce desk). The
   brief's rule 5 opens "No minors on frame". His Tella chose this shot, and it is the only on-air JR footage. So it was
   flagged in the report with a one-line fix (blur the crowd), not blurred unasked. Record his answer here.
9. **`smooth_track.py`'s "jump into another setup" hold (|y - median| > 60) is in SOURCE px.** On a Topaz x2 excerpt it
   caught real head motion: Martha's nods and Bret's sway were held and cascaded. Martha's static anchor landed 56 px off
   (her right eye at the frame edge), and the span test never saw the travel, so no slow follow fired. Scale it with the
   excerpt (200 at x2). Then S02, S13 and S14 became slow follows and every other shot stayed the same.
   - → `projects/owen-hart-wife/build/smooth_track.py`. Check every static anchor against the YuNet nose on the source
     (proof/stageA_faces.jpg), not only the shot sheet.
10. **A face turned 3/4 is held by the face, not the nose:** `X_pos {'D0': 480}`. This is the Patrick rule; Martha's nose
    sat 45-140 px left of her eye midpoint.
11. **Ported his Harry reviews 2 + 3 the same evening:** one zoom per SHOT CHANGE (review 3: a same-camera jump-cut run is
    ONE layer, a new one only on a change of person / camera / overlay; review 2's restart-on-every-cut was overruled
    within the hour, so a render was killed twice: wait for the review to settle before a full render), README § 3's
    table plus `long_curve` above 2.5 s, and a hold on an overlay that already moves
    (`win/his_zoom.py`: Austin walking away, -55 % in 0.9 s). `win/zoom_paper.py` PASS before the render. PRE sharpen:
    0.25 + grain on the Higgsfield overlays and AP stills (gamma 0.85 on the video overlays only; the hook's dark arena is
    its vignette), 0.5 on every Topaz face setup. The Iris x2 faces lose the same dark ringing as the Proteus ones
    (`proof/cmp_faces1/2.jpg`).
12. **OBSERVATION, not his rule yet: his own mid CTA pills sit on letterbox overlays** (Harry 21 s + 35 s: the ambulance,
    the handshakes). His written rule (README § 12) is only: out of the hook, off labels, off the payoff line. Owen's
    planned 20.80 put the pill on Bret's nose during "my dead brother", so it moved to 23.70 (over the Jarrett letterbox;
    its SUBSCRIBED tail still crosses ~0.5 s onto Bret) and the move was put to him. Record his verdict here.
    - → `projects/owen-hart-wife/build/make_timeline.py` cta, `proof/harry_cta_ref.jpg`.

## 2026-11-04 · La Toya Betrayed build: his review edits his sequence, and letterbox bands are set per source
- **His Tella came with a RE-CUT of our raw sequence.** He moved clips up to V2 to mark overlay slots, zoomed shots out to
  test the letterbox, and cut two lines and extended the end. → Read the live sequence BEFORE resolving any note
  (`readback.js` → diff against our `v1/readback.tsv`), and drive the build from HIS read-back (`premiere/his1/readback.tsv`),
  never from our plan. File: `projects/latoya-betrayed/REVIEW-1.md`.
- **(WRONG, corrected 2026-11-05: the raw file was in sync, this slip caused his next note.)** "This is very unsynced" was a source offset. Dr. Drew's YouTube copy has its picture ~0.16 s AHEAD of its audio:
  at the bilabials ("more", "about") the lips close 4 frames early. MediaPipe xcorr was too weak to call it (r ≤ 0.14).
  → Slip that source's picture in the build (`make_timeline.SLIP`); never move his audio. Check every talking source this way.
- **Letterbox + head tracking, with burned-in text:**
  - Give each source its own band: CL [262, 1350] (the churchoflatoya.com watermark sits under her chin), DD [262, 1500]
    (HLN supers), TT [262, 1662].
  - Fit ONE face height per setup (`build/fit_y.py`) so the head stays steady across jump cuts AND the bad rows always
    land below the band.
  - The 198 % twin can't show them either: it samples only rows inside the band.
- **Higgsfield Topaz `aspect_ratio: auto` snaps to a standard shape** (552×534 → 1:1, 640×534 → 4:3: an 11 % stretch).
  Resize every result back to the input's own aspect, and crop burned-in text BEFORE upload: the 1980s clip still had
  the watermark, and the 2005 crop still had the HLN bar.
- **A CTA pill at y1392 sits ON a short band's glow bar once the push-in grows the band.** Check the CTA frames, and move
  the pill with `cta.mid_dy` in `export_cta.py`; here it went 100 px down, onto the black.

## 2026-11-04 · La Toya Betrayed raw cut: the brief's "real photos" were already inside its own sources
- **Look in the broadcast before searching the web.** 20/20 2009 itself shows the 1990s Jack Gordon + La Toya photo
  (TT 15.9-19.99, 720p, clean). Dr. Drew 2012 shows its own 2005 footage of La Toya arm in arm with Michael (DD 417-420.75).
  His drives had adult Michael in 1993: the Grammy Legend Award (24 Feb 1993, restored 1440×1080) and the Oprah interview
  (10 Feb 1993, 4K AI upscale). Google Images for "La Toya + Jack Gordon" returned only watermarked Alamy/Getty stock
  (never strip a watermark). → Make a sheet of the source's B-roll first (`win/sheet.py KEY t0 t1 step out.jpg`); web
  stills only for what isn't there. File: `projects/latoya-betrayed/premiere/make_beats.py`.
- **A side-by-side two-person photo can't hold both faces in a full-bleed 9:16 crop.** The crop is 0.32 of a 16:9 width and
  0.42 of a 4:3 width, and the brief banned letterbox and blurred fill. → Pick a frame whose faces sit inside that width (the
  arm-in-arm walk, faces 0.36/0.56), or plan a pan for the build. The raw cut frames the named person (Gordon). File:
  `framing.json`.
- **A reaction shot shorter than the line it must cover** (her 1.2 s stare vs Barbara's 2.6 s question + "Yes"): render it
  slowed as a picture-only cover file (`setpts`, 30 fps, silent audio). Stop BEFORE the source's own dissolve: v1 kept 4
  ghost frames at the overlay edge. Give every re-render a new name, because Premiere has imported the old one. File:
  `seq_src/TT_react_slow2.mov`.
- **The ABC 20/20 capture's real picture is 536×404 inside 720×480** (cropdetect). Set `border` [38, 92], or the crop shows
  black. The burned-in watermark sits on her chin, so the raw cut shows it; the build crops above it.
- **Low RAM** (another job's ffmpeg held 3 GB; 1.4 GB free): faster-whisper large-v3 on CPU died with `mkl_malloc`. →
  `FW_MODEL=medium.en` / `small.en` (env, now in the job's win/*.py) for edge snips. The edges are set by level view anyway.
- **A cut point that is right per the ASR timestamps can still be wrong.** Barbara's "Michael" runs straight into "of", and
  the ASR put "of" from 25.18. Re-ASR to 25.20 and 25.233 heard "…accused Michael." with no "of"; to 25.32 it heard
  "Michael of". The 2-frame crossfade margin was proven the same way, from 26.40 for "Yes".

## 2026-11-04 · La Toya Betrayed: a locked brief can be re-locked under you
- His brief file (`X:\Claude Projects\Abundance Wisdom\<NAME>-EDITOR.md`) was re-locked as **v2** five hours after the first copy.
  It came out of a source-quality pass: Jensen! 2008 exists online only at 240p, so 3 of its 6 beats moved to another
  interview. The job's BRIEF.md was still v1, and the sources asked for were the dropped ones.
- → **`cmp` BRIEF.md against his file before intake, before the raw cut and before the build.** On a change: copy the new
  one over BRIEF.md, keep the old one as `BRIEF-v1.md` (history only, never cut from it), and resend only what changed.
  File: `projects/latoya-betrayed/RUN.md`.
- → "Highest quality?" can't be checked from this PC (YouTube is blocked, and `yt-dlp -F` is a bypass) **[SUPERSEDED 2026-11-06, his "download them yourself": one plain yt-dlp request is allowed; a block is not permanent. Still never cookies, proxies or client switching; stop on a bot check.]**. The source audit
  is his brief's job. Ours is to ffprobe each download at intake against the resolution the brief says it should be.


## 2026-11-04 · Owen Hart Wife (first WWE Short): his house rules beat a locked brief's specs

**Lesson → change made → file:**
1. **(SUPERSEDED the same day: the end screen is OFF on every Short since his Harry Diana review, README § 12. Owen ends on
   its hard cut.)** **The end screen goes on even when the brief says "hard cut, no end card".** His answer: "do add the call to action at
   the end". The brief's hard cut stays, and it cuts on the last word straight into the end screen's black. The runtime
   limit and "someone is always speaking" count up to the last word only.
   - → README § 12 (end screen row), `projects/owen-hart-wife/RUN.md` § Decisions.
2. **A brief's music cue is still skipped** (pulse and piano asked for, "don't add any music"). This confirms the 2026-10-27 rule.
3. **The house caption look beats a brief's caption spec** (word-by-word at 62–68 % height): max 3 words, one base under
   the lips, labels low. He said yes to the house look.
4. **The Higgsfield upscale was approved for the main 1999 footage too, not only overlays.** Quote it first, and measure
   the real rate on one test clip (5 credits / 2.7 s came from a single job).
   - → `projects/owen-hart-wife/RUN.md` § Cost quote.
5. **When the brief labels almost every beat, the mid pill has few homes.** The pill shares the label band (y 1392). On
   Owen Hart only B4 (after its label) and B6 were free. Map the label holds before promising pill times.
6. **Where the brief's picture doesn't exist, he wants "a painful overlay that just fits the moment",** not a clever
   crop. He turned down an eyes-only crop of Martha's 2020 face.
   - Used: Martha at his funeral, Owen with his arms raised, his #1 jersey dissolving into a hug, and Owen smiling in the
     ring. Adults only, picked line by line.
   - → `projects/owen-hart-wife/premiere/make_beats.py` COVERS.

## 2026-11-04 · Owen Hart Wife raw cut: a quiet run is not a word boundary

**Lesson → change made → file:**
1. **At five of 27 cut points, the speech after a measured pause began with the PREVIOUS word, not the brief's first
   word.**
   - The cases: "that they wheeled", "that I loved him", "But there will be", "performers, it is ingrained", "you know,
     I did voice". A sixth out-point cut "safe" off.
   - The re-ASR of the planned A1 caught all six; the level strips alone did not. Harry Diana taught the same lesson on
     one edge (2026-11-02). It now runs on every edge.
   - Fix: re-ASR from the candidate in-point itself (`win/snip.py KEY:in:out`), and pick the first grid point where the
     first word heard is the brief's.
   - Gate: before Premiere, assemble the A1 from `edl.json` and re-ASR it per beat (`projects/owen-hart-wife/win/asr_plan.py`).
   - → `projects/owen-hart-wife/premiere/make_beats.py` comments, RUN.md § Re-run recipe.
2. **WhisperX died twice on this job**: on CUDA while another job held 5–7 GB of the 8 GB GPU, then a segfault on the CPU.
   - faster-whisper large-v3 word timestamps fill the same `words.json` schema; every edge gets measured anyway.
   - → `projects/owen-hart-wife/win/transcribe_fw.py`.
3. **On a 30 fps source, eff()'s 4-decimal rounding can land just ABOVE a grid point**, and resolve_beats then jumps a
   whole frame (19.76667 → 19.7667 → 19.8001).
   - Harry's sources were 29.97/25 fps, so it never showed. Fixed by re-checking the rounded value.
   - → `projects/owen-hart-wife/premiere/make_beats.py` eff(). Copy that version into the next job.
4. **News packages dissolve between archive shots (~0.5–1 s).** An overlay that starts or ends inside a dissolve shows a
   ghost frame at the hard cut.
   - Frame-step the clean range of every overlay shot.
   - Where the clean ranges are too short, run one continuous cover through the source's own dissolve instead.
   - Also check the gap between two covers frame by frame (the sim caught a one-frame family-photo-with-a-baby flash).
5. **Sequence 30.00 fps and a 29.97 source: a piece can still be held one frame early** (B5 "no one": 133.3667 vs
   133.4000).
   - `verify_eff.py` flags it. Judge it by re-ASR: here harmless.

## 2026-11-03 · subscribe CTA review 1: glow it, and research before a concept

**Lesson → change made → file:**
1. **A graphic without his glow reads as "slapped on".** He liked the mid pill's size and subtlety. It needed the channel's
   glow: his Red Shade Deep Glow as a soft hue, a flare on the click, and the hue dying into SUBSCRIBED.
   - → `cta/cta.py` Button halos + `red_glow()`.
2. **A text card is not a concept.** The first end screen (glow bars, headline, pill) he "didn't like at all". Research
   first, then build ONE scene with phases, a visual that is not type, and a camera move.
   - Road to 1M: his gold plaque, the count to 1,000,000, and the subscribe feeding the plaque.
   - → `cta/cta.py` `end_frame()`, README § 12.

## 2026-11-03 · subscribe CTA on every AW Short (his ask, 540K → 1M)

**Lesson → change made → file:**
1. **Every AW Short now carries the subscribe CTA: two subtle mid prompts in a ~40 s Short and a subscribe end screen.**
   He wants them in the channel's own look, never a stock YouTube sticker.
   - Built in his look: Gretaros, the caption glow stack, the glow bars, Red Shade, caption gold, the label motion.
   - Mid: 2.8 s red SUBSCRIBE pill in the label band (y 1392), tapped by a cursor, turns into SUBSCRIBED.
   - End: 3.5 s black screen with WANT MORE STORIES / LIKE THIS?, the pill, and ABUNDANCE WISDOM.
   - First preview: Conrad + 2 mids + end (`E:\Shorts\Abudance Wisdom Shorts Exports\CTA\AW subscribe CTA preview (Conrad).mp4`).
     It waits on his OK; Harry Diana is the first Short to ship with it.
   - → README § 12, `cta/cta.py`, SESSION-START ground rules.

## 2026-11-03 · Paris Shock Therapy review 1: "serious Higgsfield upscale" on sourced overlays

**Lesson → change made → file:**
1. **Sourced overlays get a Higgsfield upscale BEFORE they go in. This is his ask, not an option to offer.**
   - Stills: `upscale_image` bytedance 4K (2 credits flat), then lanczos down to the PLAYED size, so the finish never
     minifies by 3×.
   - Clips: `upscale_video` Topaz 2160p (5 credits for 2.7 s) on the exact 9:16 crop that plays. Upload a short excerpt
     with handles, not the whole source.
   - → `build/make_timeline.py` S3 / S6.
2. **An upscale doesn't save a hot source from his grade.** The sunlit paparazzi clip still blew out and went crunchy
   under his PRE sharpen bands. A pre-grade gain 0.66 / gamma 1.08 / pre_blur 1.0 on that shot fixed it (Patrick's AMN09
   was 0.62 / 1.1).
   - Check every bright overlay in a finished still before the full render.
   - → timeline `gain_level` / `gamma_level` / `pre_blur`, keyed by shot id.

## 2026-11-02 · Paris Shock Therapy code build (projects/paris-shock-therapy)

**Lesson → change made → file:**

1. **A source whose audio is late gets its PICTURE slipped in Stage A, never at render time.**
   - The slip goes into each shot's `s0` before `stage_a.py track`, so the nose track and the shown frames agree.
   - ET's On Purpose package: picture 6 frames earlier; ET's lag was +7 frames, now +1.2 / −0.2.
   - Measure on LONG spans (5–7 s). 2.5 s spans give false peaks.
   - → `build/make_timeline.py` SLIP; `win/lipsync_mesh_v.py` measures a vertical file.
2. **The slip exposes the source's own cuts.** Hold the first (or last) clean frame as a `freeze` shot, landed under the
   creator's flash on that cut.
   - Head holds start ≥ 0.3 source frame into the clean shot. Tail holds stop a full frame early, because `interp_frame`
     returns the PRE-cut frame when it detects a cut.
   - → `build/make_timeline.py`.
3. **A read-back of his re-cut:** the dump's out column runs 5–6 frames long. Source span = in + (t1 − t0); the last
   piece then ends on ET's own cut. → `build/make_timeline.py`.
4. **Head lock on a fast-moving face jitters.** Where lock error > 3 source px, smooth the anchor path (Gaussian, sigma 3
   frames): a follow, not a lock.
   - Red Table Talk read 3.5–11.7 px; On Purpose 0.9–2.5.
   - → `build/track.json` post-pass (`track.raw.json` kept).
5. **Skin:** On Purpose 2026 reads R/G 1.86–1.91 under his grade.
   - sat_level 0.72 brings it to 1.62–1.64; Jay 1.74 → 0.85; RTT 1.73–1.75 → 0.85.
   - → timeline `sat_level`.
6. **Overlay windows:**
   - Frame-diff scan every window for hidden cuts: PNC 2–3 s shots, X17 flashes.
   - Find burned-in subtitle rows by bright-pixel rows.
   - The Stage A sheet shows the UNMASKED layer, so subtitles outside the band look present but are masked in the
     finish.
   - → BRIEF § OVERLAYS PICKED.


## 2026-11-02 — Paris "Shock Therapy" raw cut (`projects/paris-shock-therapy`, ABW10, 30 fps)

- **"It's a bit unsynced" was real: ET's On Purpose package carries its audio ~0.20 s LATE** against the lips (his Tella,
  said twice). Two mouth measures agreed (+229 ms raw, vs a +30…65 ms natural lead on RTT), and a bilabial strip
  confirmed it ("sharp pain": lips open 0.21 s before the vowel). News packages re-cut podcasts and can slip sync, so
  measure every talking source before the build (`projects/paris-shock-therapy/win/lipsync_mesh.py`, MediaPipe 0.10.14).
- **His transitions come spoken, not labelled:** "this will be purple / dark green / cyan fading into this" while a clip
  is selected = that type at the SELECTED clip's out. Pin each one by the program-monitor timecode and the outlined clip
  (`win/tl_sheet.py`).

- **An ellipsis in a brief's quote is not always a cut.** Beat 5's "…" hides no words; beat 4's hid a whole sentence
  whose two splice points ran through unbroken speech (one under ET's music). Test both joins by level and re-ASR
  before cutting. When neither is clean, keep the exact words and offer the short version; the brief's runtime then
  landed (47.5 s vs ~47).
- **ET packages hide unusable picture under the quoted lines:** Willow reaction shots, undated Instagram photos, album
  art, lower-thirds. Sheet every shot under every range BEFORE sequencing, and cover with unused shots of the same
  show, looking down where possible.
- **A brief's "if it isn't clean" fallback can be about the head, not the hard words:** here "kill myself every day"
  was clear, but "…a lot of pressure" was fused to the "and" before it. The fallback start was the clean one.

## 2026-10-31 — labels at the bottom, every time (MJ Outthink Them v2 review)

- **Label motion graphics go at the BOTTOM, never the top** ("I told you… Nobody looks at the top"). MJ Outthink, Patrick
  and Kane shipped their cards at y0 230 because their editor briefs say "small, top third"; Conrad's sat at 1262 and was
  right. The rule now lives in README § 8 and beats the brief. → change: MJ Outthink labels moved to the low band (v3).

## 2026-10-14 — MJ "Son told Tyson" raw cut (`projects/mj-skin-son-tyson`, ABW8 Sequence 53)

- **A podcast with a burned-in ad banner** (Hotboxin': TYSONPRO.COM across the bottom 232 px): scale so the 9:16 frame ends
  on the banner's top and lift the Motion y (226.5 %, y 0.637); `plan_placement.py`'s `border` is symmetric (it would crop
  the top too), so the job carries a `fix_placement.py` post-pass.
- **"Stop dead after X" is tested from both sides:** when the next word follows within 20 ms, transcribe what FOLLOWS each
  candidate cut (from 432.81 Whisper heard "He was changing…", from 432.97 only "…changing"): that, not the RMS dip, places
  the boundary.
- **A file name is not the episode:** the bin's "Prince Jackson Opens Up…" was another interview; check by its words before
  building on it.
- **A brief's runtime is an estimate:** the locked words of this one run 38 s against a 50–55 s target; report it, never pad.

## 2026-10-13 — CBum "Born With It" raw cut (`projects/cbum-born-with-it`, ABW8 Sequence 52)

- **A cut sheet written from YouTube auto-captions carries their mishears:** the "name after 'the doctor'" ("Larry") is the
  word "literally"; one of beat 8's two "f-words" is "shit". Every word is settled from the bin copy's audio, and the
  differences go back to Affan (the sheet asks for that in B9).
- **No sequence handed over → clone an EMPTY one of his** (Sequence 48: 1080×1920, 60 fps, v3/a4), name it the next free
  number (Sequence 52), new bin named after the job; never lay into his own empty Sequence 48/49 (they may be reserved).
- **A source's OWN inserts sit inside kept lines** (CBum's shin-press clip under "woke up the next day", his burned-in
  "WARNING PICTURE IS NASTAY..." under "by the time I got home"): kept as his footage, flagged, never silently covered.
- **WhisperX can park a word a second early across a crying pause** ("I" at 620.37, spoken 621.50, before a camera cut):
  measure the onset with 20 ms RMS before trusting a start that lands next to a cut.
- **"Do the captions AND the colouring, some layered"** (Sequence 52): Premiere still cannot colour words by script, so
  the coloured, stacked layer is RENDERED as his caption export (the file he takes to CapCut) with the code-trial engine
  (`projects/cbum-born-with-it/captions/render_caps.py`): captions.txt `+` = a stacked second line (+65 px, the caption
  above holds to the pair's end). His caption base moved: line-1 cap top y1022 on ronnie.mov (Seq 46) vs 1031.75 on
  peace.mov (Seq 28); measure the latest export before each render.
- **Sheet runtimes are estimates:** "68 s with everything" came to 57.95 s after the measured tighten, so neither of its
  runtime cuts was needed.

## 2026-10-12 — letterbox look on comp 65 (Ronnie Coleman, `projects/ronnie-coleman-truths/letterbox`)

- **His current letterbox build (comp 60, 4 instances) differs from README § 5's older one:** the line precomp is
  `White Solid 1 Comp 1` (white solid Scale [100, 1] at y1497 inside a 2.92 s 1080×1920 comp), each bar layer at
  **Scale [202, 100], Position x 1086**, so line y = layer y + 537; bars sit **above** the grade adjustment layers
  and below the zooms; twins at 184–256 % (2–22 % past the fill scale) and **33–63 %** opacity (median 47); masks hand
  drawn, x bleeding 56–92 px past each side, edges on the band or up to 12 px inside. → PLAYBOOK § the letterbox pass.
- **Copy his bar with `layer.copyToComp(comp)`** instead of rebuilding Deep Glow: every plugin setting comes across.
  Find the new layer by `layer.id` (not "index 1").
- **ExtendScript: property objects held across `layer.duplicate()` / `moveAfter` go stale** ("invalid numeric result"
  on read-back). Re-fetch the mask by name before reading it back.
- **His caption layer travels from short to short** (comps 47 and 60 carry the SAME Turbulent Displace Evolution keys:
  0 → 9197.8 at 50.967 s → 6139 at 52.517 s). On a short past ~51 s that is a fast backwards wiggle, then none. Build a
  new caption layer by copying his (`copyToComp` + `replaceSource`, `projects/ronnie-coleman-truths/captions/capcut/
  place_caption65.jsx`) and flag the Evolution keys whenever the short runs past 50.97 s.
- **Fuchsia (13) relabels a block for this pass, which is NOT a transition colour:** run the letterbox pass after the
  transition pass has read the labels, and never re-run transitions over a fuchsia block unasked.

## 2026-10-11 — the caption wiggle is BROAD and SLOW (his review of the code-rendered short)

- **"Captions have way too much wiggle"**: his Turbulent Displace (Amount 4, Size 100, Complexity 1, Evolution ~180°/s)
  measured on his export moves whole words together: ~2 px rms, correlated over ~100–150 px (letters 30 px apart move
  as one), changing over ~0.4 s. A fine noise field of the same strength reads as jitter. Any code rebuild of his
  caption chain uses the measured field (`projects/aw-code-trial-parents/render/aw_render.py` `turbulence`).

## 2026-10-10 — head lock comps 55–59 + captions Sequence 40 (`projects/nutcase-shark-tank`, Shark Tank / Nutcase)

- **A speaker who laughs his way OUT of the frame must not be chased.** The tracker keeps finding the face at the edge,
  and the lock then swings the frame 500–800 px (most of it Motion Tile mirror). Lock until the unlocked nose passes
  the crop edge, then HOLD the last anchor (`track.json` `held_from`; raw kept in `track_raw.json`). Comp 56 L2 from
  frame 118, comp 59 L4 from frame 100. Earlier jobs topped out at ~300 px x / ~160 px y; flag anything beyond.
- **`headlock_proof.py jsx` wrote nothing with a relative output path** (AE resolves it against its own folder): the
  tool now makes the path absolute.
- **A multi-speaker pitch (Shark Tank):** upright = the sharks (the short's wisdom and punchlines), italic = the founders
  pitching/answering, read off the shot list (who is on screen per comp layer) and the uncut source.

## 2026-10-10 — captions rendered from TEXT, matched to his Premiere render (code trial, `projects/aw-code-trial-parents`)

- **The "Revised Light pop" is stretched to each caption's duration** (preset applied with scaled keys): on every
  graphic of Seq 28 the Graphic Group Scale runs 100 → 105 at 13.6 % of the clip (linear) → 112 at the clip's END
  (eased in). A short caption pops fast and a long one slowly, so the fixed-time `POP` table in `build.py` can never
  match more than on average (~2 % off mid-pop). Exact curve: `projects/aw-code-trial-parents/render/cap_pop.py`.
- **His caption font size is 48.0** (a float in the Source Text blob), tracking 0, with the font's GPOS kerning
  (Metrics). PIL without raqm (this machine) ignores GPOS: AY/AV/WA/LY pairs come out ~5 px wide each. Read the pairs
  with fontTools (`render/kerning.py`). PIL `getbbox()` on a single glyph returns the advance box, not the ink.
- **The second line's offset is per caption**: each V5 graphic carries its own Motion position (+63 / +65 / +67 px
  under the V6 line in Seq 28). Read it, never assume one pitch.
- **CapCut returns the caption layer 6 frames late**, and its Motion Blur (blur 0.81, multiple 6, bilateral) only
  shows at caption changes: an optical-flow smear between the two layouts over ~4 frames either side of each cut.
  That smear is part of his look in the final. Model: `render/capcut_blur.py`.

## 2026-10-06 — Sequence 30 (Martin Fitzwater vs Nick): head lock comps 50 + 52, captions

- **A sequence can carry parked clips past the short** (Seq 30: the short ends 53.32 s, raw leftovers sit at 121–226 s
  after a gap). Caption only the short: trim the read reference at the end of the first contiguous run before
  transcribing (make_plan consumes every transcript word).
- **A cut that joins two words fools both decoders the same way** ("I went as far as blocking" → "I wouldn't start as
  blocking", beam 1 and beam 5 agreed). Agreement between decodes of the CUT proves nothing: decode the UNCUT source
  around the joint, then fix words.json `_fixes` with times from the RMS.
- **When a commentator reads a comment on screen, the screen settles the words** ("Nick responds and says very" = his
  Instagram reply "very", visible in the frame). Quoted comment + reply = italic; the commentators themselves upright.
- **Scale-100 layers of 1920×1080 footage in the 1080×1920 comp are letterboxed:** left unlocked and asked (comp 50 L3–L4).

## 2026-10-05 — zoom pass on ABW8 Linked Comp 46 (Nick Walker parents, 19 blocks, ABW9.aep)

- **Two-shot reaction blocks need a SIDE pivot, decided per block from the full frames:** a pull-out's deepest
  frame is its FIRST (block 5: Nick at x 0.02–0.20 → pivot x100), a push-in's is its LAST. Remember the region a
  pivot keeps is NOT centred on it: at depth Z the source x range is `[c(1−Z), c + (1080−c)Z]`, so to keep
  x0..x0+1080·Z the pivot is `c = x0 / (1 − Z)` (block 17: keep 0.10–0.80 at Z 0.70 → c = 360).
- **Two faces wider apart than the crop:** keep the one whose face is whole-able (mom, crying) and the other's
  profile front (eyes + nose); never split both faces down the middle. Said in the report.

## 2026-10-04 — the creator's recut of Sequence 28: head lock (ABW9 comps 40–44) + captions

- **The creator recut after the sequencing:** beat 5 came BACK ("My parents have been with me…", plus "Second year in
  a row, I'm gonna miss the Olympia" from `'24 Olympia Announcement.mp4`), the reaction tail went, finals footage
  became picture under the VO, and cutaways of his MOM and DAD (listening) were framed from the interview. Comps and
  the sequence were READ, never assumed from the sequencing plan.
- **Head lock in `ABW9.aep` (new project file), 17 of 17 layers locked, incl. the parents' listening cutaways** (a face
  in footage the creator framed; the "speaking shots only" rule is about overlays and stills). The 4K interview at
  Scale 100 / 156 is a zoom-in, not letterboxed: locked like the rest. Proof from AE's read-back keys: worst drift
  0.023 px. Profile shots: the YuNet nose dot sits just past the tip, a constant offset that does not hurt the lock.
- **Captions with an AI voice-over on A2:** `sequence-captions.py read` mixed A1 only, so the narrator would have
  had no captions. → `--voice A1,A2` (PLAYBOOK § 4). Narrator italic (as Seq 23); Greg Doucette's quoted insult
  upright like the commentators, split from the narrator's "being called a" at the speaker change.
- **A word the two decoders disagree on ("Everyone says/said"):** a beam-5 context re-decode + the creator's own script
  decide; the fix goes in words.json `_fixes`.

## 2026-10-04 — fifth sequencing job (ABW8 · Sequence 28, `projects/nick-walker-parents`)

- **The AI voice-over can already be ON the sequence (A2, ElevenLabs, cut in pieces) and "re-sequence the VO to the
  script" means: hold each VO line's slot as a placeholder beat of EXACTLY its pieces' length, then shift the later
  pieces by the clips placed before them** (`trackItem.move(seconds)`, relative, last piece first so nothing overlaps;
  in/out kept). → `place_sequence.py` now only refuses when the tracks it lays onto (V1/A1, +V2/A2 with covers) hold
  clips, and proves the creator's other clips untouched after (PLAYBOOK § 0).
- **"Put all the source material in the new bin":** every source is laid from the job's bin. A file that already sits
  in an older job's bin is imported AGAIN into this bin (same file on disk, no second download) and that item is laid,
  so the older bins stay as they were. → `place_sequence.py`.
- **Check the disk before downloading.** Of three YouTube sources, two were already local (matched by yt-dlp title +
  duration without downloading); one of the local finals had a second copy in another job's broll — the one the
  project already used was taken.
- **"Let the reaction play, cut before the interviewer"** = an untouched segment (`tighten: false`) anchored on the
  last spoken words with a measured `in`, split for framing where the subject changes (dad's hug, then mom's) — the
  speech before it stays tightened as its own segment.
- **Beat 5 "drop first if over 58 s"**: dropped (53.3 s without, ~62 s with) and kept under `beats.json` `_dropped`
  with its anchors, plus a note on the B4 marker.
- **A ranged marker (BLEEP over a swear):** `marker.end = <seconds number>` works; assigning a `Time` object fails
  the whole evalScript AFTER `createMarker` already ran (a duplicate marker was left; deleted). → lanes/premiere/lab-notes.md.
- **`placeholder_note`** on a placeholder beat now becomes its marker comment (was a hard-coded "arrest footage" note
  from an earlier job).

## 2026-09-29 — fourth sequencing job (ABW8 · Sequence 14, `projects/paris-jackson-masks`)

- **"Open on her face while she listens" when the source never shows her listening → a V2 cover.** The CHD question
  is wide, Alex, wide, Alex. A beat's `"cover"` in `beats.json` is now a picture-only V2 insert (resolve_beats →
  edl `covers` → plan_placement track-2 row → place_sequence removes its A2 audio). Pick the face by transcript AND
  frames: of 20 short Paris cutaways only one was truly silent, and she was smiling at a compliment; the one used is
  her silent think right after Alex's NEXT masks question (same topic, same tone).
- **In-points floor to the SEQUENCE grid (1/60 s here), not the source grid.** 20/20 clips from 23.976 and 25 fps
  sources landed on 60 fps multiples, 0–13 ms early. The 2026-09-23 "source grid" reading came from 29.97 sources,
  where both grids coincide. Never predict the floor: the placer now reads the in-point Premiere took.
- **Camera-cut splits are RAZORS on one placed clip**, the frame computed from that actual in-point and the cut:
  audio continuity 0.00 ms at all five, every clip's first and last frame inside its shot. The old both-grids search
  cannot work at 23.976/29.97 (the grids meet every 16.7 s): it drifted a split up to 1 s late and ran one piece
  past its segment. Two razors planned from the plan's in-point sat 4–5 ms before their cuts (a frame of the wide in
  Alex's crop); a cover ending on the source's own cut is re-pinned the same way.
- **"If it doesn't land by ear" is tested IN CONTEXT.** Paris's closer runs straight on from "…scary" (no pause, the
  in-point on a 3 dB dip). Isolated, Whisper heard "I always felt protected" (p0.33, "you know" lost); joined after
  Debbie's last line it read every word. A one-second slice is not an ear.
- **A breath inside a long pause leaves a wordless tightened piece** (0.32 s at −36 dB between "looking at" and "a
  piece of paper"): split the segment at the pause instead.
- **Check a broadcast source for burned-in titles inside the beat**: "Michael Jackson's Camera / Interview in
  Florida" runs 4.2 s under Michael's line, partly in the crop's bottom band; "DEBBIE ROWE" had faded before hers.
- **The creator rejected the "thinking, looking down" cover: a listening shot means eyes ON the host, mouth closed,
  while the HOST speaks.** Found by a voice classifier (MFCC stats + logistic regression, taught by the camera since
  the podcast shows the speaker: 91 % agreement; Alex's questions score 0.03-0.07 "Paris") crossed with the Paris
  shots: 15 real listening windows in 72 min, none over 2 s. Mouth-motion from YuNet landmarks could NOT tell talking
  from listening (0.035 vs 0.026). Tools: `projects/paris-jackson-masks/brief/tools/`.
- **`setInPoint` floors TWICE: to the source frame, then to the sequence grid.** A 23.976 shot starting at 2105.7286
  can only be entered at 2105.7167 (the frame BEFORE the cut) or 2105.7667 (a frame late). The exact first frame is
  reached with the razor: lay one frame early, razor at frame 1, delete the head, `move(-1/60)`. Proven on the
  Program monitor: timeline frame 0 went from the Alex frame to Paris.
- **Program-monitor grabs lag one playhead move.** Set the playhead twice, then grab, and judge by correlation
  against frames extracted by exact pts (`-copyts` + `select=between(t,..)`); `-ss` seeking landed a frame off.
- The bin was named "Pairs Masks": find bins by their content, not the exact name.
- **Zoom pass, comp 30: a portrait painting is a "confident face".** The Call Her Daddy wall portrait (y 2–100)
  outranked Alex in the wide, so the top-most-face rule pivoted both wides at y200, pushing in toward the painting.
  `zoom_pass.py` now reads `<work>/centers.override.json` ([{start, center_y, why}]); the plan prints MANUAL.
  Preview every pivot that lands on y200: it is either a face at the very top or not a person.
- **The face check only guards the TOP edge; a deep push can cut a face off the SIDE** (comp 34, 2026-09-30): in a
  4.5 s block the camera follows Nick right, and at 0.70 about x540 half his face left the frame at the block's end.
  The override now takes `center_x`; x1000 kept him whole in all 8 full-depth samples. In the preview, check faces
  near the left/right edges too, not just the red line.
- **Who says what in crosstalk: compare voices WITHIN the recording** (Seq 19 captions, 2026-09-30). A studio
  reference of Nick (Olympia TV) against the press-conference PA mic scored everything near 0 (room + mic mismatch);
  pyannote `wespeaker-voxceleb-resnet34-LM` embeddings of the press-conference lines against each other split two
  voices cleanly (0.4-1.0 vs 0.0-0.1), anchored on a line whose speaker is certain from the content. It reversed my
  text-only reading of who said "I still don't know who you are". Runs in the whisperx venv, no token needed.
- **Speech under music is where WhisperX drops words** (Seq 23, Kanye's play-off at the 2008 GRAMMYs): 12 s of his
  protest were missing. Re-decode each A1 clip with ±2.5 s of source context (faster-whisper, no VAD) and keep the
  words whose midpoint is inside the clip's in/out; a word straddling a seam is partly audible and stays, a word
  that ends before the in-point goes (the leading "I"). `make_plan.py --hang 0.8` now keeps captions off a long
  music stretch (opt-in; the default stays wall to wall). The narrator voice-over was captioned in italic.
- **"No face" on a bowed head behind sunglasses means centre pivot, and the glasses get cut** (comp 39, a 0.70
  pull-out): measure the face on the block's first frame (glasses top → chin) and pin its centre in
  `centers.override.json`. Every "no face" block in the preview gets this look.
- **The transition pass read a SOLID as a footage block** (comp 39, "Black Solid 1" 2.88–11.58 under the narrator): it
  started with the next block, so that block's cut moved onto 2.88 (a doubled dip, none at 6.33). Blocks are now
  only FootageItem layers that are not solids (precomps like "Pre-comp 1" are skipped too).
  → `transition_pass.jsx.tmpl`. Read the transition log's "cut at" against the block list every run.
- **The head tracker sampled the wrong frames.** `-ss in` + `fps=60` drops the frame straddling the in-point and
  takes the NEAREST source frame, while AE shows the frame at or before; at 23.976 the track ran up to a frame ahead
  of the picture and read the next shot's face on a clip's last frame. `head_track.py` now decodes with real
  timestamps (`-copyts`, bounded by `-t`: `select` alone decodes to end of file, 15 min instead of 11 s) and picks
  frames as AE does. Earlier locks (29.97/24/60 fps sources) were at most a frame early, never across a cut. Whisper drops the LAST word of a
  file with no trailing silence (pad 0.8 s before judging an ending).

## 2026-09-27 — zoom pass on ABW8 Linked Comp 25 (Nick Walker, 20 blocks, one Topaz render)

- **The face picker took the biggest box, and on bodybuilders the biggest box is not the face.** YuNet fires on
  torsos, glutes and knees at 0.53-0.84; the real stage face (0.88-0.93) is smaller. Block 4 (side pose)
  read the glutes at y1006 and kept the centre pivot, which would have pushed the real face (top y191) to y56.
  On the stacked split (Fouad top, Nick bottom) it protected Nick, the bigger face, and the 0.70 pull-out cut
  Fouad's face off the top. `zoom_center.py` now drops posters, protects the TOP-most confident (>= 0.8)
  face, and falls back to the largest box when nothing is that sure.
- **Checked against the earlier comps before running:** the Eminem and MJ zoom frames (66 samples) give the
  same pivots as shipped. The first version fell back to the top score, and a 0.74 hat brim beat a 0.72
  Eminem close-up; the regression check caught it. Re-run that check after any change to the picker.
- **Accepted false hit:** Nick's raised fists (0.83) sit above his face on the arms-up shot, so block 18
  pivots at y200 instead of y420. Pivoting higher only moves the real face further from the top edge, so the
  cost is a tighter bottom, not a cropped face.
- No doubles, glow bars or caption precomp in this comp: 20 zooms on top, 13 face pivots, read back exact.
- **Between the zoom and transition passes the creator added** the caption back (`nickkk.mp4 Comp 1`), a
  Lavender `Adjustment Layer 34` sharpen per block, glow bars on 3 blocks, turned one block into a double (169 %),
  and switched the zooms/glow bars/caption OFF (preview speed). Three yellow blocks stayed yellow = no
  transition (fast posing cuts). The transition pass read 20 blocks correctly; nothing of theirs moved.
- **The caption came back UNCLEANED** (`Caption Exports/nickkk.mp4` went straight into AE). `clean_capcut.py` fixed 17
  frames of the known ~40 % lift (5, 119, 239 ... every ~2 s; 5 min 19 s for 39.7 s of 4K) and found a SECOND,
  milder pattern: frames 601-749, 1201-1349, 1801-1949 (the 2.5 s after every 10 s mark), 1.3 % of pixels each,
  CHROMA only (luma unchanged), in a band around the caption line (rows 2046-2128): encoder colour ringing next to
  the text. Neutralised with the same mask; the text itself is never touched. Worth a look on the next export.

## 2026-09-27 — the creator's caption edits on the Eminem short (data, read off `hailieee.mp4`), applied on Seq 09

Compared caption by caption with my Seq 08 SRT (all 57):
- **Green Shade is now in use** for success / money / career: CAREER, MONEY, SUCCEEDED (I had yellow or red). → README § 8.
- **Much less colour:** ~19 of 58 captions coloured (mine: 27+). Most of my reds went white (LIVE, FAIL, NEVER KNEW
  HIM), numbers went white except 3.9 (pink). → README § 8 density line.
- **Spoken forms:** "GONNA" where he says gonna (the transcript had "going to"); tiny flash captions ("GOING TO",
  0.22 s) folded into the next line.
- **Two-line builds** (OF DRIVE / AND MOTIVATION, FROM COLLEGE / 3.9) and one 4-word caption to keep a phrase whole.
- **No italics** on the other speakers' questions this time (one data point; the README rule stands until it repeats).
- **An annotation line** under the stinger: "*TALKING ABOUT HIS FATHER*" with HIS FATHER in light blue.
- **They captioned a fragment I had dropped** ("YOUR GIRL" — Whisper's full-context "Girl," was right; my isolated
  re-listen said "No"). → When a full-context pass and a short isolated slice disagree, flag, don't drop.
- Tooling: `make_plan.py` / `make_srt.py` now accept `<green>` → the creator's "Green Shade" style.

## 2026-09-27 — third sequencing job (ABW8 · Sequence 09, `projects/nick-walker-olympia-win`)

- **The frame check caught TWO misattributions in one sheet.** Beat 2's "He will never win the Mr. Olympia title"
  (Greg's video, 6:38) is Nick's own coach on camera, voicing what critics would say. Beat 4's "he'd be fighting
  for 10th place" is the VOB host, not Shawn Ray (the host says "Sean" seconds earlier; Shawn only says "That's
  true"). **Check who is on screen AND who is being addressed, for every quote, before placing.** The sheet's own
  alt fixed beat 2; beat 4 is flagged.
- **A reaction video's "quote" may be the clip it reacts to.** Read the words around the quote ("Nick and I…",
  "rather than that, I'd rather…") before trusting the attribution.
- **A split inside one continuous 29.97 fps clip can only land where the 60 fps grid and the source grid line up
  (~every 16.7 s).** `plan_placement.py` moved a 4136.4 split to 4137.395. If the crop can cover both halves, drop
  the split instead. *(Fixed 2026-09-29: splits are razors now, exact at any source rate.)*
- **A long "pause" before an announcement is usually crowd roar, not silence** (−19 dB): trim it by hand, since the
  RMS tightener correctly leaves it.
- **Whisper invents a leading word on an assembled cut** ("If Nick Walker's…", "Girl, how old…"): re-hear the first
  second alone before believing it.

## 2026-09-26 — the "black static" frames: ROOT CAUSE FOUND (months of manual frame-cutting)

- **Symptom (every short for ~6 months):** about 10 visible one-frame flashes per export of a dark diamond mesh over
  the whole picture. The creator's workaround: razor the bad frame out in Premiere, then slow a nearby block to
  99 % to close the one-frame gap.
- **Cause: CapCut's caption export, not the edit.** The 4K HEVC it writes (~4 Mbit/s) lifts the black background on
  ONE frame every ~2 s: frames 5, 119, 239, 359, 479, 600, 719 … (every ~120 frames at 60 fps), identical in every
  export checked (hurt2, hailieee, wacko 2, untrue). On those frames luma goes 16 → 17 on ~35 % of pixels and
  chroma drifts to 126–131 (pure black is 128). When one lands on an HEVC keyframe (600, 1200, 1800, 2400) the noise
  also carries, faintly (~1.3 % of pixels), into the frames that reference it until the next keyframe, 2.5 s later.
  The file that goes INTO CapCut is clean.
- **Why it shows:** in AE that "black" is keyed out and the caption stack (Deep Glow Unmult → Bevel Alpha → 2 × Drop
  Shadow at 255 → Sharpen 70 → Turbulent Displace) turns a 1–3-level field into a visible mesh across the frame.
  Proved on `Hurt Finall.mp4`: every one of the 25 predicted frames breaks from its neighbours (959 and 1439 show
  the mesh; the difference image is the diamond grid).
- **Fix: `clean_capcut.py "<CapCut export>"`, run on the file BEFORE it goes into AE.** On the dirty frames only, pixels
  that are black in both neighbours and faint here go back to pure black; caption pixels are never touched.
  Verified on hurt2.mp4: 617 dirty frames → 0; captions within 0.4 levels on every frame; same frame count and tags.
  The manual frame-cutting is no longer needed.
- **Encoding gotcha found on the way:** a raw pipe into ffmpeg has no colour info; tag the INPUT exactly like the
  output, or ffmpeg converts (it read the pipe as BT.601 and shifted every coloured caption ~13 levels).
- My first glitch detector (downscaled grey frames) saw nothing: a fine mesh averages away. Detect it at full
  resolution, on the source layer, not the export.

## 2026-09-26 — transitions on comp 18 (16 from the creator's labels)

- **The transition template had the same doubles bug the zoom pass had,** with a worse symptom: the
  twin sorted as "the next block", so the cut read as the double's OWN start, and it would have
  produced two transitions at the wrong frame. It now merges same in/out layers first. Any pass that
  walks "blocks" must group doubles.
- **The caption came back before the transitions** ("hailieee.mp4 Comp 1", Sharpen + Turbulent
  Displace, on top of the zooms). Order in the finished comp: caption → transitions → zooms → glow
  bars → Adjustment Layer 32 (sharpen/look).

## 2026-09-26 — zoom pass on a comp with doubles, glow bars and stills (ABW8 Linked Comp 18)

- **"Double layers" = one shot.** The creator's aesthetic stacks a 100 % layer over a 198–229 % twin
  with the same in/out (both yellow, or both default). One zoom goes above the pair; the smaller copy is
  the one the face check reads. `zoom_pass.py` now groups by in/out explicitly, and a group pulls out if
  any of its layers is yellow.
- **The template took a glow bar for the caption layer.** Its caption test matched "Comp 1", and the glow
  bars are "White Solid 3 Comp 1" precomps. The zooms would have gone in between the two bars of a pair.
  Glow bars are now skipped; with no caption in the comp, the zooms go on top (README § 2 stack).
- **Stills in the build comp** (Higgsfield .png at 150–165 %) get their layer transform passed to
  `zoom_center.py` as `map`, so the face check measures them where they sit in the comp.
- **A relative work dir silently does nothing in AE** (it resolves paths from its own install folder):
  `zoom_pass.py` now makes the work dir absolute.
- Six blocks came back "no face" (B&W profiles). Preview every block at its deepest zoom
  (`projects/eminem-hailie/zoom/preview.py`, stills placed as the comp places them) before running.

## 2026-09-26 — the creator's recut of Sequence 08, and its captions (data)

Measured from the live Sequence 08 before captioning (`projects/eminem-hailie/captions/brief/tracks.txt`):
- **They added the 60 Minutes stinger back** ("I never knew him… Never met him, never knew him", 35.1–39.3 s),
  even though the paste stopped at beat 4. So the paste is what to sequence first, not the final word.
- **They replaced the whip-pan under Tyson's question** with a clean Eminem close-up from 3:34 (206 %), and
  put music-video B-roll on V2/V3 and a slowed music bed on A2. The weak broadcast shots I flagged were acted on.
- **They kept some of the pauses I had cut** ("I have … a niece"), took "that's kind of like a daughter" over
  "pretty much like a daughter", and dropped "so" before "when I think". 36.7 → 39.3 s.
- **Captions on a recut: re-transcribe the SEQUENCE audio** (`workflows/sequence-captions.py read`; ~40 s of
  audio) rather than moving the source transcript through A1. The source transcript was already known to drop
  fillers and mistime numbers. The re-listen caught a 0.25 s fragment of Tyson's "I know" that reads as a word.
- The Program monitor's timecode does not repaint in a background window grab; the picture does. Check a
  caption against the picture, not the readout.

## 2026-09-26 — second scripted head lock (ABW8 Linked Comp 07–13, ABW7.aep)

- **The comps are the truth, not my sequencing plan.** The creator recut before "Replace with AE
  Composition" (20 clips instead of 32, one new clip at 206 %). Read the layers straight from AE
  (source, in-point, scale, position) and track those.
- **Hold the nose at its MEDIAN, not at frame 1** (`apply_headlock.py --hold median`, now the default).
  The creator's crop is set on the playing clip, so a head that moves early parks off-centre under a
  frame-1 hold (comp 10 L1: x 180 vs 421). Position stays untouched either way.
- **A border baked into the source + a lock = the border slides in, and Motion Tile mirrors it.**
  At fill-height scale there is 0.5 px of clean margin. Fix without changing the framing: a
  Transform effect "Border out (Claude)" (per-axis scale that pushes the border out of the layer)
  BEFORE Motion Tile, with the layer Scale divided by the same factors (`"prescale"` in the map).
- **AE scripting: adding or moving an effect invalidates every property reference already held**
  ("Object is invalid"). Look each one up again after any structural change. The applier is
  idempotent (clears keys, sets absolute values), so a failed run is fixed by running it again.
- The ffmpeg `-ss` grab in the check sheets shows the NEXT frame at a clip's last frame when a camera
  cut follows; AE shows the previous one. That is a sheet artifact, not a flash.

## 2026-09-25 — second sequencing job (ABW8 · Sequence 08, `projects/eminem-hailie`)

- **Sequence from what the creator PASTES, not the whole Content Engine file.** The MD held six drafts and
  a stinger; the creator: "do the sequencing that I've sent you". Read the MD only to locate lines.
- **Pause removal is now built into `resolve_beats.py`** (`"tighten"` in beats.json): cuts are placed at
  measured silence against the clip's own room tone (10th percentile + 6 dB), keeping 0.10 s after
  and 0.06 s before, removing any pause ≥ 0.13 s. This is the 2026-09-23 recut lesson, applied
  automatically: 14 pauses, 10.3 s on a very slow 2002 take.
- **WhisperX silently drops fillers and mistimes spoken numbers:** "my main *like* source", "Haley is
  *um* 23", "3.9" given 0.2 s, "point nine" labelled as Tyson's "Wow". **The proof that catches it:**
  rebuild the audio from Premiere's READ-BACK in/outs and re-transcribe it. That caught the "like"
  after the cut was already placed.
- **Camera cuts in the silent tail of a clip become its edge** (`sources.json` `"cuts"`, from ffmpeg
  `scdet`); otherwise the 60 fps round-up shows 1 frame of the next shot.
- **Channel frames baked into a source** (Mike Tyson's official uploads: a 26/30 px red frame) are
  scaled out (`sources.json` `"border"`) → 187 % instead of 178 %.
- **The face detector fails on B&W profiles and listeners** (9 of 17 Tyson clips). Set those by hand
  in `framing.json` from ruled frames, and always check a contact sheet of the actual 9:16 crops.

## 2026-09-24 — transitions by label (ABW8 Linked Comp 06)

- **The creator labels for transitions AFTER the zoom pass, and relabels yellow pull-out blocks too**
  (no markers used). So the order is fixed: zoom pass first (reads yellow), transitions second (reads
  the new labels); after that the labels no longer say which blocks pull out — `apply.tsv` does.
- Now a reusable tool: `transition_pass.py "<comp>" <out.jsx>` (template `transition_pass.jsx.tmpl`).
  8 transitions built and read back on the first run.

## 2026-09-24 — zoom pass on the Topaz render (ABW8 Linked Comp 06)

- **The creator called it "Linked Comp 08"; the project has no 08.** The comp holding the Topaz render
  with yellow/default labels was 06 (the active comp). Check by content, say which one was used.
- **In the build comp the blocks are the creator's, not the cuts:** 11 blocks, one 16 s block
  (13.92–29.90) spanning several 60 Minutes cuts → one zoom, depth 0.67. AE label 3 (Aqua) is the
  default footage label = push in.
- **The Topaz render blurs 2–4 frames at EVERY cut** (33 frames over 10 cuts; the export is sharp
  there, and the frames before a cut soften too). Enhancement-only and Chronos-only renders of the same
  cut stay sharp, so by elimination it is the **Full-Frame stabilisation** smoothing across the edit.
  The AE head lock already holds the faces, so stabilisation adds little — flagged to the creator.
- The first zoom plan sampled the cut frames → 2 "no face" and one false pivot. Sampling 0.1 s inside
  each block fixed all three.

## 2026-09-23 — Topaz settings matched to a competitor frame (ABW8 hurt.mov)

- **Focus fix is the lever, not the sliders.** On footage blown up 180–270 % (60 Minutes 960×720 at
  267 %), the frame only holds ~⅓ of its pixels of real detail; Strong (25 % → 4×) lets Iris rebuild at
  the scale the detail actually lives. Standard left it soft.
- **A second pass at 1× (Proteus, detail 60 / sharpen 60) adds the crisp edges** Iris won't give
  (pushing Iris's own sliders made it softer). Costs ≈ 3× the enhancement time. Numbers → PLAYBOOK § 3.
- **A reference frame from a competitor is GRADED; ours is compared before the creator's CC.**
  Normalise contrast out before measuring (creator's correction, same day). Raw numbers said "the
  source can't get there" (5.1 vs 8.5); normalised, two passes already match the competitor's edges,
  and the grain I'd recommended doubled their texture — so grain came back out.
- Topaz here is **5.0.4**: no Rhea, no Starlight (the newer models for very low-quality footage).

## 2026-09-23 — captions on a sequence Claude built (ABW8 · Sequence 03)

- **Creator: "max 3 words per layer."** Earlier guidance allowed 4 on fast lines; on this job 3 is a
  hard cap (66 captions at 218 wpm, median 0.70 s). Treat 3 as the cap unless told otherwise.
- **No re-transcription for a sequenced job:** `timeline_words.py` moves the per-source transcript
  onto the sequence clock through the live A1 clips (read AFTER the creator's recut — the audio still
  points at the sources even when V1 was replaced with AE comps). A clip outside every transcribed
  window gets its own short extract, transcribed once and merged.
- **Trim slivers:** a cut can leave a 20–40 ms prob-0 word at a clip EDGE ("anything, it | It is");
  drop it. Short prob-0 words MID-clip are real ("in a bed", "harm a child") — an edge-blind rule
  dropped both on the first try.
- **Italic also covers words Michael quotes from someone else** (the police remarks), as on the
  Destiny job — flagged to the creator as a choice they can flip.
- `make_srt.py` had "captions 1–11" hard-coded from Sequence 22 in the cheat-sheet; it now lists the
  real italic runs.

## 2026-09-23 — first scripted head lock (ABW8 Linked Comp 02 + 03, ABW7.aep)

- **The creator's handoff for the head lock: they "Replace with After Effects Composition" over the
  Iris (default-label) clips; Violet clips are never locked.** The linked comp keeps Premiere's scale
  (88.9–266.8 % here, not the 546 % of the reference short), and the lock works on it directly.
  → PLAYBOOK § 2.
- **Pipeline:** `head_track.py` (YuNet nose, every 60 fps frame, from the source files) →
  `headlock_map.json` (comp/layer → clip, with the comp's sequence offset) → `apply_headlock.py`
  (per-frame linear Anchor keys + Motion Tile 340/mirror, one undo group) → `headlock_proof.py`
  (read back from AE, rebuild frames, locked vs unlocked sheet). 21 layers, 2,513 keys, one run.
- **The lock is framing-independent:** Anchor(t) = Anchor(0) + (nose(t) − nose(0)), Position
  untouched — so the creator can re-slide Position afterwards and the nose stays held.
- **Never judge a lock by re-detecting the nose on the blown-up comp frame.** YuNet's anchors stop
  around 256 px; on a 750 px face the landmark wandered 100–230 px and a perfect lock "failed".
  Rebuild the frame from the source + AE's read-back anchors and check the crosshair by eye.
- **A nose lock through a profile turn holds the nose, not the face** — the face swings around it
  (60 Minutes 22.3–23.5 s: ~40 px residual vs ~120 px unlocked). Expected, same as AE's tracker.
- **Check the tracked face is INSIDE the crop.** A clip the creator added (60 Minutes wide shot) had
  Michael outside their crop; the tracker still found him at the frame edge. Flag it, don't reframe.
- **`comp.saveFrameToPng` writes nothing on these comps either** (no Sapphire on them) — proof has to
  come from the rebuild, not an AE still.

## 2026-09-23 — the creator's recut of Claude's first sequence (data)

Measured from the live V1 after their pass (`projects/mj-allegations/brief/v1_live.txt`):
- **82.55 → 49.23 s.** Dropped the held arrest gap and the misattributed "his wife" beat, cut
  Elizabeth Taylor to one 3.6 s line ("if they'd planned an assassination…") and the restroom beat's
  closing "it's all right. It's okay."; KEPT both drop candidates (Bashir, and "even though I was
  hurting" at 38.47–41.80).
- **They cut the pauses INSIDE quotes.** Jumps within one continuous source: 0.13, 0.23, 0.27,
  0.27, 0.30, 0.45, 0.48, 0.50, 0.50, 0.58 s, plus 1.08, 1.73, 3.78, 4.07, 6.80 s phrase drops.
  Claude's sequence kept every quote continuous. **Next time: remove breaths/pauses ≥ ~0.13 s inside
  a quote at sequencing** (the head lock + zoom hide the jump).
- **They added lines Claude's draft didn't have** (60 Minutes 573.0 "One time I asked to use the
  restroom." + 575.4 "And they said, sure, it's right around…", Sawyer 974.77 close-up) — the sheet
  is a starting point, not the cut.
- Music added by them, as agreed.

## 2026-09-23 — first job where Claude SEQUENCES (ABW8 · Sequence 03, allegations cut)

- **Pipeline for a cut sheet → timeline**, all in this folder: `find_quote.py` (locate a quote by its
  words), `beats.json` in the job (word anchors per beat, optional measured `in`/`out` overrides),
  `resolve_beats.py` → `edl.json`, `plan_placement.py` → `placement.json` (framing + splits),
  `place_sequence.py` → the ExtendScript that lays it. The placer refuses a non-empty sequence.
- **A cut sheet's timestamps belong to whichever upload the researcher watched.** Every source in the
  bin was a different upload (Katherine at 11:02, not 9:36; Bashir "Part 16", not "10/10"; 60 Minutes
  timed from an excerpt). **Locate by words, never by the sheet's clock.**
- **Frame-check every beat before placing it** — it caught a **misattribution in the locked build**:
  the "Lisa Marie" answer is Elizabeth Taylor on camera. Also verify "no child on frame" at ≥ 12 fps,
  not 6 samples (a hand at the frame edge needed a close look — it was his).
- **The aligner's word boundaries are soft; measure the audio at every edge that matters.** Four edges
  were wrong by 30–200 ms (a stretched "that", an early "it", "anything," decaying 150 ms later than
  aligned). RMS in 10 ms steps settles it.
- **Premiere FLOORS in-points to the source's own frame grid** (29.97 → 33 ms steps) and the pinned
  duration drags the out-point with it — up to 41 ms clipped off a word. Pre-snap every in-point UP to
  the source grid. **A split inside one continuous source must land on BOTH grids** (source fps and
  60 fps), or a sliver of audio is skipped mid-word (16 ms inside "No," on the first pass).
  *(Superseded 2026-09-29: the floor is the SEQUENCE grid; splits are razors from the actual in-point.)*
- **Framing at sequencing = the creator's habit:** scale to fill the 1920 height, slide the crop onto
  the face; split a quote at any camera cut so each shot gets its own crop. The face detector will
  pick the biggest face — in a wide two-shot that was the interviewer, so check which face it found.
- **Sources missing from the bin get searched for on disk first** (the Neverland statement was in
  `C:\Users\affan\Videos`), and anything still missing gets a held gap plus a marker, never a silent skip.

## 2026-09-21 — transitions by block label (comp 06)

- **The signalling rule the creator chose:** label the block, and the label is the transition that
  comes AFTER it. One colour per block, each cut owned by the block before it. It removes the
  ambiguity of labelling pairs. Yellow stays zoom-out; a marker is the escape hatch for a block that
  needs both. → README § 7.
- **Use their own .ffx where the shape matches, and say when it does not.**
  `Simple Brightness Fade In & Out.ffx` and `Music Media Co Uni Expose.ffx` were applied, then
  retimed onto the cut. Their `Gaussian Blur Preset.ffx` ramps UP then down, which is not the
  50 → 0 they asked for, so that one is built directly — and that difference is worth stating
  rather than silently substituting.
- **The cut is where the NEXT block starts, not where this one ends.** They nudge blocks, so block 13
  ended at 31.333 while block 14 began at 31.233; the visible cut is the later layer's in-point.
- **Skip the creator's own annotation layers** (a text layer named `*after his death*`, label 1 Red)
  when walking blocks — they are not shots and their label is not part of the map.
- **Shell gotcha:** writing docs through `python -c` inside bash silently ate every backticked span
  (command substitution). Write markdown with the file tools, not through a shell string.

## 2026-09-21 — creator's review of the first scripted zoom pass (comp 06)

Diffed my 15 zooms against what they left. **9 kept untouched, 4 depths tuned, 2 shots re-timed,
1 curve reshaped.** Nothing was deleted and no layer was re-built by hand.

- **Every one of the 7 face pivots survived unchanged** (y665, 577, 664, 587, 613, 520, 344).
  The `zoom_center.py` rule and the y200 threshold are **validated** — keep them.
- **Depth tweaks, all within ±0.10 of my value:**

  | shot | span | mine | theirs | direction of the fix |
  |---|---|---|---|---|
  | 11.77 | 1.37 s | 0.78 | **0.85** | shallower — they treat ~1.4 s as a TINY block |
  | 13.13 | 3.00 s | 0.70 | **0.80** | shallower — a 3 s shot is not automatically a deep push |
  | 19.57 | 1.73 s | 0.78 | **0.73** | deeper |
  | 21.30 | 6.98 s | 0.70 | **0.67** | deeper — confirms 5 s+ goes past 0.70 (their measured median 0.68) |

  → **Bucket edges to use next time:** tiny (≤ ~1.4 s) 0.85–0.87 · standard 0.78 ·
  long 3–5 s 0.70–0.80 · very long (5 s+) **0.67**. The spread on the 3–5 s band means length alone
  does not decide it; ask, or leave 0.70 and expect a tune.
- **Two shot boundaries nudged** (6.02 → 6.00, and the pull-out 31.33 → 31.23, 0.1 s earlier).
  Zoom spans are theirs to fine-tune; do not re-derive them from the footage layers after their pass.
- **The final shot's curve was reshaped** to a much harder front-load (10 % of the time covering 46 %
  of the move, 88 % by half, versus my 34/60). Candidate rule, one instance only: **the last shot of a
  short lands faster than the house curve.** Watch for it on the next job before making it a rule.
- Everything else kept my curve exactly (0.34 / 0.60 / 0.80 at 10/50/90 %).

## 2026-09-21 — first scripted zoom pass (ABW6 Linked Comp 06)

- **Direction comes from the creator's labels, not from Claude's judgement:** AE label 2 (yellow) =
  pull out, default = push in. They label the footage before handing the comp over. → PLAYBOOK.
- **Two ExtendScript traps, both silent:** `moveAfter` throws "cannot move a layer before or after
  itself" when the new layer is already at that index (it aborted the first run with a modal on the
  creator's screen), and **nested `?:` is evaluated LEFT-associatively**, which collapsed every
  depth bucket to one value — the run "succeeded" and was wrong. Print the derived numbers in the
  script's own log and read them before declaring success.
- **Verify a curve by sampling it, not by trusting the eases you set:** re-sampled all 15 applied
  moves and compared against the 108-move house curve — worst deviation 0.022 of the move distance.

## 2026-09-21 — BlurMoCurves, measured across all 121 instances (9 shorts)

- **Two of my earlier "rules" were coincidences of one short and are now retracted:**
  direction alternating shot to shot (really 45 % = chance) and size continuity across a cut
  (really 29 %). Never generalise a craft rule from a single video — n=12 looked convincing and was wrong.
- **Center XY is off-centre 45 % of the time** (x always 540, y median 699, range 83–851): the zoom is
  aimed up into the face. The reference short happened to be all-centre, which hid this.
- **The curve is the signature, and it is not "easy ease":** 35 % of the distance in the first 10 % of
  the time, a long drift, then 18 % in the last 10 %. Verified by sampling the real value through 108
  moves rather than reading keyframe handles — **ease speed/influence numbers were misleading**
  (departure speed reads 44x the average rate, which means nothing until you sample the curve).
- **My earlier interpolation readout said HOLD on every key; it is BEZIER (6613).** Print the raw
  enum number, never a mapped label, when a readback looks impossible.
- **13 of 121 instances do not move at all** — Z Dist parked at 1.00 or 0.80. The effect doubles as a
  static size hold, so "has BlurMoCurves" does not mean "has a zoom".
- Depth scales with shot length (0.19 under 1.5 s → 0.32 over 5 s), and a push-in always departs from
  exactly 1.00. → README § 3.

## 2026-09-21 — per-word caption colour is NOT scriptable in Premiere

- Probed an upgraded caption graphic on the creator's own timeline: its `Text` component
  (`AE.ADBE Text`) exposes only `Source Text` (an opaque blob) plus transform params — **no fill
  colour, no character-range styling**. Opacity/Motion/Vector Motion are settable; the type is not.
- So on the editable route the creator colours the emphasis words by hand. Claude's job is to make
  that pass fast: `caption-colours.md` lists clip number, timecode, the caption, the exact word and
  the creator's own style name, and repeats it grouped by style.
- **The only path to scripted colour is a .mogrt** that exposes a colour swatch (or a separate
  emphasis-text field); the template is authored once by hand in AE/Premiere, then
  `getMGTComponent()` params are settable per instance.

## 2026-09-21 — a rendered caption layer cannot take the creator's preset

- **The mistake:** I delivered captions as a .mov. The creator's "Revised Light pop" is a Premiere
  preset that only applies to graphics, so a video layer locks them out of their own animation.
  **Ask what the caption layer has to accept downstream before choosing its format.**
- **The editable route that works on Premiere 25.0:**
  1. `make_srt.py` writes an `.srt` (text, timings, `<i>` on the other speaker's lines).
  2. `importFiles` the .srt, then **`seq.createCaptionTrack(item, 0)`** — or the bridge's
     `create_caption_track` with `sequenceId` + `projectItemId`. (`seq.captionTracks` does NOT exist
     on 25.0: probing it throws, which is what killed the first attempt.)
  3. In Premiere: **Upgrade Captions To Graphics** (confirmed present in this build's menu strings)
     turns the track into editable text graphics; select all → text style → drop the preset on.
- **There is no caption READ API**, so a created track cannot be verified by script — say so instead
  of claiming it landed.
- **Trade-off to state plainly:** the rendered layer carries the per-word gradients automatically;
  the editable route needs those ~20 emphasis words coloured by hand (cheat-sheet generated by
  `make_srt.py`). Per-word colour cannot be scripted in Premiere.

## 2026-09-21 — creator's first caption review (Sequence 22)

Six corrections, all now rules:

- **No punctuation except `?` and `!`.** No commas, no full stops. (My first pass carried both.)
- **Sensitive words are censored, not avoided:** `sex` → **S*X**.
- **Pink means love, affection AND women** — hence S*X pink (it is about affection here, not shock),
  LISA MARIE pink ("she was a woman"), KITCHEN pink. Pink is wider than "tenderness". → README § 8.
- **Emphasis colouring is per phrase, by feel:** DAY TO DAY yellow, WAKING UP yellow,
  SOMEBODY blue in "sleeping with somebody". Colour the phrase that carries the beat, not just nouns.
- **The pop was wrong and it shows.** My eased 8 % curve read as a different animation. Measured the
  creator's export frame by frame: a steady climb toward the preset's 112 % (+1.6 % @0.05 s,
  +5.3 % @0.20 s, +9.0 % @0.60 s). `build.py` now interpolates the measured table.
  **Measure the creator's own frames before modelling any animation — the nominal preset values lie.**
- **Open:** a literal application of their Premiere preset is only possible on native text graphics,
  which scripting cannot create. A rendered layer must imitate the curve.

## 2026-09-20 — first captions job (ABW6 · Sequence 22, Lisa Marie / MJ)

- **The caption tooling now exists:** `build.py` (renders the layer) + `make_plan.py`
  (captions.txt + words.json → plan, validating every word against the transcript). Job:
  `projects/lisa-marie-mj/`.
- **Calibration beats guessing:** two caption widths measured off the creator's own export
  ("YOU SHOULD NOT SAY" = 634 px, "REALLY DON'T KNOW" = 603 px) plus the 39 px cap height solve to
  **Gretaros size 52, tracking −0.5**. Rendered strings then landed within 2 px of theirs.
- **Their white captions are flat white**; only the emphasis words carry a gradient (top → bottom,
  darker at top). Sampled stops are in README § 8.
- **Bug found and fixed: per-character tracking must draw on ONE baseline** (`anchor='ls'`).
  Drawing each character with `anchor='lt'` floated every comma and full stop up to cap height,
  so they read as apostrophes. Always QA a frame with punctuation.
- **The deliverable is a black-background .mov**, exactly like their own Premiere caption export, so
  it feeds CapCut directly and skips one export. On the timeline it needs blend mode Screen to preview.
- **Scripted import worked this session** (contrary to the 2026-09-18 note): `importFiles` +
  `overwriteClip` onto the first empty video track, verified by readback.

## 2026-09-20 — teardown of the "Wacko Jacko" short (ABW6 / Sequence 11 → ABW7 / ABW6 Linked Comp 03)

- **Lesson: the zoom is a Sapphire Z-space move, not a scale keyframe.** Every shot gets its own
  adjustment layer with `S_BlurMoCurves`, Z Dist animated across the *entire* shot with
  pop-then-settle easing. → Recorded as README § 3. Never animate layer Scale for the push.
- **Lesson: zoom size is continuous across a cut.** A pull-out starts at the value the previous
  push-in ended on (0.80 → 0.79, 0.84 → 0.69). → README § 3. A zoom that restarts at 1 every shot
  reads as wrong.
- **Lesson: the "complete" letterbox is one mask plus a 198 % / 43 % twin.** The same mask on both
  copies works because masks scale with the layer. → README § 4.
- **Lesson: the glow bar is a 1 %-tall white solid precomp**, glowed with Deep Glow (Unmult),
  bevelled, and double drop-shadowed; it is placed on the mask edge (offset +592 px from layer centre).
  → README § 5.
- **Lesson: the grade is one preset file, not a stack to rebuild.** Four of the nine effects hide
  their settings from scripting (Looks, Curves, Hue/Sat channels, Sapphire), but that is irrelevant:
  the creator's own method is "new adjustment layer, drag `Affan CC Preset` on", and that `.ffx`
  was verified to contain all nine effects. `applyPreset()` reproduces it exactly.
  → README § 6. *(Corrected the same day: the first note said to duplicate their layer — unnecessary.)*
  **Generalise it:** before concluding something can't be scripted, ask the creator how they actually
  do it; a saved preset beats reverse-engineering values.
- **Lesson: two-line captions are two graphics on two tracks**, not one two-line text block; the
  second line sits 59 px below. → README § 8.
- **Lesson: italic marks the other speaker.** The interviewer's questions are italic, the subject's
  answers upright; non-speech is italic inside asterisks. This was invisible in the earlier
  export-only analysis. → README § 8.
- **Lesson: the caption "pop" is a slow ~7 % growth across each caption's life**, not a snap on entry.
  → README § 8.
- **Lesson: the channel's loudness has tightened.** Older shorts ranged −20 to −11.6 LUFS; this one
  is −15.3 LUFS / −1.4 dBTP. Treat −15.3 as the current target until told otherwise.
- **Lesson: the opening can be an ElevenLabs voiceover**, not only source audio (voice
  "Christopher – Gentle and Trustworthy", first 5.57 s), carrying the same Studio Reverb as the speech.
- **Lesson: AE scripting quirks.** `-r` forwards to the running instance, but the script path must be
  unquoted inside the PowerShell ArgumentList array, and a heavy dump can take minutes — chunk it and
  poll for a result file.

### Second pass, same day — gaps closed

- **Lesson: a short is TWO AE comps, not one.** Comp 1 is the head lock, rendered out and sent to
  Topaz; comp 2 is the build. The `_stab_` in `<job>_stab_chr2_iris3.mov` marks the first stage.
  → README § 10.
- **Lesson: the head lock is baked as per-frame Anchor Point keyframes** (linear, one per frame) on a
  heavily scaled layer (≈ 546 %), with **Motion Tile** (Output Height 340, Mirror Edges) covering the
  exposed edges. Earlier note said "write Position keyframes" — wrong property, and it missed Motion
  Tile. → README § 10, PLAYBOOK § 2.
- **Lesson: the "Revised Light pop" is readable** in `Effect Presets and Custom Items.prfpset`
  (Premiere profile folder): Vector Motion Scale 100 → 105 → 112 % over 0.367 s, with the text rising
  0.5 → 0.448 of frame height. No need to eyeball it. → README § 8.
- **Lesson: bar shadows and caption shadows differ** — Distance 5 on the glow bars, 12 on the caption
  precomp. Same two-shadow stack otherwise.
- **Lesson: caption colours are saved Premiere Text Styles**, not per-word fills — Gretaros,
  Gretaris Italic, Red Shade Greators, Pink Shade, Light Blue Shade, Orange Yellow Shade, Green Shade.
  Apply the style by name and the gradient, shadow and weight come with it. → README § 8.
- **Lesson: only three mask bands are ever used** in the reference short: y 440–1484 (h 1044),
  452–1468 (h 1016) and 504–1412 (h 908), with the fill twin at 198 % (217 % / 221 % on two shots).

### Open questions from this teardown (ask before replicating)

1. **The 36-piece speed pattern on the render track.** The finished render is re-imported, sliced into
   36 pieces on a 2-second grid, with speeds alternating **1.0 / 0.99** and the first 0.1 s at **0.7**.
   What is this for — music sync, a retime, or platform-side handling? Claude has not replicated it.
2. **The speech stem naming** `<job>-esv2-27p-bg-10p-music-10p.mp3` — which tool produces it, and do
   the percentages need setting per job?
3. **Music level.** Every clip sits at default gain, so the balance is baked into the stem. How is the
   music level actually set?
4. **Grade sections.** The grade is split into 6 spans with slightly different sharpening
   (BCC Unsharp Amount 17 vs 7, Unsharp Mask on/off). Is that per source-clip quality, by eye, or a rule?

- 2026-10-17 (ABW10 Seq 05 roadster captions): **captions came in before the words** (worst 0.56 s) and two lines were misheard
  ("is your system" = "are we talking", "want to go" = "wanna go"). Change: transcribe the clean A1 dialogue rebuilt from the
  sequence's A1 clips, not the finished render's mix, and when two timings exist take the LATER start per word; read the transcript
  once against the audio for misheard phrases before writing captions. File: `projects/abw10-comp04/captions/` (merge in RUN.md).

- 2026-10-20 (direction video, Katherine "day Michael died", ABW10 Seq 13): **one zoom layer per same-shot run.** Consecutive cuts
  of the same camera on the same person get ONE BlurMoCurves zoom spanning all of them and NO transition between them (else it
  zooms "out, out, out" on one shot and reads jarring); a new layer only where he asks for one. Transitions go only at camera or
  overlay changes, by the label-colour rule (purple dip, cyan gaussian, dark green exposure). File: `projects/katherine-day-michael-died/BRIEF.md`.
- 2026-10-20 (same): **Topaz on jittery footage** (still shaky after head lock / overlays): raise the interpolation a few points and
  lift the SECOND stabilisation pass slightly; never go to three passes (the lips slow down and captions can't keep up).
- 2026-10-20 (Katherine "day Michael died", the first short BUILT IN CODE from a direction video, `projects/katherine-day-michael-died/`):
  **caption height on ABW10 is NOT the ABW8 trial's.** His ABW10 finals (Paris Life, Linked Comp 09) put line 1 at y1093–1134;
  the trial engine (Nick Walker, ABW8) lands it at y980. Measure his latest final before reusing a position; the code build keeps
  it as data (`timeline.json caption_shift`). File: `projects/katherine-day-michael-died/build/finish.py`.
- 2026-10-20 (same): **Seq times dumped at 4 decimals are not frames** (1.7667 = frame 106.002): `t >= t0` matching put every
  "…67" cut one frame late vs the audio. Snap every time to the 60 fps grid before rendering. File: `build/stage_a.py`, `build/finish.py`.
- 2026-10-20 (same): **head lock in code = optical flow on the UPPER face + the face detector low-passed** (the detector's nose
  point alone wobbles 1–9 src px per frame): lock error 2–3× lower on 22 of 25 shots; keep the steadier per shot. And **Topaz's
  full-frame stabiliser partly fights a head lock** (it smooths the background, which moves once the head is pinned): measured
  better on some shots, worse on others; his "jittery after head tracking" note is this. File: `build/stage_a.py`, RUN.md.
- 2026-10-20 (same): **Topaz changes the frame count** (+1..+3: chr-2 near cuts and in black gaps, prob-4 one at the end); re-grid
  by CONTENT (`build/align_frames.py`, banded DP), not by guessing at cuts. `zoom_center.py`'s detector fails on extreme close-ups
  (no face / partial boxes): apply its rule to geometry measured from landmarks + the locked nose instead.
- 2026-10-21 (Katherine short, his review of v2): **"KAT, YOU HAVE TO COME DOWN TO THE HOSPITAL"** — Joe calls her Kat. Every
  ASR pass heard "can't you have to", and a "Kate" prompt scored 0.00, so the caption agent kept the ungrammatical reading as a
  stumble. Lesson: when quoted speech parses badly ("can't you have to"), test a NAME / nickname for the first word before
  calling it a stumble, and flag it to him instead of deciding. Change: job `captions/transcript/words.json` + `captions.txt`.
- 2026-10-21 (same): **a letterbox overlay's face must sit clear of the caption band** (line 1 y1093–1134, a stacked line to
  ~y1199): the MJ smiling overlay had the captions across his smile. Frame overlays so the feature that carries the beat (a
  smile, the eyes) sits below ~y1215 or above ~y1080; keep the band full of picture (scale up rather than leave black).
  Change: `timeline.json` O3 scale 1.10 → 1.25 about src (668, 442), mouth now y1243–1290.
- 2026-10-21 (same): his MJ morgue still (`projects/katherine-day-michael-died/raw/mj-morgue-still.webp`, 1280², "People v.
  Murray / SA073164" + a stock ID burned in under the photo): crop to the photo (x96–1255, y35–1155, right-aligned so the
  head stays in through the zoom-out), never show the burned-in text. Reusable for the next MJ short.

- 2026-10-21 (MJ siblings "found out he died", the 2nd short built in code, `projects/mj-siblings-found-out/`): **when he re-edits
  our raw cut in Premiere, HIS sequence is the source of truth** (dump it read-only: `seqref/seq_his.tsv`): picture from his V1
  in-points (he slipped Tito's video 0.25 s to fix the CNN package's A/V sync himself), audio from his A1, V2 clips = his
  overlay slots. File: `build/timeline.json`.
- 2026-10-21 (same): **the AW grade turns broadcast skin orange-red**: graded skin measured HSV-sat 0.80-0.85 / R/G 2.2-3.2 on
  CNN/ABC/60 Minutes footage (Katherine's final was 0.64-0.71 / 2.3-2.7, his "very red" note). Measure graded skin per source
  AND per overlay and level saturation before the grade (`sat_level`; target ~0.54 / R/G ~1.6); re-check after Topaz (La Toya
  drifted pink). File: `build/finish.py`, `build/sat_probe*.sh`.
- 2026-10-21 (same): **black overlay slots make Topaz chr-2 swallow frames** (13 here, vs +1..+3 on Katherine): align_frames'
  band of 6 failed; widen it (24) or render the overlays into Stage A before Topaz. File: `build/align_frames.py`.
- 2026-10-21 (same): **wav2vec2 mis-times numbers and stretched words** ("15 minutes" placed 0.3 s early, "weak" 0.2 s short):
  gate every cut edge with 10 ms RMS against the body level, and re-ASR a 3 s snippet when an edge is loud. The rough-cut
  planner would have cut both words. File: `projects/mj-siblings-found-out/beats.json`.
- 2026-10-21 (same): **his D1 call: "its eye balls i believe"** (Jermaine: "I pulled his eyeballs back to look in his eyes") — the
  ASR split eyeballs/pulls; when a 0.2 s syllable stays ambiguous, flag it with the time and let him settle it.
- 2026-10-22 (MJ siblings, same job): **the final AAC 320k encode overshoots a brick-wall limiter by ~1.8 dB true peak** (the WAV
  measured -1.2 dBTP, the mp4 +0.6). Measure true peak on the ENCODED file; give the limiter ~2 dB of headroom (-3.2) and
  re-mux the audio (`-c:v copy`) instead of re-rendering the picture. File: `projects/mj-siblings-found-out/build/audio.py`.
- 2026-10-21 (same): name lower thirds added on his OK (the brief's 'essential with four faces'): Gretaros white name +
  his caption gold relation, under the caption line, 2 s from each speaker's FIRST FACE (not the beat start when the beat
  opens on an overlay). File: `projects/mj-siblings-found-out/build/finish.py` (lt_card).
- 2026-10-22 (MJ siblings v4, HIS REVIEW): **(1) the grade made Black skin "too black... like chocolate", not the real colour**:
  the AW grade + my saturation cut darkened/muddied dark skin; match HOW HE GRADES BLACK FACES on his own finals (measure
  them: `E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders`). **(2) artifacts / pixelation on faces** (worst on the grey
  Oprah MJ overlay): the Topaz chain scales the WHOLE frame to 270 wide before iris x4, which wrecks good 1080p overlays;
  overlays from clean sources must skip that chain. **(3) SFX 10 dB lower.** **(4) captions must not cover the speakers'
  mouths**: frame each face so the caption line sits just UNDER the lips (memory: captions-just-below-lips), zoom included.
  File: `projects/mj-siblings-found-out/` (v5).
- 2026-10-22 (MJ siblings v5, the fix for his v4 review): **the "chocolate" skin was mostly a PIPE bug, not the grade**: every
  splice tool fed ffmpeg an UNTAGGED rawvideo yuv420p pipe, ffmpeg read it as BT.601 and wrote BT.709, so each generation made
  skin ~7 % darker and redder; v4 went through five (raw Y 119 -> 73). Rule: every rawvideo writer tags its INPUT
  `-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709`, and the enhanced picture is assembled in ONE
  pass from first-generation sources (`build/assemble.py` + a plan), never by chained splices. Measured fix (landmark cheeks,
  `build/skin_stats.py`): La Toya luma 0.31 -> 0.63, R/G 3.02 -> 1.70; Tito 0.17 -> 0.40, 2.64 -> 1.76; Jermaine 0.28 -> 0.39,
  sat 0.30 -> 0.48. File: `projects/mj-siblings-found-out/build/`.
- 2026-10-22 (same): **his grade BRIGHTENS dark skin; the trial layer-43 fit (Nick Walker) darkened it.** On his own pair
  (`Final Renders/mj_stab_chr2_iris3.mov` -> `MJ Final Skin.mp4`) dark skin rises ~1.2-1.35x in luma (Ronnie 0.293 -> 0.346,
  MJ 0.443 -> 0.590) with R/G about kept. Fit his grade as per-channel quantile curves on his pre/post pair (`build/fit_grade.py`
  -> `grade_curves.json`, 76 frames, centre region, no caption rows / letterbox / dips) and validate by re-applying to the pre
  file (0.557 vs his 0.590). The PRE sharpen bands + Sharpen 40 went too: they turned Topaz texture into blocky speckle.
- 2026-10-22 (same): **overlays skip Topaz**: the chain's 270-px downscale before iris x4 pixelated clean 1080p overlays
  (the grey Oprah MJ); Stage A overlay frames go straight into the one-pass assembly. **Topaz still speckles 300-500 % face
  upscales** (Jermaine's / Marlon's forehead shine -> white 1-4 px dots): a 5x5 grey opening on luma, applied only where the
  blurred neighbourhood is warm mid-luma skin (`finish.py despeckle`, timeline `despeckle: [setup]`), removes them and keeps
  catchlights, teeth, sunglasses glints and the mic grille.
- 2026-10-22 (same): **lips vs captions on a push-in: pivot the zoom ON the lip line.** The face-top pivot rule moves the
  pivot up, which pushes the lips DOWN into the caption band during the push (Tito, v4). Pin the lips (nose y so the lower lip
  sits <= 1084, caption top 1093; `zoom_pivot_override`) and, when the face is too big for both rules (face top -> lip span
  x zoom > 884 px), make the zoom SHALLOWER (Tito 0.85 instead of 0.75-0.82) rather than give up either the caption rule or
  the top-200 safe zone. Name cards obey the same rule: a card that lands on a mouth moves (Jermaine's above his letterbox
  band, y0 175). Check: `build/lip_check.py` (zoom included) + YuNet face top on the render.
- 2026-10-22 (same, his call on v5): **a mouth that is already clear beats a deeper punch.** Marlon (sunglasses, CBS memorial,
  300 %): lifting his lips above the caption line needed ~600 %, not the ~390 % first quoted; with the captions on his nose
  and his mouth free he chose to keep 300 % ("his mouth is clear"). Quote the MEASURED zoom before asking for a softness trade.
- 2026-10-22 (MJ siblings, his review of v5: "the whole grading is so soft... I told you to just reduce the blackness"):
  **fix ONLY what he named, and never swap out his grade.** v5 replaced his AE stack (layer-43 look + PRE sharpen bands
  unsh/ssh/bccu + Sharpen 40) with curves fitted on one MJ pair, without sharpening -> soft, flat, hazy. The CORRECTION to the
  entry above: the v4 darkness came from the splice-pipe drift feeding his stack, not from the stack itself; his stack on
  the one-pass (drift-free) picture gives his channel look (crisp, contrasty, warm brown skin) — v6. Reference for "how my
  grading looks": his own finals in `E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders` (e.g. `toya yt final.mov`:
  cheek skin luma 0.55, sat 0.55, R/G 1.55, face p10 0.08). Show him test frames of EVERY shot before a full render.
- 2026-10-24 (MJ kids saw, `projects/mj-kids-saw-day-he-died/`, raw sequence): **news packages splice courtroom testimony.** The
  Telegraph's Alvarez clip joins "Paris screamed out, Daddy" straight to "Dr. Conrad Murray said…" (≈40 s of Q&A cut) and drops in
  "the children were crying and screaming" from elsewhere in his testimony; its cutaways (defence table, Murray) sit under his
  words, and the brief's timestamps ran ~4 s early. Match by WORDS, check what is on screen under every piece (one frame per piece),
  and for "speaker on camera" use the uncut trial feed (fan uploads: `Conrad Murray Trial - Day N` / per-witness playlists; their
  playlist RSS `youtube.com/feeds/videos.xml?playlist_id=…` lists exact video links when YouTube pages are blocked). Live-stream
  uploads DROP audio/picture (Alvarez lost ~1.6 s on "kind of ushered them out and said"): diff the words before swapping a piece.
- 2026-10-24 (same): **his order for AW shorts is raw sequence → HIS sequencing (he re-edits it) → his direction video → code
  build.** An approval button must say only "approved"; mine bundled "start the code build" and he had to stop it.
- 2026-10-24 (Paris "won't post on his birthday", the 3rd short built in code, `projects/paris-wont-post-birthday/`):
  **Topaz's login token can lapse MID-RUN**: the chain kept going and only step 3 (prob-4) came out with a "Topaz Labs"
  WATERMARK on every face ("Critical error refreshing token Could not establish connection"; topazlabs.com reachable = the
  app's own sign-in). Check a frame of EVERY Topaz output for the watermark before assembling; after he signs in, re-run only
  the dirty step (`build/topaz_step3.py` on the clean step-2 file). Never work around the licence.
- 2026-10-24 (same): **search his drives before asking for downloads** (he asked "have you checked my machine?"): 2 of 4 sources
  were already in `E:\Bullshit Folder\Henry` — one a BETTER copy (Paris's original vertical IG video instead of the news
  package that wraps it). `find` by title words over E:, X:, C:\Users\affan takes ~15 s.
- 2026-10-24 (same): **her IG video carries a thin bright glitch line** (dashed, 2-8 px, ~24 % of the used frames, also a faint
  variant in bursts next to strong ones): detect per frame (row brighter than both rows +-5 px over >35 % of the width / of
  its right 70 %; faint tier only near a strong band) and repair by vertical interpolation IN STAGE A, before Topaz.
  `build/ig_line.py` (cache `build/ig_lines.json`). seq_render frames are H x W x 3 uint8, not C x H x W float.
- 2026-10-24 (same): **podcast A/V offsets can be large**: Jack Osbourne's upload has the picture 0.37 s AHEAD of the sound
  (mouth-darkness vs speech-envelope cross-correlation on 7 shots, `build/av_offset.py`; CONFIRMED on a bilabial: the lips close
  for the "m" of "my dad" 0.37 s before it sounds, `build/mouth_strip.py`). His own IG slip (+0.10) measured +0.13 by the same
  method. Measure every talking source; he only said "a bit out of sync".
- 2026-10-24 (same): **captions vs an OPEN mouth**: the YuNet lower-lip estimate (corners + 0.18 x width) is a closed mouth;
  open, the lip/teeth reach ~25-30 px lower (P1/P5 touched the caption top y1093 at lip ~1078-1089). Target lower lip <= ~1060.
- 2026-10-24 (same, Premiere): cloning the 60 fps "Onyx reaction template (empty)" and setting 30 fps with setSettings leaves
  the 60 fps TIMECODE display (videoDisplayFormat 108): the sequence then READS half its length ("the runtime is just 16 seconds")
  and QE razors silently miss; set videoDisplayFormat 104 too. In-points are FLOORED twice (source grid, then sequence grid):
  pass the first source frame at/after the wanted time and verify on the read-back. A "pause" on a phone line can be a quiet
  word (cutting a 0.66 s "gap" deleted "probably"): re-ASR the snippet after every cut.
- 2026-10-24 (MJ kids saw, code build, `projects/mj-kids-saw-day-he-died/build/`): **head lock inside a letterbox needs a bigger
  scale than the letterbox look itself.** His "346 %" band (TEL 348 px -> 1204 px) leaves the band edges exposed (mirror strips)
  as soon as the locked nose moves (TEL nose y 101-120, FM 116-141 src px): solve scale + nose Y per setup from the tracked noses
  so every frame fills the band (here 4.0, AT nose y745, FM y704). One caption line for courtroom + a full-bleed close-up
  then forces a trade: his call was **Katherine LOWER, captions on her NOSE** (nose y870): with her lips on the line (nose y561)
  the bottom mirror tile showed ~490 px and "looked really ugly".
- 2026-10-24 (same): **caption_shift is POSITIVE = UP** (the layer's native ink y1030-1070; -62 put ABW10 captions at 1093).
  A sign slip put them on the name cards; check one finished still before believing a caption height.
- 2026-10-24 (same): **when YouTube / a news site blocks this PC and he is away, fill the slot from footage already on disk**
  and say so: the trial packages carry their own Murray cutaways (AP close-up, Telegraph defence table) and the exhibit photos
  (Exh. 23 = the Telegraph bedroom photo: crop clear of the AP bug + "People v. Murray" text, Higgsfield-enhance, 1.5 cr).
  SD overlays (640x360 at 600 %) DO go through his Topaz chain; the "overlays skip Topaz" rule is for clean HD overlays.
- 2026-10-24 (same): **graded skin per source still needs levelling before his grade**: AP Faheem came out 0.27 luma / 0.96 sat
  (the "chocolate" case) and 60 Minutes Katherine 0.42 / 0.8 / R/G 2.4 (the "very red" case). Pre-grade gamma 0.74 + sat 0.58
  (Faheem) and sat 0.55 (Katherine) brought them to 0.39 / 0.68 and 0.43 / 0.61 / 1.8 with his AE stack untouched; he approved
  the frames. Measure with `build/skin_png.py` on the test stills.
- 2026-10-24 (MJ kids saw, HIS REVIEW of v1): **(1) "why is Conrad so zoomed in"**: an SD 16:9 overlay full-screen is already a
  5.3x blow-up; stacking an extra framing scale (6.6) + a 128 % push-in read as far too tight. SD full-screen overlays: the
  minimum full-bleed scale (+ just enough to hide the source's black edge rows) and a shallow push (<= 115 %). **(2) "the lips
  are not synced properly"**: a news package can carry a DIFFERENT A/V offset per segment: AP's Faheem 92-118 s ran picture
  0.14 s early while its 39-63 s segment was in sync. Measure every source SEGMENT (closed-lip sounds, fixed mouth crops on the
  finished frame; the letterbox twin fools a face detector), not one point per file. **(3) captions "a bit below, towards the
  middle line"** (this short: line y940-980 instead of just under the lips at y850). **(4) a dark overlay ("too dark... or you
  messed up the grading")**: lifting the blue Telegraph cutaway only went milky; swap to a well-lit shot of the same subject
  (the Day 3 feed's Murray cutaway, 706.4 s) rather than push the grade.
- 2026-10-26 (MJ × Joe appointment, sequencing): **`resolve_beats.py` "tighten" misses pauses on three kinds of source** because
  its pause threshold is the WHOLE file's 10th-percentile floor + 6 dB: gated podcast audio (Art Of Dialogue: floor −95, the
  pauses sit at −80…−90, so 1.0–1.5 s silences stayed), restaurant room tone (NewsOne JJ: speech pauses at the noise level),
  and compilations with silent cards (the detail.). WhisperX also hides pauses by stretching a word ("is" 0.78 s, "child"
  1.7 s). Fix that worked: re-transcribe the A1 rebuilt from the READBACK, list every word gap > 0.22 s with its RMS, and
  hand-split the real ones as explicit `in`/`out` pieces (two rounds here). Also: a compilation's question and answer can
  come from different interviews (JOW: beat 6 dated ~1993 by the Tyson/Jordan line that follows it) — date every piece by
  its own picture and words, never by the brief's source note.
- 2026-10-26 (Derek "daughters", raw sequence, `projects/derek-lunsford-daughters/`): **a brief's "(X only)" line can hold
  other voices.** On a family vlog call, per-word pyin (Derek 100–160 Hz, his wife 200–275, the child on the phone 300–475) +
  a 2 fps lips sheet split the speakers: two of the four "Derek only" lines were his wife's, and the daughter's "Dada" sat
  between his words (dropped). `tools/f0_words.py`. **Two recordings of one PA call** (his arena vlog vs the broadcast)
  align by band-passed envelope cross-correlation (+112.10 s, r 0.755): take the AUDIO where the name is clean and the
  PICTURE from the other at the same moment (per-piece V2 covers). **`place_sequence` re-pins any cover whose `to` is a
  number** (`to_src`, meant for a cover ending on the covered footage's own cut): for covers synced to ANOTHER source it
  wrecked two ends (one before its start, one at 3831 s) — null `to_src` in placement.json for those. **The face detector
  picks the wrong person in two-shots** (B-roll with a second bodybuilder, the bed shot, three men from behind): render
  the crop sheet (`tools/crop_sheet.py`, first/mid/last frame per row as framed) BEFORE placing and pin `framing.json`.
  Also: `plan_placement.py` needs `uv run --with opencv-contrib-python-headless --with numpy`; a beat's `drop_candidate`
  must be an int; a "laugh" in a pause can be a room VOICE ("yeah, that's"): the re-ASR of the readback found it.
- 2026-10-28 (Derek "daughters", code build from his Tella): **never open his Tella link in a browser** (it autoplays WITH SOUND
  and interrupted him): curl the share page, the signed `prod-stream ... manifest.m3u8` is in the HTML. **His guide timecode
  is read in seconds, not minutes**: one ffmpeg crop pass (program-monitor timecode + the sequence duration) + rapidocr in one
  batch (11 s for 613 frames; per-frame ffmpeg seeks into the HLS copy took 40+ min). The duration showed he recorded on a
  LIFTED layout (gaps) and closed them at the end: map "this" against HIS current clips, not the raw placement.
  **Captions from a mixed A1 drift** where a crowd roars (wav2vec2 put "I said, homie" ~2 s early): build the caption
  words.json from each SOURCE transcript mapped through his A1 in/outs (pure arithmetic). `finish.py` letterboxes every
  'overlay' unless it carries `'full': True` (his "only this one is letterbox" = full on all the others). A Zoom-call
  panel (956x540 of a 1920x1080 frame) fills 9:16 at 3.6; measure eyes/mouth with YuNet before choosing a deeper scale
  (4.46 cut his eyes off). Broadcast "reaction" shots: the call itself is often only on a super-wide; the first FRONT
  close-up of the athlete came 15 s later (medal presentation) — check the next camera before settling for a back shot.
- 2026-10-26 (MJ × Joe appointment, code build): **a source decides where its face can sit.** With one caption line (lips
  ~y835), a face that sits HIGH in its 16:9 frame (podcast mediums: Art Of Dialogue bodyguard, Fiddes) exposes a mirror strip
  at the top at 177.87 % — scale it up instead (2.4 / 1.95 / 2.75 = tight, his taste); a face that sits LOW with a bug under it
  (NewsOne JJ) goes in his 440-1484 letterbox band with the captions on the nose (his Katherine note) — the band ends above the
  bug, no delogo, no mirror. Check `stage_a.py sheet` for mirror tiles before rendering. Also: Topaz `align_frames` can drop /
  hold a few frames; check they fall in still slots or on cuts.
- 2026-10-27 (MJ × Joe appointment, HIS REVIEW of v1) — lesson → change → file:
  **(1) "use the exact same interview where he answers the question" for the hook.** A "freeze from this interview where Joe is
  just looking" means the SAME interview as the answer that follows, even when another clip sits in his source monitor (v1 read
  his source monitor = the Larry King clip). → hook = JJ 832.6–834.8 (Joe silent, lips closed, staring toward the interviewer;
  found by listing the interview's silent spans per camera shot, then frame strips) → `projects/joe-jackson-appointment/build/make_timeline.py` F0.
  **(2) A letterboxed clip's blurred background must fill the WHOLE screen.** His twin (198 %) covers a 1044–1204 px band, not a
  thin one (JOW at his 60.87 % = 657 px band left black above/below). → per-shot `twin_scale` (3.0, about the band centre) →
  `build/finish.py` letterbox(); rule: twin_scale >= 1920 / band height.
  **(3) "Remove the music, the music is my job; keep the sound effects of the transitions."** A brief that names a music bed
  does not make music Claude's call on AW shorts (PLAYBOOK division of labour: music = creator). → no bed by default, SFX kept
  → `build/audio.py` MUSIC = None.
  **Outcome (2026-10-27):** v2 (only those three notes changed) was UPLOADED as delivered, no second round. The 4th code build
  shipped after one review: his Tella direction video + sequencing-first held the creative calls, so the notes were
  source/framing/music, not taste.
  **Build notes not logged above (2026-10-29 close-out):** warm-lit TV skin (NewsOne JJ restaurant: luma 0.32-0.41, sat
  0.84-0.88, R/G 2.0-2.5) read orange through his grade → per-source `gamma_level` 0.74 + `sat_level` 0.58 in
  `build/make_timeline.py` (→ 0.42-0.49 / 0.51-0.55 / 1.42-1.52); measure skin on a stage-A frame before the full render.
  `rough-cut/scripts/transcribe.sh` finds only video containers in raw/ (a .wav = "no clips found"): wrap audio as
  `ffmpeg -c:a pcm_s16le x.mov`. faster-whisper on CUDA failed on cublas64_12.dll here → device cpu, int8.
- 2026-10-28 (Flex Wheeler "told doctors to take his leg", `projects/flex-wheeler-leg/`, CANCELLED before intake): **a brief
  can be locked on story and still die on source quality.** Both sources were a 2020 podcast (probably a remote call) and his
  own 2021 vlog with music under it. The brief flagged the picture as its lock 1 ("check that Flex's face holds at 1080×1920")
  but left the check for after the download. When he opened the links he dropped the short: "the source video quality is very
  bad the audio is very bad". Change: on a new brief, hand him the source links FIRST, before working the cut (this PC can't open
  YouTube, so he is the one who can watch them). Flag the risky ones in the same line: a remote call, a phone vlog, music or
  noise under the voice, an old upload. He decides go / no-go before any sequencing. A rescue plan (stills over his audio, punch-ins ≤115 %) cannot fix bad audio.
- 2026-10-28 (Janet "couldn't cry", `projects/janet-couldnt-cry/`, intake): **YouTube downloads worked again**: B2's plain
  yt-dlp commands (no cookies, yt-dlp 2026.08.19) fetched all four sources, the 1.4 GB 4K one included. "Blocked" is not
  permanent: try the brief's commands once before asking him to drop files in (never with cookies/proxies). AV1 comes down
  for most 2009-2011 uploads: transcode before a Premiere import.
- 2026-10-28 (same): **a fan clip of a broadcast can be a LONGER cut of the same interview with different camera cutting.**
  The Dateline restore (DL) puts the hook line on a wide two-shot and "I was in Paris" on a Jackson 5 CHILDHOOD montage; the
  2011 fan upload (WR) holds the same takes on Janet's close-up. Band-passed envelope cross-correlation found the same audio
  (r 0.81-0.96, a per-piece offset because the broadcast trimmed pauses) → keep one audio, swap the picture per piece
  (`win/xcorr.py`). Check what is on screen UNDER every word of a quote, not only at the brief's in-point.
- 2026-10-28 (same): **when the GPU is shared** (other sessions' Topaz / renders at 100 %), full-source WhisperX crawls (8 min
  of audio > 20 min); CPU faster-whisper large-v3 int8 on just the beat windows (+-10 s) took ~5 min for all of them
  (`win/win_asr.py`).
- 2026-10-28 (Derek "daughters", HIS REVIEW of v1): **(1) "lot of artifacts in some places"** = the 2026 OlympiaTV finals
  upload is INTERLACED (ffmpeg idet: TFF 120/120) while its header says progressive (3.8 Mb/s): every moving edge combed
  into horizontal tears, then the zoom and his sharpen magnified them. Run `idet` on EVERY broadcast/event source before
  placing it; fix = `bwdif=mode=send_field:parity=tff` (59.94 progressive, smoother on the 60 fps timeline) + a light
  `hqdn3d=1.5:1.5:4:4` into an intermediate, then re-render only those overlay frames (`assemble.py` "seg"). **(2) "Derek
  looks too red"** (his vlog corridor, warm tungsten): graded skin sat 0.87-0.97, R/G 3.2-3.4 → pre-grade `sat_level`
  {'jrn': 0.45} → sat 0.66-0.68, R/G 1.9 (`build/skin_png.py`), his AE grade untouched — the same "very red" fix as MJ Kids
  Saw's Katherine. Measure every face source's graded skin on the test stills BEFORE sending them (target ~0.4-0.5 luma,
  sat 0.6-0.7, R/G 1.4-2.0); this one was visible on my own v1 sheet.
- 2026-10-28 (Derek "daughters", HIS REVIEW of v2): **"10-14 sec the captions are mismatched, speakers are saying something
  else"** = WhisperX word times on broadcast PA audio (announcer over a crowd): it cannot align "$100,000" (no letters), so it
  squeezed the number into 0.5 s and put the announcer's next word "and" 0.4 s later, INSIDE his cut, when the real "and"
  (forced wav2vec2 on the spoken form "one hundred thousand dollars") sits 0.6 s AFTER his A1 cut. Result: an AND card shown
  during "...thousand dollars", a word nobody says. Every ASR pass agreed on the TEXT; only the times were wrong, so a text
  re-ASR does not catch it. **Gate:** for every broadcast/PA clip and every spoken number, force-align the known text with
  numbers written out (`projects/derek-lunsford-daughters/tools/force_align.py <media> <start> <dur> "<text>" <out>`), map it
  through his A1 in/outs, and drop any caption word that falls outside its clip; end a clip's last card ON the cut.

- 2026-10-28 (Janet "couldn't cry", raw sequence): **a word every A1 re-ASR misses at a piece's END was cut off, not
  misheard.** "about his death" read "about his." in every pass; the real "death." sat 0.25 s after "his" (1614.30-1614.53),
  past an out placed from the window-ASR's stretched word times. Before placing, re-ASR each piece ALONE plus one with
  0.5 s more context: a word the context run hears and the piece run doesn't is outside the piece. The same pass found a
  "to ... to cry" stutter that the long-window ASR had merged.
- 2026-10-28 (same): **a restore compilation can use a speech as silent B-roll.** the detail.'s 4K "Janet's own words" laid
  the BET speech picture under Dateline audio, so audio correlation found nothing; picture-motion alignment
  (`projects/janet-couldnt-cry/win/vis_align.py`) placed it at BET 0-17.2 s only, too short for the beat. Check a "better
  copy" covers the beat's PICTURE and AUDIO before promising it.
- 2026-10-28 (same): **crowd/applause hides pauses from a whole-window floor.** BET's 3 s pause after "My" and the
  joined-beat "quiet" runs were both wrong at the beat floor; a +-3 s local floor at 10 ms (`win/strip.py`) shows the real
  edges. Judge B1.1 gaps on the SOURCE floor; the joined-cut floor counts soft word tails as silence.
- 2026-10-28 (Janet "couldn't cry", HIS REVIEW of v1, REVISED): **the caption line is HIS height, never one source's.**
  v1 put the line at ~64 % (y1250-1290, caption_shift -220, the brief's 62-68 %) so DL's tight, low 4:3 close-up kept its
  lips above it, then placed BET and Michael's message LOW to match. His note: "the caption should be here" (his mouse on
  the hook's nostril line = y1060, 55 %), "drag this footage up ... so it still sits under her lips", "all of these things
  are placed too low just because the captions are placed too low". Fix = caption_shift -10 and the two letterboxed
  sources lifted 210 px with their bands and zoom pivots (a finish-side translate of the reviewed picture, `lift` in
  `projects/janet-couldnt-cry/build/finish.py`, no Stage A / Topaz re-run). Rule: his approved finals carry the line at
  y940-980 (Joe v3, MJ Kids Saw) to y1092-1129 (MJ Siblings), measured on their frames (`projects/janet-couldnt-cry/win/
  ref_*.png`); start there, move letterboxed / placeable sources to put the lips over it, and let a full-bleed close-up
  that cannot move carry the line on its nostril / upper-lip line (his own mark on the hook; UPLOADED that way
  2026-10-29 after this one review) rather than drag the whole short's line down. A brief's % number does not override his own position.
- 2026-10-28 (same): **head lock with a cover clamp.** The lock holds the nose at (540, Y) only while the picture still
  covers the frame (`projects/janet-couldnt-cry/build/stage_a.py` cover_clamp; DL's 'content_x' = the 4:3 picture inside
  its pillarbox); past that the face moves in frame instead of a Motion Tile mirror. Needed when a speaker lowers and lifts
  her head inside one shot (S12: 550 src px of travel).
- 2026-10-28 (same): **a fan clip of the same interview is a cover layer, not a source swap.** Where he laid WR's close-up
  on V2 over DL's wide / childhood montage, the shot list uses the visible layer and the audio stays DL's (his A1); each
  cover starts at DL time minus the measured offset (<= 1 frame).
- 2026-10-28 (same): **edge checks on a 30 fps export: seek to f/30 - 5 ms.** Seeking to (f + 0.5)/30 returns frame f+1 and
  shows a false "stray frame" before every cut (`projects/janet-couldnt-cry/win/final_edges.py`).
- 2026-10-29 (MJ siblings): **v6 UPLOADED** — confirms the shipping recipe: his AE stack (layer-43 look + PRE sharpen bands +
  Sharpen 40) unchanged, on a one-pass BT.709-tagged picture; overlays skip Topaz; despeckle only on Topaz-speckled faces;
  zoom pivots on the lip line with a shallower depth when a face is too big; test frames of every shot before the render.
- 2026-10-29 (MJ kids saw): **v2 UPLOADED** with no further notes after his four v1 fixes (SD Murray overlays at near-minimum
  full-bleed + <= 115 % push, per-segment lip-sync on the AP package, captions on the middle line, a well-lit overlay swapped in
  for a dark one). Courtroom shorts can ship from trial footage already on disk when YouTube is blocked (`projects/mj-kids-saw-day-he-died/`).
- 2026-10-29 (Katherine "never got over him", `projects/katherine-never-got-over-him/`, raw sequence): **a word ASR hears at a
  piece's head ALONE is often invented; the JOINED cut decides.** Pieces read alone opened on "Then when", "And I go", "But I"
  (abrupt starts); with the previous piece in front, two were artifacts and two were real leaks: Jermaine's piece ran 0.17 s
  into a voiced "be-cause" (no gap, so the level strip showed nothing) and Michael's own "But" sat 0.15 s before "I". Check
  every head with the PREVIOUS piece in front and every tail with the NEXT piece after (`win/asr_a1.py` + a joined-context pass),
  not only each piece with its own context.
- 2026-10-29 (same): **a burned-in subtitle bar can be cropped out instead of covered**: KAT's bar = rows 788-939 on every frame,
  so 250 % with the frame ending on row 784 never shows it (brief: never two sets of subtitles). That crop is ~430 px for a
  ~340 px face, so a fixed position clips her when the camera drifts: Position keys from a 5 fps YuNet face track
  (`premiere/fix_framing.py` → `kat_keys.js`, key time = media time). Also: a slowed cover clip is rendered with `-t` BEFORE
  `-i` (after `-i` it caps the retimed OUTPUT: a 1.73 s slot got a 1.40 s file), and a cover over a shot that DISSOLVES out
  runs to the dissolve's last blended frame (PHM crowd → Michael, 1536.64), or the crowd ghosts for 2 frames.
- 2026-10-29 (Katherine "never got over him", his Tella direction 1): **caption colours were drifting to white + red only;
  he wants a MIX.** White constant, ONE accent per caption, varied through the short by meaning: pink love · yellow
  happiness · red evil/bad · blue mellow/emotional · green very positive · orange too. Now in README §8 ("Colour MIX").
- 2026-10-29 (same): **his re-cut is the spec.** He took the 58 s raw sequence to 30.9 s himself (dropped beat 4 and the
  Larry King line, extended two Jermaine edges, let Katherine's ending run continuous and fade out). Build from a read-only
  dump of HIS sequence (`premiere/his_dump.js`; real out = inPoint + duration, the dump's outPoint runs ~0.17 s long), never
  re-place over it. Zooms are grouped per run of same-shot jump cuts (he named them by selecting the clips), and each
  transition sits on a zoom-group boundary.
- 2026-10-29 (same): **check placed framing against FRAMES, not just against the plan.** v2's verify passed while one Jermaine
  piece (88.8–90.4, camera reframed so he sits at x≈0.2) was framed on the cabinet and his hand: the face track had locked
  onto the wrong side. A contact sheet of every placed clip's first/mid/last frame catches it; the plan comparison cannot.
- 2026-10-29 (same): **"captions in the middle + bump the face up"** = his Janet line (y≈1058) with the lips lifted just
  above it. A full-bleed close-up can only lift by exposing what is below the picture (Katherine: her burned-in subtitle
  bar; Joe: past the frame at the 115 % cap), so the lift needs a bottom band; test frames of B black band vs C AW §4 fill +
  glow line went to him (`projects/katherine-never-got-over-him/proof/lift_options.jpg`). **He picked C** (the AW §4
  dimmed 198 % fill at 43 % + glow line under the lifted picture): default for any future lift that exposes a bottom band.
- 2026-10-29 (same, note 2): **a silent crying pause gets a stage-direction caption.** "The silent pause where Katherine is
  crying you will put a caption of quote unquote tears up." → a "tears up" card over the measured room-tone span only
  (level strip of his A1, not the ASR word gap, which put her next word 0.3 s early), same line and style as the speech, one
  accent (blue = emotional). If it repeats on another short, it becomes a README §8 rule for any wordless emotional beat.
- 2026-10-29 (same, build): **the lift's band size is set by the LOWEST lip, not one test frame.** With a fixed band (his
  workflow: the mask is fixed in frame space), each source row lands at edge − (clean rows below it) × scale, so a speaker
  who bows (Katherine crying, lips 130 source rows lower) needs a 560–585 px band to keep the lips clear in every frame.
  Measure the setup's lip range first (`build/geom.py`), and if the band grows past the test, show both settings on the
  deciding frames. He chose the tested ~375 px band: lips clear while upright, the caption meets the mouth only in a bow.
  The lifted setups lock x only (y static per camera), so the picture doesn't swim under the band → `projects/katherine-
  never-got-over-him/proof/lift_choice.jpg`, `build/geom.py`.
- 2026-10-29 (same, build): **a speaker who turns to profile is locked on the centre of the head, not the nose.** A nose
  lock at x540 cut the back of Jermaine's head on the left edge in clips 7–9. Lock nose + the smoothed face-box offset
  (`build/head_dx.py`, σ 0.25 s): his head stays whole and centred → `projects/katherine-never-got-over-him/build/`.
- 2026-10-29 (same, build): **pre-grade skin levelling again** (3rd code build in a row: Joe Appointment, Janet, Katherine):
  layer 43 took Katherine to sat 0.61–0.66 / R/G 1.82–1.93, Joe 0.59 / 1.82, Michael 0.65. Fixed with sat_level kat 0.72 /
  jow 0.70 / oprah 0.72 / jerm 0.9 + gamma 0.85, giving 0.47–0.59 / 1.50–1.70. **Now the default: measure skin on the first stills
  of every build (`build/skin_png.py`) and level before the grade.**

- 2026-10-29 (Kane "didn't deserve it", his Tella direction): **the caption colour MIX is a cross-short rule, not a
  Katherine one-off.** He gave it again unprompted on a second short the same day ("white and blue, white and pink, white
  and green… not just one colour combo", "gradient colours, not plain colours") → README §8 "Colour MIX" applies to every
  AW short.
- 2026-10-29 (same): **a downloaded source can carry its own A/V offset.** His note "the lips and the audio are not synced"
  on B1: Ashton's SnapDownloader file has the picture ~0.16-0.20 s AHEAD of its audio (container start times all 0, so
  ffprobe does not show it). Measured at bilabials: `projects/kane-didnt-deserve-it/win/plosive_check.py` tiles the mouth
  at every 25 fps frame over a 5 ms energy strip; the lips must be shut during the audio's b/p/m closure. A mouth-ROI
  frame-difference xcorr was too weak to trust (r ≈ 0.1, sign flipped between windows). Check every talking source this
  way before render; fix by slipping that source's picture against its audio, never by moving the cut.
- 2026-10-29 (same): **transitions dictated as colours.** "This will be purple fading into this": he selects clip A, says
  the colour, selects clip B. The colour is his label code (README § transitions: purple dip, dark green flash, peach
  exposure blur, cyan gaussian). Map each to its cut by the white selection outline + the timeline TC in the frame; a cut he
  does not name stays straight; he also names same-camera jump cuts. Self-corrections ("purple… dark green actually"):
  the last word wins.
- 2026-10-29 (Kane "didn't deserve it", code build): **an overlay's first frame can belong to the shot before it.** The
  clip pack's penalty starts at 75.233; a 0.1 s contact sheet read "75.2 = close angle" and the build started at 75.20, so
  the first exported frame showed the wide angle. Find the cut at 1/60 s steps before setting any overlay `s0`, start 1-2
  frames inside the shot, and read the exported cuts (`win/final_edges.py`) before delivery: that check caught it.
- 2026-10-29 (same): **Janet's build kit, two latent bugs fixed in the Kane copy:** (1) `finish.py` read timeline.json as
  cp1252, so any non-ASCII card text (·) came out as "Â·": open it with utf-8; (2) `audio.py` ramped every speaker block to
  ZERO over 20 ms at its edge, a ~40 ms dip at each speaker change: hand the per-speaker gain over as a smoothed curve.
- 2026-10-29 (same): **a bigger caption for one beat** (the brief's English-only uncle lines): `big:` in captions.txt →
  make_plan `big` flag → render_caps multiplies the pop scale (1.35) and the stacked pitch, through a local copy of the
  engine's draw(); the shared trial engine stays untouched.
- 2026-10-29 (same): **when YouTube blocks a pick** (geo-block or the bot check, never bypassed), the same broadcast may be
  on Dailymotion (yt-dlp, plain) but often only as wide league highlights; judge it for a full-screen 9:16 crop before
  using it, and say what was swapped in the report.
- 2026-10-29 (Kane, same): **check the caption line against EVERY speaker's mouth on the final, not one test still.** The
  uncle's handheld face sits low in his frame; at the standard full-bleed size the line sat ON his mouth for 4 s, missed by
  the per-shot still sheet (one frame per shot). Fix by his rule (lift the face, never the line): bigger scale within the
  ~115 % SD cap, nose held higher, zoom pivoted ON the caption line, and a bottom mirror-filled lift inside the UI band.
  Topaz's stabiliser smeared that handheld face: re-run that segment `topaz-iris.py --no-stab`.
- 2026-10-29 (Kane, his review answers): **"Use the kids" + "if it's low quality do letterbox format on it".** A brief's
  hard rule (no minors) can be lifted by him for ONE slot; it stays in force everywhere else and the report says so. The
  kids footage existed nowhere local or on Dailymotion; his SnapDownloader file was a fan's zoomed phone shot (1080p30,
  1.6 Mb/s, figures ~600 px tall). **His letterbox for a low-quality overlay** in the code kit = an overlay shot WITHOUT
  `'full'` + its own `band` / `twin_scale` / `twin_blur`, source at native 100 % (README § 4, 1044 px band) so nothing is
  upscaled. Three numbers to get right before rendering: (1) lift the band until the smallest face clears the caption line
  (here 150 px: the son's chin ~60 px above y1040); (2) a lifted band moves the twin's centre, so the twin must reach
  `2 * max(cy, 1920 - cy) / band_h` (2.12 here), not 1920 / band_h; (3) pivot the overlay's zoom on the band centre, or the
  115 % first frame pushes the top glow bar into the top-200 safe zone (measured y203 → y288). **Topaz Iris on tiny faces
  in a phone shot draws artifacts** (a dark "goggles" band across a 40 px child's face, a shirt number rewritten): compare a
  2x crop of the smallest face before and after Iris. PENDING HIS REVIEW: v3 shipped O6 without Iris (his standing rule
  is Iris on every <=1080p source); his answer decides whether this becomes a rule. **A grass pitch through the warm grade goes neon** (chroma 0.59 vs 0.15-0.43 on every other shot): level it with
  the per-source `sat_level` (0.62) before the grade, measured against the other shots, never by touching his grade.

- 2026-10-31 (Patrick Stewart "father so angry", his Tella 1 on my SEQUENCE PREVIEW, `projects/patrick-stewart-father-angry/`):
  **a sequence preview as a plain MP4 before any build worked**: he answered it with one Tella (one cut, five picture
  notes, "apart from that you can start"), so the build ran once on a locked cut. Keep it for brief-driven shorts.
- (same) **Under 60 s matters to him because of MUSIC**: "if the video is over a minute the song selection ... starts to
  get blocked" (YouTube Shorts over 60 s lose most licensed songs). Flag every cut that lands over 60 s with the exact
  word cut that would get under it. Tightening every joint to the MEASURED acoustic edge gained nothing here
  (`seq/edl.edgetest.py`: 61.9 vs 61.73 s): wav2vec2 + 0.08 / 0.10 s pads already sit on the speech; time comes from words.
- (same) **A line ABOUT the father plays over the FATHER's picture, not the subject listening** ("for this part you need
  to use his father's, not his overlay"): when the words are about someone we have a photo of, the photo wins the cover.
- (same) **Caption colour MIX, third time asked** ("a lot of coloured captions, not just one colour caption, like I've told
  you before"): count it in QA: 37 of 88 captions coloured (1 in 2.4) over all six accents, never one colour twice in a
  row unless it is one phrase split across two captions.
- (same) **Topaz jitter = the stabiliser's "Reduce jittery motions" passes = `tvai_stb ... reduce=N`**: he wants 2 ("just
  below three"), his own 2026-10-10 export log carries reduce=2; `workflows/topaz-iris.py --reduce 2` (default 0). Run
  it per shot (`--segments` at every shot start, `--no-enhance` for 1080p) on the 60 fps Stage A, where 25p repeats are
  exact copies for Chronos.
- (same) **Father photos through Higgsfield, his ask ("Topaz doesn't really do a good job of scaling pictures")**: what
  worked = `nano_banana_2_1` 4k, the soft photo as image 1 + "restore, keep EVERYTHING, use the other images ONLY for his
  facial features" (3 credits). What failed: (1) the plain `upscale_image` (bytedance 4k) left a soft ghost and drew
  letter-like marks by the eyes; (2) giving a YOUNG portrait older references aged him and reframed it 16:9 → restore a
  young photo with NO references and the source pre-cropped to the output aspect (5:4). Check every restore at full size
  for rewritten badges / faces (the regiment beret badge came back as a plausible winged badge: unverifiable, say so).
- (same) **Brief rule "nothing about his death" can be lifted by him for one card**: his opener note asked for "passed
  away"; the card states the date (28 OCTOBER 2026, checked in three outlets), never "yesterday" (false on publish day).
- (same) **The opener "motion graphic in my own style that originates from his head"** = a glow ring on the ear (tracked
  through the zoom-out: point → pivot + (p − pivot) / z), a glow line drawn down the frame edge that turns into the
  card's top rule (AW §5 glow bar), the lt_card NAME / hairline / gold line rising in under the caption line over a soft
  dark scrim (his white shirt behind it). `build/finish.py opener()`. PENDING HIS REVIEW.
- (same) **An over-exposed SD source under his AE grade turns orange and "painted"** (AMN09 360p stage light: cheek luma
  0.89, 7 % clipped): level it BEFORE the grade with exposure (`gain_level` 0.62), a slight soften against the PRE
  sharpen bands (`pre_blur` 1.6 px), desaturation (`sat_level` 0.45) + grain = the brief's "desaturated archive grade".
- (same) **Burned-in lower third on a full-bleed crop: the clean rows must FILL the frame**: LW's bar starts at row 912, so
  `content_y` [0, 905] needs scale >= 1920 / 905 = 2.12 (at 1.9 the clamp centred and showed the bar). And a head lock
  that would drop a high face toward the caption line by mirror-filling the TOP band reflects the top of his head into
  it: never `expose_top` on a face whose crown is near the frame top (rejected sheet `proof/stageA_sheet_exposetop.jpg`).
- (same) **The trial engine's caption turbulence field is 60 s long** (`aw_render.TURB['dur']`): a 61.7 s short crashed at
  61.2 s; lengthen it in the job's finish.py (`R.TURB['dur'] = ...`), never in the shared engine.
- (same, build) **Skin levelling, 4th build in a row: measure on the EXPORT, not only on test stills.** The finish test
  frames looked fine, the first export measured LW R/G 2.21 / LIFE 1.96-2.08 / WDY2 1.87 (his 1.50-1.70): sat_level LW
  0.55, LIFE 0.62, WDY2 0.75 + gamma 0.85, re-rendered as 3 frame ranges (`finish.py render --frames a:b`) and spliced
  (`build/splice_multi.py`), not a full re-render. Pink / red-lit sets (Loose Women, BBC theatre) need it most.
- (same, build) **Topaz per shot is measurable, so measure it**: `win/hold_scan.py` (runs of >= 3 identical frames the
  input did not have) + a high-pass wobble metric. Chronos + stabiliser evened every talking shot, but on a near-still
  listener (LW) and a handheld 29.97p crowd video (CP) it ADDED holds / wobble: those keep Stage A. A 29.97 source needs
  no interpolation for a 30 fps export at all.
- (same, his v1 note) **Under 60 s: HE picks the line, and he picked a MEANING cut, not the shortest tail.** Offered "my
  father. Understand him," (−1.7 s); he cut "because he just made me angry and fearful when he was around" (−3.9 s,
  57.77 s). Next time offer two or three candidate lines with their seconds, including mid-beat explanations, not one.
  A late cut re-renders cheaply in the code kit: picture = old frames minus the removed range, finish only from the last
  transition before the cut, splice (pin anything random-seeded by length, e.g. the caption turbulence field).

**2026-10-31 — "Why Everyone Underestimated Michael Jackson"** (`projects/mj-outthink-them/`, 9th code build): his locked
brief v3 → sequence PREVIEW (45.1 s) → his Tella 1 (letterbox the London footage, HD + Higgsfield parent photos, cut
"shrewd behind it all" and "girl is mine / publishing's mine", Eddie's colour follows Michael's voice, purple dip, Bashir
lip sync, transitions + zooms "you know my rules") → built and DELIVERED v1 ~17:40 (41.37 s, Final Renders + Exports,
REPORT.md). At his review.
- **A Tella on a preview records the preview's SOUND too**: the transcript interleaves the clip's words with his notes. The
  preview's burned tag (beat · source · in-point / preview seconds) read off the Tella frames at 1, 2 and 4 per second
  (`brief/tella/f/labels*.png`) maps every Tella second to a preview frame, so each "this" resolves to an exact moment.
  Keep the tag on every sequence preview.
- **"Fade the colours when he's pretending to be Michael"**: an impressionist's voices separate by pitch + the story
  (`win/pitch.py`: Eddie's own 80-130 Hz; his Michael 140-250, his Paul 180-400). Saturation keys on the line cuts with
  0.2 s fades (faded = 0.22, not grey), and the zoom as chained KEYS in one layer (push-in, +0.04 pull-back per Michael
  line; `finish.py z_at` 'keys'): no reset across the same-camera jump cuts.
- **A 115 px face in a 640x358 stage video cannot take a hard head lock**: the track noise (10-17 Proteus px) shakes the
  picture. Gaussian on the nose track (sigma 6 source frames, `build/smooth_track.py`) keeps the follow; a letterboxed
  lock clamps to the BAND, not the frame (`stage_a.py band_clamp`).
- **Caption base when the talkers' sources frame the head high** (Eddie / Matt / Bashir: the cover clamp leaves lips at
  y720-850): raise the ONE base inside his y940-1130 (`caption_shift` −85 → ~y950-1000) and move the letterboxes and
  photos up to it; a finish-side `lift` (90 px) moves a letterboxed source without re-rendering Stage A / Topaz.
- **An HD interview frame cropped 9:16 is an extreme close-up once letterboxed** (Katherine cut at the eyebrows): crop the
  WIDE frame instead (logo and background photo frames out), upscale that (Higgsfield 4K, 2 credits) and band it.
- **Whisper invents grammar at a joint** ("He's / There's two sides to him" after "lipstick", "going to", "are you",
  "can" for "do"): settle every caption word with forced-alignment hypotheses (`win/fa_hyp.py`) + windowed Whisper on the
  source, and prove the joint with a 5 ms strip (the "he's" scored 0.08: it was the /t/ aspiration of "two").
- **"His lips are not synced" on a question asked off camera**: measure the bilabials (`win/plosive_check.py`, fps-aware):
  in sync within a frame on 7 events (no slip). The interviewer's voice over the subject's closed mouth is what reads as
  unsynced; say so in the report rather than slipping a synced source.
- **One 8 GB card, four sessions**: wait on the holder's pid with a background until-loop (+ ≥ 4.5 GB free), let the parent
  order the queue, run Topaz + finish back to back, then send "card free". Chronos stuttered the near-still listener
  shot (Bashir's question): keep Stage A there (`win/hold_scan.py`), Patrick's rule held.
- (same, my QA after v1) **Scan the FILE for silences, every build**: a 0.56 s room-tone pause sat inside Eddie's last line
  because wav2vec2 stretched "that's" over it (the third stretched word in two days: Patrick's "And", this job's payoff
  "that"), so the piece never split at the pause. A 10 ms RMS scan at 22 dB under speech (> 0.25 s runs) found it (0.66 s)
  and proves it gone in v2. Fix = measured OVERRIDE + EDGES in seq/edl.py, then the late-cut recipe (picture minus the
  frames, finish from the zoom group's changed key only, splice). Whisper's segment gaps in a re-ASR are the cheap tell.

- 2026-10-31 (Conrad Murray "didn't kill MJ", `projects/conrad-murray-didnt-kill-mj/`, his Tella on my SEQUENCE PREVIEW):
  **a brief written from YouTube captions doesn't know who speaks.** The brief gave "None. None. Absolutely nothing." to
  Murray; a two-speaker voice match on the same recording (`win/who.py`: MFCC GMMs trained on known Hayes / known Murray
  speech, LLR per word) showed Murray "None." / Hayes "None? Absolutely nothing?" / Murray "Nothing." Run it on every
  interview exchange the brief attributes; lips can't settle it when the broadcaster laid a reaction shot under the line.
- (same) **"If the camera shot is not actually at him it's not worth it, keep it at the reporter"** (his Tella): never put
  a silent listening shot of the subject under the subject's own words ("he's not speaking but he's speaking, the viewer
  will be confused"); the interviewer on screen is right, and a wide two-shot avoids a same-camera jump between two of her
  close-ups. The reverse (the subject listening under the interviewer's words) is fine (B1 hook).
- (same) **A level dip is not a word edge.** My "Jackson" edge (9:58.72) came from a dip in the level strip: it was the
  /k/-/s/ closure INSIDE the name, and the ASR join test "heard" Jackson anyway (it fills names in). He heard "Jacks-".
  Find edges with wav2vec2 CHARACTER alignment + the spectral centroid (s = 3-5 kHz, n = ~1 kHz) before trusting a dip.
- (same) **Letterbox = his answer for low-quality sources, per shot** (360p courtroom, CNN 720p Katherine), and they
  ZOOM IN while the 60 Minutes HD parts ZOOM OUT ("this is too zoomed in already"). Build the band from the source's
  CLEAN rows only (top + content_y * scale), so a burned-in lower third can't enter it, and set the band top so the top
  glow bar is still below y200 at the END of the push (a 1.16 push moved it from 230 to 173).
- (same) **Labels = lower thirds from the BOTTOM with "a little nice animation integrated with my AW style"**: the card's
  rule as his glow bar drawing out from the centre, the name rising, the role/year following (`finish.py lower_thirds`).
- (same) **His height, measured per shot, not per camera**: the mouth corners must sit at <= 950 (listening), 920 (talking)
  or 890 (a subject who opens wide), the caption block being y~1020-1070 (`win/shot_y.py`); one height per same-camera
  run (head steady across cuts), the most-lifted one. When a lift exposes the bottom, fill it with the blurred REAL bottom
  edge stretched down and darkened (`stage_a.soft_fill`): the Motion-Tile mirror drew a collar "V" and, blurred, his lips.
- (same) **Skin levelled per camera SETUP, not per file**: Hayes and Murray share the 60M file but measured R/G 2.17 vs
  2.7-2.8 under his grade; `sat_level` keyed by setup (M60 0.46 + gamma 0.85, H60 0.55, M911 0.72, H911 0.85) -> 1.5-1.7.
- (same) **Purple added to the caption styles** (his Tella: "white and purple"): his "pink" is already violet-magenta
  (#9D10C0 -> #DE64F1), so purple = a blue-violet (#5C28D6 -> #B08CFF) to read apart from it.
- (same) **Write the catalog pass BEFORE Stage A** (it was written during the build here; it changed nothing, but the rule
  is before the first edit).
- (same) **YouTube: one bot check (HTTP 429) cleared on a plain retry 3 min later; subtitle requests kept 429ing**:
  download video and subs separately so a sub error never aborts the video.
- (same, build) **Topaz on a SHARED GPU can take hours** (the per-shot stb + Chronos pass ran 7 of 49 segments in 25 min
  while another session's finish render held the card). For tripod interviews the head lock already steadies; the 25p
  cadence can be evened IN Stage A with the engine's Horn-Schunck flow in-betweens (`stage_a.interp_frame`, flows cached
  per frame pair, ~2 fps). **Never interpolate across a source cut**: a flow blend of Hayes into Murray made a warped frame
  at two cuts inside the 911 clip (final QA, frame by frame); detect the cut by the frame difference and hold the shot's own
  frame (and its head-lock anchor).
- (same, QA) **`fps=1` contact sheets sample the LAST frame of each second (k + 0.47 s)**: "9 s" showing Murray was 9.47,
  after the 9.43 cut. Pull exact frames by number (`select=eq(n,…)`) before chasing a "wrong picture".
- (same, audio) **A whispered answer can vanish under a transition swish's pre-roll** (Murray's 2nd "Yes", RMS -33 dB vs
  ~-13 dB speech): the final-mix re-ASR caught it. Fix = that piece +8 dB and the swish STARTING on the cut; a label that
  enters with a transition shares its swish. Re-ASR the final mix every time; ASR in long windows drops quiet short words
  from context, so confirm a "missing" word in an isolated window before changing anything.
- (same, his note on v2) **Labels go at the BOTTOM** (README § 8, memory feedback-labels-at-bottom): v3 moved the four
  name cards from y0 230 to y0 1270 (London: y0 1385, on the twin fill under its band) and re-rendered ONLY the card
  frame ranges (`finish.py render --frames`, `build/splice_multi.py`). And **`caption_shift` is positive-UP**
  (`finish.py` samples pre(y + s)): my −85 meant to raise the line moved it DOWN to ~y1135; measure the caption text rows
  on a test still after ANY shift change (white-pixel rows), never trust the sign from memory.
- (same, v3) **`build/splice_multi.py` / `splice_ranges.py` darkened every frame ~4-5 luma levels per pass**: the raw
  yuv420p writer had no input range, so ffmpeg range-converted on the way in (63.8 → 60.2). Caught only because the
  v2 → v3 frame diff showed EVERY frame changed, not just the card windows. Fix: `-color_range tv -colorspace bt709`
  BEFORE `-f rawvideo -i -` in the writer (patched in mj-outthink-them; every other job's kit copy still has it). After
  any splice, diff old vs new frame by frame: only the replaced ranges may change.
- 2026-10-31 (Conrad Murray, HIS REVIEW 1 of v1) — lesson → change → file:
  (1) **NEVER lift footage to keep captions under the lips**: "I haven't set anything in stone that the captions will always
  be below the lips … drag this footage down so the captions are on his nose … no need to forcefully move the footage
  upwards and have these weird-ass artifacts … log this into the lessons". My per-shot lifts (`win/shot_y.py`, up to
  600 px) + the stretched `soft_fill` read as artifacts → every full-bleed face back to its natural framing, nothing exposed
  (`build/make_timeline.py`: Y_override / expose_bottom cleared, shot_y off). This SUPERSEDES the 10-31 "his height,
  measured per shot" lesson above for full-bleed shots.
  (2) **Letterbox: the caption sits ON the person** ("move this whole letterbox video down so that this caption appears on
  his tie"): band tops 395 (Shafer) / 330 (Katherine), not up near the top with the caption in the empty fill under it.
  (3) **"Higher fps footage with the same pixelation" = no real upscale**: the 720p CBS verdict had only the flow
  in-betweens; Proteus x2 on it (`renders/VERD_prob2_35.mov`, scale 1.35 = the same 2.7x). Every sub-1080p source gets a
  Proteus pass, not just the 360p ones.
  (4) **A letterbox band must start on the first REAL row**: the CNN Katherine source carries 28 black rows on top, so the
  glow bar floated above a black strip ("the white line is not even on the border of the video"); measure the black rows
  (content_y) before building a band.
  (5) **If footage is dragged down and exposes black**: his white glow line on the picture edge + blurred fill, never black.
- (2026-11-01, his note on v3) **wav2vec2 hypothesis scoring is NOT an ear on an impressionist's voice**: on Eddie's
  falsetto Michael / Paul lines it picked "HE said", "how DO you" and "and MY BOY" — all three wrong ("YOU said", "how
  COULD you", "and THAT MF"). It favours the shorter / smaller-phoneme reading and never sees slurred swears. When the
  Whisper windows disagree on a function word or a mumble in an impression, list the open words in the PREVIEW message
  for his ear (he hears it in the sequence preview anyway) instead of settling them silently; caption-only fixes then
  cost one caption re-render + one short finish range, not a re-cut.
- 2026-11-04 (Harry Diana Photos, the first non-Jackson mega-celebrity + the FIRST Short shipping the subscribe CTA) —
  lesson → change → file:
  (1) **The CTA in a code build = an export pass, not per-frame Python:** `projects/harry-diana-photos/build/export_cta.py`
  takes the 60 fps finish → fps=30, overlays `aw-cta-mid-30.mov` (ProRes 4444, straight alpha) at each timeline
  `cta.mid` time, concat-appends `aw-cta-end-30.mov` after the last frame (hard cut), muxes `mix.wav` (`build/mix.py`
  now places the mid / end cue WAVs and pads 4.0 s). One ffmpeg pass, QA as export.py. Copy it into the next kit.
  (2) **His Tella can reverse a locked brief's hard rule** (children in O2/O5/O6 vs the brief's rule 5): put each
  conflict to him with a default, never decide silently; his "Yes, defaults" then covers it. "Her injured" / "the back
  of her head" are crash photos by definition: the defaults were the ambulance (Diana never visible) and the PRE-crash
  Ritz photo.
  (3) **WhisperX source words at HIS cut edges get dropped by the midpoint rule** ("The pictures", "dead?", "of her",
  "the wet"): re-ASR his A1 alone at every edited join (`win/snip_his.py`) and insert what he kept, before captions.
  (4) **A 720p face source gets Proteus x2 on the source excerpt** (Conrad note 3) — `build/topaz_src.py` → the excerpt
  as its own source (t = 0 at its start, scale halved), re-track only those shots, merge into track.raw.json, re-smooth.
  (5) **Kit gotchas:** `stage_a.py render` dies at frame 0 (broken pipe) if `renders/dialogue.wav` does not exist yet;
  `captions/render_caps.py` needs `--with fonttools --with scipy --with opencv-python-headless` under uv.
- 2026-11-04 (Harry Diana Photos, HIS REVIEW 1 of v1) — lesson → change → file:
  (1) **The Road to 1M end screen is REJECTED** ("looks absolutely horrendous and cheap ... skip this until you come up with
  a better one"): no subscribe end screen on AW Shorts until a NEW design is approved; end on a picture fade instead. The
  two mid prompts stay (his times on this one: 21 s and 35 s of a 41.6 s Short). → `timeline cta.end False`,
  `export_cta.py` (end optional), README § 12 to be updated by the CTA owner.
  (2) ~~**Zooms: "a smooth, subtle zoom IN which looks elegant ... the curve is too strong ... too poppy"**: the measured AW
  front-loaded table (35 % of the move in the first 10 %) reads as a pop on Shorts. → every block one push-in ~4 %/s
  (max 8 %), sine ease in-out, no alternating pull-outs (`finish.py zoom_curve: 'ease'`, `make_timeline.py`).~~
  **SUPERSEDED by his review 2 (below): WRONG diagnosis. The table is his; the pops were v1's pull-outs. Never sine-ease.**
  (3) **"Why is the camera wiggling so much"**: a per-frame head lock (even sigma-3 smoothed) shows tracker noise as wiggle.
  → one anchor per shot (median nose), a sigma-12 slow follow only where the head really travels (`build/smooth_track.py`).
  (4) **No sub-0.5 s shot between a reverse and an overlay** ("this Harry bit, two milliseconds"): extend the reverse
  (0.8x) and cut straight into the overlay when the speaker starts.
- 2026-11-04 (Harry Diana Photos, HIS REVIEW 2 of v2, text) — lesson → change → file:
  (1) **The AW zoom is a TRANSITION zoom** ("it starts strong, it loses its intensity, but it picks up its intensity at the
  end of the shot ... directly goes into the next clip ... the next clip will have the same intensity"). Measured frame by
  frame on his ABW6 03 / ABW8 34 / ABW8 39 / Martin Final (`projects/harry-diana-photos/win/his_zoom.py`, calibrated on a
  render with known zooms, ±1–2 %): start +30..+65 %/s, middle +2..+9 %/s, end +15..+30 %/s, ~80 % push-ins, pull-outs
  only in runs. ~~and the zoom restarts at 1.00 on EVERY cut (4 of 4 same-camera joints)~~ (WRONG, see review 3). →
  README § 3 (transition-zoom table); one push-in per shot change on the table, v1's depths, shots < ~1.1 s capped at a ~45 %/s start; `win/zoom_gate.py`
  checks a render (all IN, no flips). Review 1's "too poppy" was v1's 8 pull-outs, NOT the curve: read a review against
  the measured numbers before changing a measured rule.
  (2) **Check an overlay clip's OWN camera move before zooming it**: Harry's AP ambulance zooms +92 % by itself, so ours on
  top made +50 % in under a second. → `his_zoom.py <clip>`; a clip that moves gets a hold.
  (3) **"Topaz artifacts" were his GRADE on a smooth upscale**: the raw Topaz / Proteus files and the stage-A picture
  are clean; the PRE bands (Unsharp 40 r25 + BCC Unsharp 20 r30, a clarity boost) ring dark around edges and crush dim
  1997 crowds into black blobs. A pre-blur cannot reach a radius-25 band. → `finish.py` timeline `pre_sharp`
  {shot / setup: k}: archive overlays + a 4K still at 0.25 (+ gamma_level 0.85, not on a night still, + grain), Proteus
  720p faces at 0.5; picked from test frames (`work/v3test/cmp_ps_*.png`). Test every archive overlay through the FINISH
  before calling an upscale good.
  (4) **Long shots keep his SPEEDS, not his table's proportions**: on his 4–9 s shots the start (~+40 %/s) and the pick-up
  into the cut (+15..+30 %/s) are the same as on short ones; the table stretched over 4 s ends at ~11 %/s. → `finish.py
  long_curve` (start burst + end burst + drift, e^-t/0.15 s) above 2.5 s, where it meets the table within ~2 %;
  `win/zoom_paper.py` checks every cut on paper before a render.
- 2026-11-04 (Harry Diana Photos, HIS REVIEW 3 of v3, text) — lesson → change → file:
  (1) **Same person, same camera = ONE zoom layer, across every jump cut** ("you will not introduce a new zoom layer on it
  ... it just looks weird if we're zooming in and then we zoom out and then zoom again ... when the shot changes to another
  person or to an overlay, that's when you introduce another zoom layer, not when they finish their sentence"). v3 had
  restarted the zoom at Harry's "yep" (2.53 s) and at 27.2 / 27.9 / 32.63 on the strength of 4 size steps measured on his
  renders: a measurement is not his rule when he says otherwise. → `make_timeline.py` groups a same-source + same-setup
  face run into one zoom (as v1/v2 did), README § 3 corrected.
- 2026-11-07 (Jermaine jealous, HIS REVIEW 1 of the raw cut, Tella) — lesson → change → file:
  (1) **One Short, one topic.** He deleted the approved opening (the "Word to the Badd" skin questions + the phone calls): "it was just going all over the place ... if we just have this one topic ... and we build on that". The script was locked and approved, and the sequence still showed him what the script could not. → new sequence `Jermaine Jealous - raw cut` (his clips + two bits on the one topic), `projects/jermaine-mocked-skin/BRIEF.md` § HIS REVIEW 1.
  (2) **Measure every source at intake, not just the words:** loudness AND stereo phase per line. The official UCLA upload sits at −47 LUFS (26 dB under everything else, line 9 was close to inaudible, I flagged "not level-matched" without measuring). The detail's NBC Today lines are phase-inverted (L/R correlation −0.93, also in their 2.34M Short): the mono sum loses 10 dB, including on a one-speaker phone. An "official" source is not automatically the better audio. → baked gain / left-channel mezzanines in `seq_src/`, per-line LUFS and correlation checked on the rebuilt timeline audio.
  (3) **The detail stitches interviews.** Its Jermaine "In His Own Words" cut joins the 1991 NBC Today answer to a later appearance (set reads as Snoop Dogg's GGN), and the Word to the Badd interviewer lines are a third source. Grep the full interview before calling something one answer, and tell him.

## 2026-11-07 What Michael Jackson Showed His Mother, Tella 1 (`projects/mj-showed-his-mother/`)
- A bit with bad, far-away audio is out however strong its words ("the audio is very bad... we will have to compensate with video overlays"): he cut the fire inspector (640x480, audio over a still) and Tito's podcast audio. Change: picks now need high video AND audio quality from a first-party voice: family, the subject, or an on-camera eyewitness. File: this entry, BRIEF § TELLA 1.
- Search the local long docs by keyword before going to YouTube: 26 local files scanned with small.en in minutes, and `The Michael Jackson Interview TAKE TWO` gave Karen Faye on camera ("The whole top of his head caught fire right in front of my eyes") plus real ambulance and hospital video. Scan script: `projects/mj-showed-his-mother/win/scan_all.py`.
- He re-cuts tight: the 58 s script became 33 s by his hand. Expect it; show new bits as a v2 sequence beside his cut, not over it.
- A line he remembers can come from an earlier draft: "settled for a million dollars" was in script v2 and dropped in v3. Check earlier versions when he recalls a bit.
- Overlays: Michael "looking absurd" over the plastic-surgery question, not a normal-looking freeze; a silent listening shot of the person being asked over the question.

## 2026-11-08 What Michael Jackson Showed His Mother, build (`projects/mj-showed-his-mother/`)
- 60 Minutes Australia (Katherine) goes orange under his grade: sat_level alone doesn't fix it. Pre-grade tint R×0.80 + sat 0.66 gave skin sat 0.59-0.61, R/G 1.58-1.74; R×0.76 overshot to grey with purple lips.
- A pre-grade lift on dark archive turns it milky: the fire went unreadable teal with gamma 0.7. Keep the blacks, and leave the crop near full height: a tight box on old footage is a soft blob.
- A very short shot between two transitions is never clear: Michael's 1.27 s line sat between a cyan and a purple. Make one side a hard cut.
- Check the CTA pill against the zoomed face: under a push-in Katherine's lips reached y1400 and the pill sat on them. Moved it to the next overlay.
- Settle a disputed word by running several models and beams on the slice AND reading the level strip: "like it was a million" came from large-v3 beam 5 only (10 of 12 runs said "like a million", and the strip shows silence where "it was" would sit). Never pick a word from one pass.
- Real footage exists more often than a still: he asked for a stretcher picture and the O2 still; Take Two and a 4K upscale had both as video. Report it as a swap he can reverse.

## 2026-11-08 What Michael Jackson Showed His Mother v2 (his note on v1: no head tracking, jittery, not native 60)
- A kit copied from another Short carries that Short's decisions: Ronaldo's "no Topaz, no 60 fps" and its smooth_track STATIC (one median anchor = no head lock) went into this build unseen. Every AW code build: per-frame head lock on speaker shots, then his Topaz recipe (stabiliser on faces: it is what makes it loose, never a rigid final), Chronos replacing duplicates, 60 fps export. Change: BUILD template rule; check `smooth_track` STATIC and `cover_clamp` before any render.
- Measure the head on the DELIVERED file before calling it locked (`projects/mj-showed-his-mother/win/head_measure.py`); his own finals measure 0.6-4.5 px frame to frame, 20-200 px range per second.
- Smoothness has a number: % near-duplicate frames per shot (`win/smooth_check.py`); 0 % on every moving shot after Chronos.

## 2026-11-09 Why Justin Bieber Walked Off His Own Stage (his Tella 2 on the v2 overlays: "random overlays", "he looks very happy")
- An overlay must SHOW what its line says, at the moment it happens: a pretty still of the same night is wrong when the line says he stormed off (he looks happy in it). He called the quality fine and the selection random. Change: v3 replaced both B2 stills with the real walk-off video, re-timed to the word "stormed" (BRIEF.md "V3"). Rule for every AW build: write "what does this line show" next to each overlay row before sourcing, and check the base picture first, because it may already hold the moment and the overlay hides it.
- Do not slow a shot he already liked: slowing the club footage in B5 was his own earlier ask, and he rejected it on seeing it ("not a good move, period"). A slow-motion or warp treatment is shown to him as a test on one clip, not laid across the beat.
- Read the live sequence before cloning or diffing: he edits v2 after recording (stills extended to the cuts, one ended 9 ms past a cut = a one-frame flash). `premiere/cmp_sn.py` diffs a live readback against a snapshot.
- Sources: a photo of the event with the wanted expression may not exist; check the footage already in the cut before promising one. All moving pictures of the Oslo walk-off are the same 720p phone video.

## 2026-11-09 Why Michael Jackson's Son Had To Step Outside (his Tella on the raw cut, then "approved")
- He marks overlay slots by dragging the face clips up to V2 on my sequence and talks through them with the playhead on each slot; the timeline timecode in his recording is the map ("here" = tc 2:28-4:10). Read the live sequence before touching anything: he had also tightened B1 and B3 by 0.2 s and 0.27 s and deleted my B3 cover. Change: overlays went on V3 over his V2 slot clips, verified by a before/after snapshot that every other clip was untouched (`premiere/overlays.jsx.tmpl`, `run_overlays.py`).
- "This is wrong" was my on-set Prince cover on "in his hair and makeup": the overlay has to show what the line SAYS (Jaafar in the makeup chair), not a good adjacent shot. Same rule as the Bieber Tella above.
- When the line names a place or event ("Madison Square Garden right before 9/11"), the overlay is footage of THAT show: "Prince is defining it".
- His tighten floor on a grief line is about 0.2 s: pauses of 0.2-0.27 s that my standard tighten kept (min_remove 0.13 with the lead/tail margins) were cut by him. Next MJ build: tighten to leave pauses <= 0.15 s, keeping the last line's hitches.
- "Find sharper" order that worked: his E: drive first (a 2001 MSG file: 4:3 SD in a 1080p pillarbox), then YouTube fan "4K upscale" uploads, H.264 only (1440x1080), judged on a 9:16 crop contact sheet. A shot detector at 0.25 misses soft cuts: use 0.10 and look at start/middle/end of every candidate shot.
- The only hair-and-makeup footage in the official BTS is 1.56 s: I stretched it to 0.84x to fill his 1.7 s slot and said so. His earlier Bieber verdict was that slow-motion across a beat is not welcome ("not a good move"); a stretch like this is shown as one test, not a style.
- ABC's Prince panel in the split screen is 223-309 px wide: a 9:16 crop magnifies it 3.5-4.8x. The overlays cover most of B1's end, but B3-B5 still show the panel.
- Code build after "start the actual render" (delivered 2026-11-09). **The builder repeated the Janet v1 caption mistake.** It set `caption_shift` -120 to clear the one low close-up (P8: lips at y1090-1100), which put the captions on the chest for 80 % of the Short. I caught it on the Phase 1 frames and set it back to -10 (his ~y1060). P8 carries the line across the mouth, per his own rule. Change: every builder brief now states the caption base outright (`caption_shift` -10 unless he says otherwise) and says not to derive it from the lowest lips.
- **A split-screen panel crop that must exclude neighbours (minors here) has no vertical slack.** When the window height equals the panel height, the head lock can only be horizontal, and Topaz's stabiliser fights the lock (x range 73-204 px against 16-88 px without it): drop the stabiliser on clamped shots. Check: `build/clamp_check.py` (every frame's window plus the 0.5 px bilinear tap).
- **Kit trap:** `render_chunks.sh` reads `renders/caps_capcut.mov`; a job whose captions pass writes to `captions/` renders with NO captions and raises no error. Check one finish frame for captions before trusting a full render.
- Overlay sources were taken at their best version without being asked: Billie Jean from the 4K VP9 original, MSG from the 2880x2160 original, and the makeup shot slowed with Chronos instead of duplicated frames. `--download-sections` 403s on 4K itags, so download the full file instead.

## 2026-11-09 Why Justin Bieber Walked Off His Own Stage, code build from his v3 (delivered, his review pending)
- **A transition is part of the shot it lands on.** My BUILD put a cyan (Gaussian 50 -> 0 over 0.7 s) on a 0.6 s Dr. Amen shot, so the shot was soft end to end. Caught on the Phase 1 frames and changed to green. Change: when a BUILD assigns transition colours, any shot shorter than ~0.8 s after the cut gets purple or green, never cyan.
- **Measure jump-cut hops by image registration, not the face detector.** The YuNet nose read 15-25 px. ECC on an eyes+nose crop (last frame of piece A against the first of piece B) read 5-19 px. A constant pin offset on the later piece, carried down the chain, brought every same-person cut to <= 1 px. Tools: the builder's `proof/r2/hops_*.txt` and blends.
- **Lip sync is proven by a chain, because mouth-vs-audio correlation fails on head-locked footage** (the builder got lags of -8 to +0, r 0.27). The chain:
  1. Final audio against source audio at his in-points: +4 ms on every face piece.
  2. Stage A frame against the source frame his in-point predicts (ORB affine + MAD over i-2..i+2): 0 +- 0.3 source frames.
  3. Final against Stage A frame identity: +-0.5 frame at 60 fps.
  A near-still speaker (Dr. Amen) cannot be resolved by any method; he goes through the same path. Tools: `projects/bieber-walked-off-stage/win/sync_vs_source.py`, `sync_chain.py`, `sync_frames.py`.
- **Re-ASR flagged a partial word in his own cut.** The tail of "nineteen" survives at his in-point (12.246; "to" starts at 12.533), so the re-ASR hears "19" where the caption says "to". The caption follows his words; it is flagged to him rather than changed.
- **Kit bug, fixed:** `build/topaz_v2.py --redo --only X` rewrote every UNtargeted segment as a passthrough, twice wiping O1/O2's Topaz. Fixed here and in the MJ kit; `mj-son-step-outside/build/topaz_v2.py` still has the old line.

## 2026-11-12 Harry Potter Thought Snape HATED Him, raw cut v2 → v3 (`projects/harry-potter-prank/`)
- **His note on v2 (screenshot at 45:08):** "from 28 ish second onwards it doesn't even fit with the story alan rickman is talking about something else".
- **Lesson: a stitched line from another speaker has to be set up by the beat before it.** Rickman's lines ("this was their life, from 12 to 22", "how dare he be dancing as well as the New York dancers") came straight after the fart-machine reveal. Nothing said who "him" was or what musical he meant, so they read as a different topic. The pick looked right because the source joined them, but the podcast's own context (Horowitz introducing the clip) wasn't in our cut.
  - Change: the back half now runs in story order, each line answering the last. Dan: "I think he saw that I really wanted to … work at it" → "he came to every piece of stage work I ever did" → Rickman: "Huge pride to go and see him in the musical" → Dan: "I'm so, so lucky".
  - The line that still needed context ("how dare he be dancing…") is out. File: `projects/harry-potter-prank/premiere/build_place_v3.py`.
- **Lesson: "he" after a different man's name reads as that man.** The prank beat ends on "Michael Gambon … pressing it", so Dan's next "he saw…" would read as Gambon.
  - Change: picture-only V2 cover of Rickman LISTENING (the 2015 clip during the interviewer's question, mouth closed) over Dan's first 5.5 s, so the face tells the viewer who "he" is.
- **Lesson: he tightens the raw cut himself before sending notes.** v2 came back with 21 clips, the prank pauses cut, and B6 moved from 32.7 to 28.3 s; "28 ish" was his own marker.
  - Change: before rebuilding, read his LIVE sequence. Build the new version as a clone of his sequence (`clone_v3.js`) so his cuts survive exactly, and replace only the part he named.

## 2026-11-12 Hagrid Was Never Real, raw cut (`projects/harry-potter-idea3/`), dropped
- **His note:** "its horrendous not upload material at all its just 2 topics thats it nothing special either you find
  better moments to make a proper story or drop this idea".
- **Lesson: two facts in one voice are two topics, not a story.** The cut ran two halves:
  - a reveal ("a rugby player … with a giant, sort of fake rubber Hagrid head");
  - a reboot judgment ("the exact same costume … what's the point?").
  Each one was proven, but nothing carried from one to the other and nothing landed a feeling. Strong Instagram proof for
  the reveal (1.4M shares) didn't rescue the shape.
  - Change: PITCH-CHECKLIST §4 now asks for the arc written as one line (setup → turn → ending). If it reads as
    "fact A + fact B", it fails Shape.
- **Lesson: the pitch's own ⚠️ rows were the ones that killed it.** Shape and ending (a judgment, no warmth) and the
  314K competitor's join were both named before the build.
- **Lesson: a browser JS call that times out keeps running in the page.** My 8-fetch Instagram loop timed out at 45 s on
  my side, and I started a second one on top of it: up to about 17 `/p/` fetches, then a 429 on his account. That broke
  the no-loops rule.
  - Change: never relaunch after a timeout; read the first run's state. After a 429, no Instagram until the next day.
- **Process rule (mine, not his words):** an idea whose Shape or ending row is ⚠️ gets its arc fixed in text before
  anything is sourced or built.


## 2026-11-12: a pick that passed every gate I could run still got "not getting the vibe" (Beyoncé's mother, fake-pregnancy rumor)
- **Lesson:** gates I can run alone (facts, sources, freshness, real comments, shape, cold reads) don't predict his vibe call.
  The one gate that was missing, his Instagram-proof first filter (blocked by 429 all night), is the one built on his own
  method.
- **Change made:** the research session logs it as a kill and won't present a non-MJ pick again without Instagram proof
  unless he asks.
- **File:** `research/aw-pick-2026-11-12.md`, `projects/beyonce-what-they-didnt-know/PITCH.md`.

## 2026-11-12 ~23:35: the VMA Bolt-format pick, killed on its ending
- **Lesson:** "if there's no good video or ending we're not making it." A pick whose payoff exists only at 336-480p (MTV
  scrubbed the 2009 VMA hand-over) is dead, even with clean audio and an HD first half. Photos under audio don't count.
- **Change made:** the Bolt-format search restarts as a blend of Bolt's story shape and his IG beat mining, and every
  candidate must show its ENDING in real >= 720p before it is scripted.
- **File:** `research/bolt-format-test-2026-11-12.md` § Round 2, `projects/vma-her-moment/PITCH.md` (killed).
- 2026-11-13 (Jermaine Jealous, full build from his Tella 2) — lesson → change → file:
  (1) **When he names the original show, source the original, never the compiler's copy.** The detail's GGN lines sat over childhood b-roll we had
  to hide; SnoopDoggTV's 2014 upload has Jermaine on camera, in sync, so the overlay count dropped. It carries a burned-in ticker (y ≥ 958): every
  window clamps above it. → `projects/jermaine-mocked-skin/BUILD.md` § 2, `sources_v4.json`.
  (2) **Recognisable beats clean:** a 1080p crowd scene where Michael hides under umbrellas fails the overlay bar; a 360p shot where you SEE him
  (sunglasses, waving) passes when letterboxed. Children in a fan crowd fail the minors rule too. → O3 pick in `SOURCING-v4.md`.
  (3) **Telecined 1991 NTSC footage** needs its repeated frames dropped from the ORIGINAL window, re-timed to the unique rate, then Chronos;
  holding frames does nothing (`build/stage_a.py` `_ulist`). A per-shot skin fix by channel gain turns neutrals green: desaturate skin hues only
  (`finish.py` `skin_sat`) and match the shirt/backdrop hue to the same set's other shots.
- 2026-11-13 (Jermaine Jealous, HIS REVIEW 3 of the delivered Short) — lesson → change → file:
  (1) **A family line needs the family on screen.** "Michael comes from a family" over Joe + Jermaine at a courthouse read as wrong; he wants the
  whole family in one frame (Randy, La Toya, Janet, Tito, Michael, Katherine, Marlon...), a still is fine. A partial group does not carry "family".
  (2) **An overlay must make sense at its crop.** "When he hurts, we hurt" over a letterboxed SD frame that showed half of Michael's face: rejected.
  The emotion needs a readable face (his fallback: Michael tearing up / wiping tears, a still is fine).
  (3) **A wide two-shot is centred on the speaker** even when a burned-in band forces a tighter window: take the tighter window.
  → `projects/jermaine-mocked-skin/BRIEF.md` § HIS REVIEW 3.
- **13 Nov, Amy Winehouse Grammy (Bolt format, 85 % narrator): REJECTED before the build** ("the amy winehouse short is absolute garbage its not gonna get even 10k views"). The pick sat at the bar (centre ~70K vs a
  6-19K non-MJ base rate) and was still taken to a raw cut. Change: a non-MJ idea whose honest centre is at or near the 60K floor is reported as "no pick"
  (the best runner-up in one line), never built. Narration over a non-MJ face carries no proof on AW. → `projects/amy-grammy-satellite/PITCH.md` § Verdict.

## 2026-11-14: MJ "Brother Saw Him AGAIN" (his cut + narrated Tella direction)
- **Max effort before ANY sequence:** v2 went out half-researched and he caught it ("have you done max effort?").
  → `MAX-EFFORT-GATE.md` (project root; CLAUDE.md § Rules; PITCH-CHECKLIST top). Every beat gets Instagram + Shorts proof,
  other tellings and voices are searched, variants are compared, the Fable advisor is called twice, and the FINAL version
  gets a cold read before he sees it.
- **Order:** research → the sequence in TEXT → his OK → the raw build in Premiere. "start it" after a research question
  means the research.
- **"Put these bits altogether in Premiere, I'll mix and match":** one raw-bits sequence with every candidate piece
  (sections + spares + covers). He edits it; we read back HIS edit and build from it exactly.
- **His overlay direction, as rules to reuse:**
  - letterbox overlays "not too zoomed out, very zoomed in but still letterboxed";
  - grey out a family member who has passed (Tito);
  - an elderly relative must be shown as she looks NOW, not in decade-old footage ("Katherine looks very young here");
  - a person who's talking on an overlay must be TALKING (check the mouth);
  - "slow it down and place it in the middle" for the hero Jaafar-as-Michael overlay;
  - the strongest look-alike film shot goes LAST (the Bad-tour head turn).
- **A subscribe CTA never sits on a death mention** (it was on Tito's "rest in peace"; moved to Kevin's question).
- **Silent Tella = audio failure**, not "no notes": he re-recorded with narration. Wait for it; don't build off a silent
  read.
- **His notes on r1-r4 (same day), lesson → change → file:**
  - r1 was finished from the PRE-Topaz picture: `render_chunks.sh` defaults to `STAGE=renders/stageA.mov` ("Topaz looks
    horrendous"). → Always run `STAGE=renders/stageT.mov bash build/render_chunks.sh`, and pre-upscale the sources 2x at
    native size before the head lock (`build/prep_up.py` + `apply_up.py`). → the job's `RUN.md`.
  - **A generative upscale must never touch a real person's face from a soft source.** The Higgsfield 4K `upscale_image` of a
    soft Instagram frame of Katherine "turned her into a completely different person"; the Topaz video upscale before it
    "didn't do anything". → r5 uses a real, sharp, RECENT photo found through Google / news coverage (with Colman Domingo,
    April 2026, Page Six / AOL), cropped to her, Lanczos 1.25x only (`proof/r5/source_vs_r5.jpg`). **He kept it ("Keep
    this photo") over the wheelchair alternatives (a La Toya video frame, older press photos).** Rule from now on:
    compare the face with the source at full size BEFORE the render. → `build/make_timeline.py` (O5) + memory
    `feedback-sourced-stills-must-be-hq`.
  - **A portrait photo with someone beside her becomes a portrait BOX**, not a 2x full-width crop: `finish.py` `box_x` (white
    glow line on all four edges, the blurred twin around it), sized so her face stays above the caption text (y 1039-1081)
    through the 1.22x push.

## 2026-11-14: Speed "His Mom Kicked Him Out" (his re-cut + Tella 2 + review r1; `projects/speed-kicked-out-three-peat/`)
His review of the first delivery (22:15), as lesson -> change -> file:
- **A letterboxed TWO-SHOT shows both people.** The AW § 4 band (picture at full band height, ~1060 px of the 1920 wide) cropped the Club Shay Shay wide to "so zoomed in we can't see any of the people".
  - Change: a wide that carries two people runs at FIT (the whole 16:9, his own Premiere 56.25 %) in a 607 px band, with the blurred twin at 3.3x filling the frame.
  - The earlier "very zoomed in but still letterboxed" note (MJ) stays right for single-subject overlays.
  - File: `build/make_timeline2.py` (WIDE band [658, 1266]).
- **A reaction shot is centred on the face.** Copying his Premiere framing of Shannon left the face cut at the frame edge.
  - Change: a static anchor on Shannon's nose, at y 760 so the source still covers the top.
  - File: `build/make_timeline2.py` (anchors / Y_override SHN).
- **Transitions are eased, and a match cut still gets one.**
  - The shake (44 px, 9-18 Hz, a 2-frame flash) "looks absolutely horrible". Change: a SUBTLE sway (13 px, 5-9 Hz) on an AE easy-ease envelope, plus an EXPOSURE FADE in and out on the same envelope (`finish.shake`).
  - The plain cuts between the 2024 / 2025 / 2026 podium shots ("plain clip switching which I don't like") now get an eased exposure fade (`finish.transitions` type 'expo').
- **Labels carry the caption FX stack** (Deep Glow + Bevel Alpha + Drop Shadows, Sharpen 80, no turbulence). A flat label "looks a bit separate from the video". File: `finish.lt_fx`.
- **The photo hunt that worked:**
  - His and his dad's OWN Instagram (originals fetched without cookies) beat the web.
  - The research session found a real Christmas photo of young Speed with his dad (~14-15). It is shown as a portrait card over its own blur, because its two faces sit too far apart for a band.
  - Faces were checked after every Higgsfield upscale.
- **Review 2 (22:40), lesson -> change -> file:**
  - **A head lock on a doubled-frame source judders.** The 2026 podium clip is a 30p broadcast doubled to 60p. The lock followed its stair-step and "jitters ... quite a lot" when he moves.
    - Smoothing the lock path alone made it WORSE (face jitter 24.6 -> 27.7). The picture itself still stair-steps, so a smooth lock moves against it.
    - Change: rebuild every duplicate frame by flow interpolation between the unique frames, and interpolate the lock anchor between the same frames (shot key `dedup`).
      - Unique-frame test: diff >= 25 % of the shot's p75 frame diff. A median threshold kept near-duplicates (64 of 86 "unique", jitter 16.4); p75 gives 46 of 86 and **10.0**, in line with the native-rate shots (11-12).
    - Rule: check a source's duplicate cadence before a head lock (`select` frame-diff pattern `|.|.`), and measure the finished face jitter (`build/jitter_measure.py`).
    - File: `build/stage_a.py` (`dedup`, `_unique_frames`; `track_smooth` stays for real tracking noise).
  - **Topaz Chronos-only can drop a tail frame.** S08 came back 75 of 76 frames, and the concat ran a frame short (2309).
    - Change: the per-part frame count is a gate. `topaz_speed.py` stops before the concat (and drops the stale stageT) on any short part.
    - Fix a short part by re-running it, or by cloning its tail frame under a transition.
  - **A band change moves its glow bar into the subscribe prompt.** Review 2's taller WIDE_A band, under its zoom push, carried the bottom bar from y1395 to y1477 across the prompt's 2.8 s, through the pill at `mid_dy` 0.
    - Change: `mid_dy` 160 (pill solid y1512-1593), under the bar per README § 12. The prompt is an export-time overlay, so only `export_cta.py` re-ran.
    - Rule: after any band or zoom change on a shot that carries a prompt, measure the bar's path over the prompt's span against the pill.
    - File: `build/make_timeline2.py` (`cta.mid_dy`).
  - **Topaz Iris on small faces reads "pasty AI-ish".** The wide at fit carried Iris.
    - Change, his option: the letterbox re-cut on Speed alone (Shannon out), 1.42x, band 560-1360, Chronos only, no Iris.
    - Rule: Iris only where a face is large in frame. A wide or a downscale gets no generative enhancement.
    - File: `build/make_timeline2.py` (WIDE_A / WIDE_B) + `build/topaz_speed.py` plan.

## oldman-good-sirius ("Was Oldman A Good Sirius?"), review 1 (Tella, 16 Nov 2026 ~02:45 PKT)
Resolved brief: `projects/oldman-good-sirius/review1/REVIEW1.md`. He re-cut the v6 raw cut himself before the guide: `review1/HIS-EDIT.md`. Lesson → change → file:
- **His cut: 48.98 s → 31.98 s.** He dropped the setup line ("if they ask me to sign a picture…"), opened on the claim ("I think my work is mediocre"), closed every pause and cut Radcliffe's fillers (17.8 → 11.1 s).
  - Reading (my inference, not his words): "too short" on v5 meant missing story, not seconds; the brief's ~30-34 s target was right.
  - Change: build on his edit as the cut. File: `review1/HIS-EDIT.md`.
- **A named PERSON gets an overlay of that person as himself, not his character.** "like Alan" → Alan Rickman from an interview, not Snape.
  - Change: the Snape slot becomes a Rickman interview shot. File: REVIEW1 § 2.2.
- **A spoken list of names gets small pictures sliding right → centre (easy-ease hold) → left, one after another.** "It's Hagrid. Maybe it's Ron." "It can slowly go out."
  - The animation spans cross clip edges ("we don't need to limit ourselves with these overlay blocks").
  - File: REVIEW1 § 2.3.
- **Punchline emphasis = one eased zoom IN on the setup words, then a zoom OUT on the laugh** ("heavy emphasis on the point"). File: REVIEW1 § 2.4.
- **A jump inside one long take gets a dip to black** "even though it's the same overlay". He uses it to cut talk he doesn't want "on for too long". File: REVIEW1 § 2.6.
- **Overlay picks: the character's dapper look over the prisoner look, "clear 4K preferably", slow motion stretched over the slot.** The 1920x800 scene pack fails "clear 4K". File: REVIEW1 § 2.1.

## 2026-11-16 · "The Dad Michael Never Had": his Tella walkthrough on the raw cut (lesson → change made → file)
- **A cut can't clip a word's final consonant.** "Regurgitate" was cut in the 30 ms gap before the word's final /t/ (a silent closure, then a soft release + vowel + release), and he heard it as "doesn't say it fully". → Out moved to the last release: 1206.107, +9 frames on his cut. A word's end is its last release burst, not the first quiet run; check the 3-8 kHz band and the pitch after every out. → `projects/mj-the-dad-he-never-had/BRIEF.md` N3, lanes/premiere/lab-notes.md 2026-11-15.
- **A pixelated archive photo under an interviewer's question gets swapped for the guest LISTENING** (2-3 s of him from the same interview, not talking), "so it looks like he's listening". → N6. A soft or corrupt photo is never the picture under a question when a listening shot exists.
- **Overlays in this channel default to the LETTERBOX format** (band + blurred twin + white glow bars): the still, the slow-motion, the movie scene, Katherine and his own child ending. Old SD footage gets its own gentler enhancement. → BUILD-SPEC.md.
- **He wants the A1 audio as is.** The muted A2 denoise versions were "extracted audios, but whatever": don't build alternates nobody asked for.
- **He cuts hard for length and shape.** He dropped beats 6 and 7 (Paris 2012 audio-only, Prince's tie vlog), closed the 1.3 s pause in beat 1, removed Bashir's belt Q/A, and ended on a child home-video clip ("I love my daddy so much") over the adult Paris line. The raw cut he received was 57.3 s and his cut is 36.2 s. Expect raw cuts to be trimmed about 35 %; build them with the strongest version of each beat, not every approved word.
- **Kit bug (oldman-good-sirius, 16 Nov): a stopped `build/render_chunks.sh` keeps running in the background and appends to `renders/chunks/list.txt` (a duplicated chunk list, broken-pipe errors in `err_*.txt`).** Change: before any concat, kill the old run, rebuild `list.txt`, and check every chunk's mtime is newer than `stageA.mov` and the overlay renders. File: the mj-son-step-outside kit `build/render_chunks.sh`, still unpatched.
- **A closer second camera angle needs its own lock Y (oldman-good-sirius, 16 Nov).** With one nose target, the bigger face put the caption ON his mouth for the whole angle. Change: per-angle lock Y so the lips match the other angles, and zooms pivot on the lip line; proof is a per-frame lip/caption gap CSV. File: `projects/oldman-good-sirius/build/` (zoom_layers.json, lock_refine.py).

## 2026-11-16 · "Was Oldman A Good Sirius?" v1: his review 1 (chat, five notes) (lesson → change made → file)
- **"The camera is too shaky ... the base footage isn't even as shaky as this one": on a TRIPOD interview the per-frame head lock IS the shake.** The raw interviews measured 0.00-0.04 px/frame (`win/bg_shake.py`, LK on corners outside the face). v1's lock moved the picture 2-6 px/frame with 5-12 px of jitter. `LOCK_SIGMA` is in SOURCE FRAMES (2.0 at 59.94 = 33 ms, i.e. none), and `lock_refine.py` adds per-frame detector residuals on top. No stabiliser ran. → v2: a slow follow (Gaussian 0.5 s on the locked path) with the head pinned only at same-camera hard cuts (smoothstep 0.35 s): jitter 0.3-3 px, head hop 0.0 px at every cut. Rule: before any lock render, measure the SOURCE's shake and print each shot's picture step / jitter; on a locked-off camera the target is "no shakier than the source". → `projects/oldman-good-sirius/build/slow_follow.py` (never re-run smooth_track.py after lock_refine: it starts from track.raw.json).
- **A punchline zoom that leaves at full speed reads as a pop.** `1-(1-u)^3` hit 170 %/s on its first frame (+18 % in 0.30 s): "too poppy ... a subtle nice zoom in and zoom out". → +7 %, 0.7 s in / 0.8 s out, AE easy ease at both ends (0.5 %/s on frame one, 17 %/s peak). The AW transition-zoom TABLE stays untouched (this is only the `extra` punch). → `finish.z_at`, `make_timeline.py`.
- **Small picture cards need the house stack, not a flat card:** "they don't have the glowy borders and the drop shadows, so they feel out of the video" (same complaint as the flat label, `finish.lt_fx`). → the still graded through the footage's own chain (no vignette), the AW glow edge line (`rr.glow.stack`), the glow-stack shadow. → `finish.pic_card`. Read his wording twice: "they don't have X" is a request FOR X.
- **When he rejects a stand-in overlay, go back to HIS OWN original pick and find it at a higher resolution.** Rickman-as-himself (the brief's reading of "not as Snape") was "not good". → his own V2 Snape (the 1920x800 scene pack at 2.50 s) from the real 4K upload of the same pack (BkDs3z9TJKg, 3840x1600 AV1, same time base), sharper at full size. A BTS stand-in for a film moment loses to the film's own shot: "the actual movie version ... more high quality and better color graded". → O3 = the film's "Nice one, James" close-up + its reverse on Harry, 4K, normal speed, Chronos per shot (never across the film's cut). 4K scene uploads exist for most HP moments: search "<scene> 4K" first; an uploader's 60p is often 24p with repeats (mpdecimate to unique frames before Chronos).
- **I judged the slides and the punch zoom from stills** although the "Motion effects need clips" rule says real speed. v2 proof carries per-frame motion numbers (picture step, jitter, zoom %/s) instead of an eyeball.

## 2026-11-16 · "The Dad Michael Never Had" v2: his review 1 (chat, three notes) (lesson → change made → file)
- **"I don't know how it's still pixelated when you used Topaz": Chronos on the already-magnified frame is NOT enhancement.** v1/v2 gave the Walters 1997 face (960x720 SD at 2.67x) and the child end clip (480x360 at 3.4x) Chronos only (+ hqdn3d on the child clip), because the spec barred Iris on "SD / child" faces, and the "soft at magnification" note in the delivery did not stop him seeing blocks. → v3: Topaz Iris (his recipe values) x4 on the SOURCE window at native size, BEFORE Stage A magnifies it (`build/hd_sources.py`). Stage A reads it through the shot's `hd` key (faces) or the pick's src (overlays) with anchor x k and scale / k, so the framing is identical to v2 (≤ 0.5 canvas px) and only the picture changes. Proteus at his second-pass values only blurred the blocks; Iris removed them and kept both faces recognisable. **Proposed rule, PENDING his reaction to v3:** an SD source magnified ≥ 2x on a LARGE face gets Iris on the source. The 14 Nov "pasty AI-ish" ban is not narrowed until he says so. Judge it graded, at phone size, against the shipped frame. → `projects/mj-the-dad-he-never-had/build/hd_sources.py`, `stage_a.py` (hd hook), `v3_patch.py`, BUILD-SPEC.md.
- **A Topaz pass at 4K on the full frame can run the PC out of RAM when other sessions' jobs are up** (prores_ks and OpenCV allocation failures, 16 Nov 18:56). Crop the source to the region the shot shows (plus the head's travel) before Iris. → `hd_sources.py` WAL crop x 200-842.
- **A caption is his ear, not Whisper's.** Whisper (and the Tella guide transcript) read "as hard as YOU could"; he hears "as HE could". → caption fixed, forced alignment re-run (timing unchanged). On a famous quote, check the known wording where Whisper has to pick between "you" and "he". → `projects/mj-the-dad-he-never-had/captions/captions.txt`.

## 2026-11-17 · Beat-mining research, MJ + IShowSpeed (two Opus sessions, Fable advisor): BOTH NO PICK (lesson → change made → file)
- **Re-telling a story already told in the same words caps a Short.** The kicked-out Speed Short (`j-5uXQ7cWxU`, 65.8K at day 2, 4 of 10)
  re-used Club Shay Shay lines our own 950K and League Digital's 883K had already carried; and our 950K was itself a re-telling of
  that 883K. → The repeat check covers the WORDS, not only the topic → `research/aw-speed-2026-11-17/TEARDOWN.md`.
- **The Speed family Shorts that went huge take the hard mom-vs-dad angle** (109M, 49.9M). The soft versions don't travel.
  → A Speed family pick must carry that tension in his own words (his mother only through Speed's own lines)
  → `research/aw-speed-2026-11-17/REPORT.md`.
- **BANNED (6.0M) is the outlier, not the norm:** HATED's 142K was that week's baseline (neighbours 226K / 179K / 118K / 100K). What
  BANNED had: a live argument at post time, a new join under it, and something a defensive audience shares. Liveness beat lifetime
  views (7.4M Instagram proof → Burnt Hair 83K). A hypothesis from n=1. → `research/instagram-beat-mining/TEMPLATE-birthdays.md` § 3.
- **BANNED was hand-cut by Affan (5 Sep, `Abundance Wisdom/BIRTHDAY-CUT.md`), not built in `projects/paris-wont-post-birthday/`**
  (that is the 142K follow-up). The hub's brief had it backwards. → Check a winner's build source before teaching from it.
- **Listening is blocked while Media Encoder / Premiere hold ~13 GB:** both runs ended without a careful transcript or a listen (commit
  87/91 GB). → A research run's "max effort" needs the RAM window. Say so up front, or schedule the listening for when he's idle.
- **One looping yt-dlp caller starves every other session:** pace.sh has no queue, and a 25 min `ytsearch` chain (CA-015's research
  agent) beat 5 s pollers at every release. → Searches go through `yt_api.py`, never yt-dlp. A fair queue for pace.sh is an open fix
  → HUB.md 17 Nov.
- **Cold-read the arc IN TEXT before sourcing it.** Pass 1 and pass 2 (MJ) both priced high, then fell after the cold read
  (170K → 115K; 150K → 80K). Both kills were on shape (two stories joined, a hook never paid off) and seen-it (the "fresh" half was
  already inside the 30.7M), and neither needed a download. → Research runs now cold-read every arc in text first, and source only
  the survivors → `research/instagram-beat-mining/METHOD.md` (step 0) + the hub's pass-3 order to aw-mj-beats.
- **Topic rule (Affan, 17 Nov): pick "the Michael Jackson of each space".** On AW the ultra-mega-famous subject travels, not the
  niche: music = MJ, streaming = IShowSpeed, movies = Harry Potter, gaming = GTA 5. The newest Harry Potter Short sits at 4 of 10,
  level with his MJ Shorts, so HP is a staple lane. → New lanes open by naming that one subject; a smaller face in the same niche
  doesn't count → memory feedback-mega-famous-per-niche, HUB.md 17 Nov ~21:00.
- **An OK'd TEXT sequence goes to a RAW Premiere sequence first (STOP 1), never straight to a code finish.** The GTA 5 farewell skipped
  it on 17-18 Nov, because the hub's brief said "After his OK: build" and never named STOP 1. He records his Tella on the raw cut;
  the finish follows his notes (as on the Dad and Sirius Shorts). → Every hub brief now names STOP 1 explicitly → HUB.md 18 Nov.
  His words for it (17 Nov ~23:50): "my workflow is this: text sequence -> premiere sequence -> tella video -> start the build".
  → memory feedback-sequencing-before-edit.

## 2026-11-18 · "Michael Jackson FIRED His Father" STOP 2 (code finish from his live cut + Tella notes 1-10): kit gotchas (lesson → change made → file)
- **`lock_refine` can make a turning face worse.** Its closed loop re-measures the nose on the RENDER, and on a turning face the hop grew.
  → Compare before/after by eye on the cut frames and keep the better pass → `projects/mj-fired-his-father/RUN.md` (kit lessons).
- **Flow in-betweens drag a film's black bars into the picture.** Horn-Schunck at the picture edge left black slivers at the bottom.
  → Scale a little past fill-height and shrink `content_y` ~4 px a side → same RUN.md.
- **The kit's tanh knee clips a film shout** once speech is level-matched +7..+14 dB. → A look-ahead limiter at -1 dBFS in
  `build/dialogue.py`, then a static gain to -14 LUFS.
- **A 29.97p overlay doubled to 60 stutters** (30 % duplicate frames). → `stage_a.py` overlays now take a `hold` (frozen first frame
  while the audio leads) and flow in-betweens for any source under 59 fps (0 % duplicates after).
- **`ffmpeg -ss T` returns the first frame with pts >= T.** To read frame n use `n/60 - 0.004`; `+0.002` showed every "end" frame as
  the next shot's first.
- **The catalog pass was skipped again** (keyword search only, no stills opened; BRIEF.md says so). CLAUDE.md rule 5 says no edit starts
  before it. → The hub's build briefs name the full pass as a gate before STOP 2, not only before STOP 1.
- **GTA 5 farewell, Affan's Tella-3 review of v3 (18 Nov; `projects/gta5-farewell/build/TELLA3.md`).** Eight findings, each now a rule:
  - **Stage A layer times must sit on the 60 fps grid.** The plan's 4-decimal cut times (5.8167 > 349/60) started every new shot ONE FRAME LATE, so frame 349 was still the previous person under the new shot's bars and transition blur ("one single frame where you can see the letterbox"). → `_layers3` snaps every layer; check frame n-1 / n of the Stage A render at each cut before Topaz.
  - **A letterbox band is the picture's ACTIVE rows, and the blurred twin fills the whole canvas.** A trailer with baked-in black bars (1280x576 of 720p) put the glow lines 30-70 px off the visible edge, and a x1.98 twin stopped at y~412/1500 with black beyond ("not covering the whole black screen, which is why we letterbox"). → cropdetect the source, band + bars = those rows, `twin_scale` >= 1920 / band height.
  - **A person is a head-locked full-frame shot, never a letterboxed one** ("this is a normal video, why is this letterboxed"). A two-shot becomes the speaker alone, cropped and head-locked.
  - **A same-camera run is ONE zoom layer with ONE head size / nose y** (Slink close-up + picture-in-picture had two layers and nose y615 vs y492; "same shot, two adjustment layers, blur, more curves").
  - **Captions sit just under the lips AFTER the zoom:** with the pivot above the face the lips ride down into the caption (a 6 s push moves the lips ~150 px). Pivot = the pinned nose, base ~y1130, measured with `build2/verify_lips.py` on the finished render.
  - **The subscribe pill goes in the low band (README § 12), never up on the face** ("supposed to be at the bottom").
  - **Low-quality complaints: look at WHICH footage first.** "This footage looks very low quality" was a 720p 2011 trailer (Chronos only), not Jelly; Topaz Proteus 2x on the active picture fixed it. The red plastic Jelly skin was the grade, not Topaz (compare stageA / stageT / final crops): `sat_level` J 0.95 -> 0.85.
  - **A resolved Tella note changes only what he named.** Tella share links can be EMPTY (13 s story, zero segments, `og:video:duration` -2): check the rendition playlist for `#EXTINF` before anything else.

## 2026-11-19 · "Michael Jackson FIRED His Father" v1: his review 1 (typed, four notes) → v2 (lesson → change made → file)
- **The README § 3 table zoom reads as a pop-and-stall on 1-2 s film shots** ("too short lived", "very aggressive", "pops a little, the zoom stops, then pops into the other shot"). Measured on v1: 20 %/s in the first 0.1 s, ~2 %/s in the middle, and the real-Michael shots took the 23 % README fallback depth because no depth was set. → v2 `finish.py soft_curve`: same one layer per shot change, soft attack (smoothstep 0.22 s), speed 0.55 -> 1.45 across the layer (never zero, fastest at the cut), 3.5 %/s on film (cap 9 %), 2.5 %/s on letterbox overlays (cap 6 %), pivot on the locked face. **A CANDIDATE for short film shots, not a replacement of the table, until he reacts to v2** (memory `feedback-aw-transition-zoom`, 19 Nov data point). Set a depth on EVERY shot: the fallback is the worst case. → `projects/mj-fired-his-father/build/make_timeline.py` (`ZF_RATE`, `ZO_RATE`), `finish.py`.
- **A letterbox band ends where the subject's picture ends** ("place the bottom glowing line where Joseph's torso ends"). → CNN band `[347, 1398]`, the band edge moved and the picture did not. **Moving a bar moves what sits on it:** the lower third and the subscribe pill were re-placed below it. → `make_timeline.py`, `RUN.md` ▶ STATUS.
- **His colour call overrides the kit's tone reading.** v1 kept "to kill me" white because he says it laughing; he wanted it "red entirely". → v2 colours the whole 3-word card red. Read as the whole card; if only "kill me" was meant it is one line. → `captions/`.
- **A head lock must close on the DISPLAYED head, not the detector's landmark** ("better head tracked, particularly Katherine"). v1 pinned YuNet's nose and chased the same detector (+-40 px on a 1000 px face). → `win/lock_flow.py`: LK optical flow on the upper face in the render, cumulative and quality-gated (track count + forward-backward error), residual written back into `track.json`; replay the old anchor through `cover_clamp` before adding the residual. Katherine "whoop" 172/57 -> 6/10 px, two-shot 36/12 -> 3/3, Joe papers y 171 -> 47 (`win/head_flow.py` on both finished files).
- **Vertical slack is bought with scale:** `scale >= H / (rows - head y range)`; the 1.85:1 film at 1.90 had 33 px. v2's film shots are 1-10 % tighter (1.92-2.08). The 1979 special has none at its scale, so the real Michael y is NOT locked (S06 got worse, 63 -> 93 px); +10 % on a real face was judged not worth the softness. → `build/lock_fix.json`.
- **Verified by the hub on v2:** sha256 `30477baa…b37624` at all three paths, v1 and its copies untouched; 1969 f / 60 fps / 32.817 s; audio packets identical to v1; -14.1 LUFS, -1.6 dBFS, LRA 3.8; no stray, dark or 1-2-frame flash frames; band, labels and pill positions as described on the contact sheet. **Nobody has watched it in motion** (silence rule), and the Piers and film audio are still unheard.

## 2026-11-19 · "Michael Jackson FIRED His Father" v2: his review 2 (typed, one note) → v3 (lesson → change made → file)
- **Two shots cut from ONE continuous source segment must share ONE anchor path** ("where the saturation fades why does the positioning of Joseph change, I want a seamless fade"). S19 -> S20 (28.70 s) is one film shot, S20 slowed 0.45x and greyed; v2's `lock_flow.py` corrected each shot against its OWN first frame, so the joint opened a step equal to S19's whole correction. Hub measured on the finished files (phase correlation on the face crop): frame 1721 -> 1722 = **42 px down in v2, 1 px in v3**; inside S20 a smooth 21 px drift over 1.5 s, the same in both (the zoom, no jump). → `win/junction_fix.py` shifts S20's whole track so the two anchors match on the shared frame. **After any per-shot lock pass, measure the step at every source-continuous shot boundary** (`win/junction_step.py`), and treat a "same shot, new treatment" boundary (slow-mo, grade fade) as one shot for the lock. → `projects/mj-fired-his-father/RUN.md` ▶ STATUS v3.
- **A note about a fix can be a regression the fix introduced:** v1 had a 2 px step there. When a new version closes one note, diff the joints it did not mean to touch. → the hub's check: framemd5 v2 vs v3 (frames 0-1617 bit-identical, 1618-1721 encoder-only at 46-70 dB PSNR, 1722-1812 the real change), audio packets identical.

## 2026-11-20 · "Bigfoot Is In GTA 6" raw cut (streamer clips): placement gotchas (lesson → change made → file)
- **Check the first and last frame of every beat for black before the raw cut, not at the Tella.** A streamer clip's game picture can sit black for seconds (a knock-out fade, a loading frame). The Bigfoot raw cut got a near-black first 0.3 s on the peak beat and 1.6 s of black at the end of another. → Measure each beat's edge luma when the in/out are picked, and move the in-point past the fade. → `projects/bigfoot-is-in-gta-6/RUN.md` (flags 2-3).
- **A streamer's tail-of-subtitle can sit on frame 1.** Cut in 2-3 frames or hold until the line clears. → same RUN.md (flag 4).
- **A section of a long VOD re-pulled for quality needs a frame-match, not a time-match.** Kai's 720p section was located by creation time, then the 1080p re-pull was matched to it on frames (offset 25.000 s, audio lag 0). → `premiere/kai_offset.py`, `kai_check6.py`.
- **Three YouTube blocks in two days came from GTA research sessions** (19 Nov 10:43, 17:01; 20 Nov 19:00, 21:35), each cleared by the hub after about 2 h. A 403 with no bot page and no 429, on 2 of 6 downloads, is still a block (rule "any 403: stop, write the flag"). → The hub's briefs say: pull only what the pick needs.

## 2026-11-23 · Day 1 of the 3-a-day week: four pitches, none at the bar (lesson → change made → file)
- **Affan on MJ "Michael Jackson Was Just DADDY 🥹": "nop not strong enough yet has potential tho".** The card was a 🥹 family-love arc like the two 565K winners, but with soft home-video beats and 0 Instagram proof. The winner's SHAPE alone doesn't carry a pitch: it still needs a proven beat and a crisp source. → The lead stays in `research/aw-mj-2026-11-23/BANK.md` as "potential"; day-2 MJ starts from the BANK rows that have sources on disk.
- **Research cost ~2-3 % of the weekly meter per Short, with 0 of 4 picks at the bar on day 1** (MJ no pick, HP 100K, Travis 110K, GTA 6 creators' verdict 110K). → The hub recommends building the best below-bar lead in a hot lane rather than re-researching; Affan decides (`HUB.md` 23 Nov).

## 2026-11-23 · GTA 6 × Travis Scott "BURN" A2: his Tella review 1 of the raw cut (lesson → change made → file)
- **A streamer compilation gets per-streamer treatment, not one look:** a format per streamer, Music Media Co-style transitions, crisp 4K Travis overlays, the in-game house-explosion slow-mo as a set piece, and emphasis captions in his own voice ("*Speed locked in*"). → `projects/travis-ch1-reactions/BRIEF-v3-REVIEW1.md`.
- **The AI-voice hook is approved for AW GTA compilations:** the Epidemic voiceover "Jeremy" on his subscription (`vo/A2_jeremy_tight.mp3`, 4.0 s). Generated 3D props (the GTA box + crown) are Higgsfield = paid credits: cost check + his OK first.
- **He does the music on this Short himself** (in line with `feedback-music-is-his-job`).

## 2026-11-24 · "Streamers Rated GTA 6" fix1 REJECTED by Affan (lesson → change made → file)
- **His words: "forgot my whole style… worst video… a little kids cartoon trophy".** His Tella note named Music Media Co for the TRANSITIONS only. The BRIEF read it as "everything except captions follows MMC", so the build invented a non-AW look: generic captions, a scoreboard, name labels, white flashes, a washed grade. → **A reference channel named in a note changes ONLY the dimension he names. The AW house kit (`projects/mj-son-step-outside/`, README § 13) is the default for everything else.** → `projects/gta6-reviews-compilation/BRIEF.md` (corrected), memory `feedback-fix-only-what-he-named`.
- **A prop he SHOWED is built as THAT object.** He clicked the real Game Awards statue (walkthrough ~8:10) and asked for a Higgsfield 3D render with a shine, a zoom-out and a slight rotation. fix1 drew a cartoon gold cup in code instead. → BRIEF row 4: "NEVER a drawn/cartoon cup". The Higgsfield render needs his OK on the credits (~30 per Kling 3.0 4K take); a placeholder is labelled as one.
- **The hub passed fix1 as "shippable" on specs and AW defect rules alone (letterbox, subtitles, the split line), with no style check.** → From now on, hub verification of any AW render adds a **side-by-side style-conformance check against an approved AW Short** (captions, labels, grade, transitions, props, SFX feel) BEFORE the spec checks. Anything off-kit is a defect, not taste. → `HUB.md` 24 Nov, this file.
- **A 4K overlay may come from the VP9/AV1 stream**, transcoded locally to an H.264 crf ~12 mezzanine before Premiere (precedents: Oldman/Sirius AV1 2160p, the HP build brief). → memory `feedback-youtube-sourcing`.

## 2026-11-24 · HP "Harry Potter Can't Watch Himself": STOP 1 raw cut, quality re-fetch (lesson → change made → file)
- **"Better codec" is not better picture.** On Affan's ask "make sure the video quality is good for all source material", every source was re-fetched and compared by full-size face crop (Laplacian + gradient + eye). Results: yt-dlp's default AV1 399 was ~27 % less detailed (waxy) than the old avc1. VP9 "Premium" 617/616 won on HSC and Garfield (+2-5 % gradient, less blocking). On Ross the OLD avc1 beat both new streams. → Compare per source and keep the winner. `projects/radcliffe-cant-watch-himself/RUN.md` § Quality, `analysis/qcompare.py`, memory `feedback-youtube-sourcing`.
- **VP9 mkv timestamps are rounded to ms, so `fps=60:round=up` duplicated 9-12 frames at every clip head.** The first placed sequence had them, so the build deleted its OWN sequence and bin (guarded by exact id, name and clip count) and rebuilt with `fps=60:round=near` and new file names. → `make_mezz.py` in that job. Run a frame-run-length check on every mezzanine before placing.
- **The 5-min section cap was broken 3 times with no block:** HSC 2465-2795 (330 s) as AV1 and again as VP9, plus the whole 575 s HBP upload. All went through pace.sh, one at a time, with no 429, bot page or 403. The hub's cap note arrived after the fetches. → The cap stays: fetch the beat spans in pieces of 2 min or less. One quiet day is not evidence that long pulls are safe (a 20-min section tripped a block on 19 Nov).
- **A film cover with a speaking character lip-flaps under the real voice:** the HBP close-up has Harry talking for 2.5 s under Radcliffe's 2026 voice. → A by-eye item for Affan at the Tella. Prefer a listening or reacting close-up when one exists.


## 2026-11-24 · "Streamers Rated GTA 6" v3c notes ("really really close") → v3d (lesson → change made → file)

- **"Front and center" means the statue's chest faces the camera.** v3c showed the Game Awards statue in side profile. v3d is a new Higgsfield take: a GPT Image 2.5 front-view still into Kling 3.0 4K, head-on, silver, with a glint and a zoom-out. → Ask for the front view in the STILL prompt; the video model keeps whatever angle the still has. `projects/gta6-reviews-compilation/`.
- **An AW letterbox is never black.** v3c had black bars around the explosion clip and a sharp, readable strip of the PS5 box under its window. v3d fills every bar with a blurred copy of the same footage and keeps the white lines. → Same rule as README § 13 / memory `feedback-aw-overlays-recognisable-crisp` ("letterbox = blur, never black"). It now also covers the strip under a window: blur it, never a sharp copy.
- **The AW grade must not push exposure on darker skin.** Kai read over-bright and washed in v3c. v3d pulls only his shots back to a natural dark-brown skin tone. → In the grade, judge exposure on darker skin separately and never lift it to match a lighter face in the same Short.
- **Open (not fixed):** grey under-eye patches on Moist in the grade (build flag), and the overlays stay 1080p. The 4K source pulls fail here because yt-dlp's YouTube challenge solver fails on this PC. That is a tool problem, not a bot block, so no BLOCKED flag was written.

## 2026-11-24 · Travis A2 v6 REJECTED ("worst video, not upload material") → v7 on the AW house kit (lesson → change made → file)

- **A "lean" build that skips the AW engine is not an AW Short.** v4-v6 were a code-built ffmpeg render. They had:
  - no Topaz, no head lock, no AE grade, no Deep Glow bars, no CapCut caption pass;
  - 250 px cams stretched 4.4x;
  - a 4 px seam line with captions BELOW it;
  - one hand-made exposure bloom on every cut;
  - Travis overlays cut from one montage, two of them crossing a cut.

  Affan: go back to the classic Abundance Wisdom style; Music Media transitions only (exposure fades and flashes); the overlays were random and not high quality; captions are not between the split screens and the split has no glowing line.
  → v7 runs the full AW engine (`projects/travis-ch1-reactions/v7/`): stageA head lock → Topaz (Chronos + Iris light) → `finish.py` (AE grade, grain, glow bars, zoom, house transitions, caption glow stack). It uses the glow bar ON the seam with the caption base ON it, house transitions only (peach / pink / green + hard cuts), and whole single 4K Travis shots matched to their lines.
  → **Lean means fewer rounds, never a cheaper engine.**
- **The hub passed v6 and was wrong.** Its style gate compared v6 with v5 ("fits the rest of the Short") instead of the whole Short against the house kit. → The hub style gate runs on the WHOLE Short against the house kit every version, even when only one beat changed. A build without the AW engine fails on sight. Memory `feedback-fix-only-what-he-named`.
- **Same day, same cause as "Streamers Rated GTA 6" fix1:** a reference channel (Music Media) applied to everything. See the fix1 entry above.

## 2026-11-25 · Travis A2 v7 Tella review ("still needs a lot of work") → v8 (lesson → change made → file)
Source: `projects/travis-ch1-reactions/BRIEF-v7-REVIEW.md` (16 notes, resolved against the frames).
- **Lips, speech and captions out of sync** (said 5 times). Input-seek (`-ss` before `-i`) on two stream files landed their audio 0.3-0.7 s late, and captions timed from medium.en ASR ran up to 1.0 s late. → Cut every third-party clip's audio from a full decode. Time captions from wav2vec2-aligned word starts of the FINAL mix, minus the kit's 6-frame CapCut lateness (v8: 5 frames earlier). Travis v8 build.
- **Box shots are a centred long rectangle.** A 16:9 box, 607 px high (y 656-1263), over a blurred full-frame twin, with glow bars on both edges; never a letterbox or a dark half-frame. On a reaction beat the box holds the streamer's CAM, not the gameplay. → Travis v8. It becomes a README § 13 number if it repeats.
- **Caption base just under the chin.** When a stream cam is lowered to get there, the gap gets a mirrored blurred fill. → Travis v8. Matches memory `feedback-captions-just-below-lips`.
- **One push-in per camera.** Two shots from the same camera get ONE continuous push-in, never a second zoom. A cut onto a card is never a snap: it gets a house transition and a push-in. → Travis v8. Matches memory `feedback-aw-transition-zoom`.
- **Cards:** rounded corners and a white glowing border, like the stream-cam boxes. → Travis v8.
- **Noisy plates:** denoise and deblock; no added grain and no over-sharpening on them. → Travis v8.
- **Only the line he wants.** Drop dead lead-ins. A silent hole inside one sentence reads as the audio cutting out, even at 1.8 s (under the 2 s clip-pause cap), so it goes. → Travis v8 (s05, s11, s12a, s13).
- **The hub passed v7 and missed the sync.** Its gate had no caption-to-word or audio-offset check. → The HUB DELIVERY GATE (top of HUB.md) now cross-correlates every third-party clip's audio against its source (within 1 frame) and needs a caption sync table (any gap over 0.1 s fails). Memory `feedback-av-sync-gate`.

## 2026-11-26 · HP day 2: Sirius Part 2 REJECTED at the text sequence; no new face at the bar (lesson → change made → file)
- **Affan on "Oldman's FAVOURITE Sirius Scene 🥹" (a Part 2 of the 659K Oldman winner, all 1080p, locked 150K): "nop find something else this is not good".** Same face, same film, softer engine: the first Short was his harsh self-verdict ("mediocre"), this one a warm favourite scene. He gave no reason, so it stays data, not a rule: one rejected Part 2. → Sirius Part 2 is struck from the HP bank (`research/aw-hp-2026-11-26/PITCH-sirius-backup.md`, `HUB.md` 26 Nov).
- **The day-1 pattern still holds (CORRECTED 27 Nov: by his 500K winner line only Oldman is an HP win; Radcliffe at 87K is not):** both HP wins were the face's own harsh verdict on their own work. Day 2's candidates were a fear (Bonnie Wright, 60K), a warm mentor turn (Watson, 100K, 360p) and a favourite scene (Sirius): none was a verdict, and none reached the bar. → The next HP search (HBO-series Shorts, adult original cast, after the 13:00 PKT reset) looks for a verdict first (`HUB.md` 26 Nov).
- **Research cost ~15 % of the weekly meter (57 → 71 %) with no pick.** That is five times WEEK-PLAN's 3 % flag. → The hub reports the cost to Affan with every no-pick (`HUB.md` 26 Nov).

## 2026-11-27 · MJ "BEST Dad" (607K) teardown v2: the tax on our own old words is why we under-locked it (lesson → change made → file)
- **We locked BEST Dad at ≈120K (pitch) and 150-300K (his cut); it did 607K.** Both locks marked it down for "~25 s of our own 5.1M", by the PITCH-CHECKLIST § 3 entry tax, which conflicts with G4 (prior virality is PROOF). It was 67 % reused words from our own 651K and 5.1M and held 0.93x of the 651K. → § 3 now treats our own words 3+ months old as proof when the payoff is new, and re-locks after his cut (`PITCH-CHECKLIST.md` § 3, `research/aw-mj-2026-11-27/TEARDOWN-v2.md` § 3).
- **His cut made the winner:** -37 %, two beats dropped, and the child-Paris ending added, which is the line the top comments quote. → No lock was ever made on his ending; § 3 now asks for one (`PITCH-CHECKLIST.md`).
- **"Wound then warmth" alone doesn't win** (Told His Sister has it, 120K). The sharper form, "the victim breaks the cycle and the next generation testifies", has n = 1. → Kept as a hypothesis in TEARDOWN-v2 § 5, not as a rule.

## 2026-12-03 · MJ viral angle: the Balcony Baby lead REJECTED ("nop not it") (lesson -> change made -> file)
- **Affan rejected "Michael Jackson's Balcony Baby Now 🥹" (locked 150K / ~18 %) with "nop not it", no reason.** The same balcony pick had already reached him on 30 Nov (130K / 15 %, `research/aw30-mjspeed/emo/PITCH-balcony.md`) and was not picked. The research session led with it again and the hub relayed it, saying only "what's new is the Berlin join". No reason was given, so it stays data, not a rule. -> Before relaying a lead, the hub checks it against the pitches he already passed on; one he passed on goes in as a backup at most, never the lead (`HUB.md` 3 Dec).
- **His redirect went straight to his own method:** "search ig for viral bits so we can make an extended story by gathering yt bits". The 500K+ winners teardown (`WINNERS.md`) gave the base rates; the pick he wants comes from Instagram-proven bits stitched into one longer story. -> aw-mj-viral round 2 runs it (`research/aw-mj-viral-2026-12-02/work2/`; memory `project-instagram-beat-mining`).

## 2026-12-03 · News anchors: cut on whole sentences (lesson -> change made -> file)
- **A tight cut inside an anchor's sentence can turn "X is reporting" into a confirmation.** aw-mj-viral v1.1 cut Fox's Shepard Smith mid-sentence ("...are now reporting Michael Jackson has died..." runs into "Fox News cannot..."), so the cut said more than Fox did. Change: anchor beats are cut on whole sentences, and only a line that itself says "confirm" is used as a confirmation; v1.2 uses CNN's own "CNN can now confirm from the LA coroner..." (`research/aw-mj-viral-2026-12-02/SEQ-last-tour.md`; `HUB.md` 3 Dec).

## 2026-12-03 · "He Saw Her On TV" v1: the AW grade flashed the faces out on a white studio backdrop (lesson -> change made -> file)
- **Affan: the video looks good, the colour grading does not: Caine's face "is so white that is literally blending in with the background"; and in the Morgan Freeman shots "show his black skin not whiten it out"; faces should look "nice and organic".** Measured on the delivered files (`projects/caine-saw-her-on-tv/renders/grade_v2_check.txt`): under the AE stack the backdrop beside Caine's head was 8-37 levels DARKER than their skin and up to 52 % of the sampled skin was clipped; Freeman's cheek rose from Y 127 / 140 (source) to 149 / 168. Feeding the stack deeper input (gamma 1.5, sat 1.08, test stills) turned both faces red. -> v2 TRIED a skin-selective grade instead of the AE stack on the interview shots only (`build/finish.py` `grade_skin`, timeline `skin_grade`, values in `build/make_timeline.py` SKIN): backdrop 31-47 levels lighter than Caine's skin, 0 % clipped, Freeman 118 / 137. Photos and BBC news keep the AE stack. **His verdict on v2 is pending: not a rule yet.**
- **Measurement for the next AW Short with bright faces or a white backdrop:** before delivery, run backdrop-minus-skin on the face shots (`build/verify_grade_v2.py` shows how); a negative number means the face is blending in, so fix it or say so.

## 2026-12-03 · A streamer's own VOD can be found through a small clip (lesson -> change made -> file)
- **Lesson:** a third-party reaction video (Nogla & Terroriser) carried Valkyrae's "I did talk to Nick... so chill and cool" line with no date. A YouTube search turned up a 367-view clip (`LuuxVeP1vR4`) whose description linked her own Twitch VOD at `?t=0h25m31s`. That gave the first-party 1080p60 source AND the exact date (29 Nov, ~22:10 UTC, during the run), which decided where the beat could sit in the Short.
- **Change made:** when a streamer line is only found inside someone else's video, search for small clips of that line and read their descriptions for a `twitch.tv/videos/<id>?t=` link before settling for the locator.
- **File:** `research/aw-nick-farewell-2026-12-03/SEQUENCE.md` (Vp row, v0.7); `tw/vod_2944715192_meta.txt`.

## 2026-12-03 · MJ LAST Tour STOP 1: five build lessons (lesson -> change made -> file)
- **Same-camera joins are measured on eye landmarks or SIFT, never the face box.** The YuNet face box misreads a tight close-up (Katherine at 250 %): the first "head lock" steered by it made a ~65 px jump. SIFT and eye landmarks agreed within 9 px and the final join measured 1 px / 4 px. -> Change: every head-lock or join check uses eyes/SIFT. -> File: `projects/mj-last-tour/premiere/match.py`, `eyes.py`, `proof/head_joins_eyes.jpg`.
- **Run a whole-cut large-v3 pass on the joined audio BEFORE placing.** The research word files for the PHM hook (299.02-308.74) missed two stretches of talk inside the specced span (tl 2.7-3.9 "What are you setting up, though?", tl 5.9-7.5 "The main thing I love about touring is that", likely off camera). -> Change: research gates run large-v3 on the exact specced span (not only a wider window) before a hook is written as "words", and builds run the joined pass before the placement window. -> File: `projects/mj-last-tour/asr/joined.json`, RUN.md by-ear item 0.
- **Source white flashes leave tails, and one can sit on a source camera change.** The brief named two PHM flashes; the build found a third at ~311.2 on the camera change, and checking corner luma (not only the centre) caught the tails. -> Change: flash hunts read per-frame luma in the corners over the whole span, and cover each flash plus its tail. -> File: `projects/mj-last-tour/proof/s1_flash_luma.json`, `s1_flash_covers.png`.
- **Butt-joined mezzanine audio needs ~4 ms de-click ramps** at every kept clip edge (one MJ join clicked without them). Rolling an edge into a handle brings the dip with it: re-render instead. -> File: `projects/mj-last-tour/premiere/` mezz build, RUN.md § Audio.
- **A SUBSCRIBE pill at y1392 lands on the chin of a 250 % close-up.** CTA 2 moved to y1582 over Katherine. -> Change: check each CTA's y against the face box of the shot under it before placing (README § 12 band still applies). -> File: `projects/mj-last-tour/premiere/cta_ph.py`.

## 2026-12-04 · Nick Final Day STOP 2 (v4): hub gate lessons
- **His hand-trimmed sequence is the edit.** The Tella showed 37.67 s, but the read-back said 37.233 s (he trimmed more afterwards). TELLA-1 guessed a reorder from one frame; the read-back showed none. -> Change: STOP 2 always starts with a read-only read-back by sequence id, and frame-read guesses are only cross-checks. -> File: `projects/nickeh30-final-day/premiere/READBACK-his-trim.md`.
- **Topaz can damage two things the sync gate is blind to.**
  - Chronos re-timed frames: 7 clips ran 1-2 f late; a sampled A/V check saw 4.
  - The GRADE (per-channel pre-sharpen + LUT saturation, not Topaz) painted red, lipstick-like lips on all 19 face shots in v4; the hub caught it, and v5 makes the sharpen luma-only.
  -> Change: a per-frame Topaz lag check, plus a lip/skin hue compare against the mezz on every face shot, before "built". -> File: `projects/nickeh30-final-day/v1/proof/tz_lag.tsv`; the hub's `lip_compare.jpg` (scratchpad).
- **Two of his caption rules meet on a split Short.** The 12 Oct rule puts captions ON the split line; his Part 1/3 Tellas put ONE base between Nick's nose and lip. The v4 base y1012 sits just under the seam, not on it. -> Asked him (RUN.md defaults item 4). Log his answer here.

## 2026-12-04 · MJ LAST Tour STOP 2: hub gate lessons
- **The AE grade turns faces orange-red unless skin is levelled BEFORE it.** Katherine's cheek R/G was 2.21 against 1.74 at source.
  - The build measured late, although the faces-organic rule makes it a first-stills default.
  - `sat_level` desaturates the source's WHOLE picture, not only the skin.
  - Same lesson as Nick v4 (lipstick from per-channel sharpen): every face is compared with its source on the first stills, before any render.
  -> File: `projects/mj-last-tour/proof/report/skin_before_after.jpg`.
- **Close-ups: check caption-over-face on the finish stills.** A letterbox from a WIDER crop of the source (Katherine, above her burned subtitle bar) reads better than synthetic pads.
  - It was a reframe he did not ask for, so it is flagged, with "full frame" as the revert.
  -> File: `projects/mj-last-tour/proof/report/katherine_before_after.jpg`.
- **The finish pass can make a 1-shot close-up painterly** (O2 30.95-31.68, over-sharp skin and lips). The hub recommends easing the sharpen on close-ups by default; his call this time.
  -> File: `projects/mj-last-tour/proof/report/o2_closeup_skin_fullsize.png`.

## 2026-12-04 · MJ LAST Tour: the Paris 480p upscale, his two rejections
- **His words** (typed in mj-last-tour-build; the hub verified them in the transcript):
  - STOP 1, full Iris x4: her face looked "mashed up AI-ish".
  - STOP 2, Proteus + raw source texture + grain: "the paris jackson video looks terrible so pixelated i said enhance it but preserve some of the human quality" (4 Dec 03:40 UTC).
- **Lesson:** judge an upscale A/B AFTER the real grade, sharpen AND zoom, on more than one frame and in motion. On a ~280 kb/s 480p source:
  - blending raw source texture back in re-adds the compression blocks;
  - Sharpen 40 and grain enlarge them.
- **Recipe now delivered, NOT yet confirmed by him:**
  - Proteus (compression .9) base + 35 % luma detail from a gentle Iris on a de-blocked copy;
  - chroma from Proteus, because full Iris moved her eye colour toward brown;
  - on her shots only: PRE sharpen 0 and Sharpen 40 at half; grain .008 after the grade.
  - Fine-detail shimmer fell to 44 % of the first export. It is clean but softer; Artemis read painterly.
  -> Log his reaction here. If he likes it, it becomes the AW default for <=480p interview sources.
  -> File: `projects/mj-last-tour/stop2/paris_v2_*.py`, `proof/report/paris_before_after*.{jpg,png,mp4}`.
- **A better source beats any upscale:** `E:\Bullshit Folder\Henry\` holds Part 01 of that Paris interview in 1080p, but her lines are in Part 2, which the job has only at 480p. A 1080p Part 2 is worth one search when YouTube is clear.

## 2026-12-07 · Speed + MJ "Can't Go Shopping" STOP 2 v2: "literally none" new effects, the lens read "cheap AF" (lesson → change made → file)
His words (to speed-mj-raw-build, 7 Dec 08:59 UTC, origin human, voice-dictated, excerpt): "I don't really see a lot of changes in the style ... I was expecting something you know some cool effects ... the circle going into that full overlay style that you did at the end with the Michael Jackson crowd overlay but I found that very cheap and not that expensive looking ... I'm really disappointed with the visual effects because there were literally none also a complete full overlay is missing of ishow speed in the crowd for some reason it's just black screen ... we need to turn it up a notch ... Only one was there and that was cheap AF".
- **"Creative editing on top of the base style" means visibly new moves across the Short, not one.** ADOPT.md capped a Short at 3 new layers, each only "where its beat exists", and that left ONE (the gold Memory Lens) → the style session now shows him a per-beat menu, unfiltered; the 3-layer cap is his to keep or lift → `research/aw-style-upgrade-2026-12-05/ADOPT.md` + its new menu.
- **A Shorts style upgrade learns from Shorts channels that do creative editing (500K+), not from explainer or documentary channels.** Most REFS.md references were out-of-lane long-form → the new brief: every menu item is a real-speed clip remade on THIS Short's footage, next to the 500K+ Short it comes from → the style session's brief, RUN.md ▶ STATUS of `projects/speed-mj-cant-go-shopping/`.
- **A new effect enters a review copy only after he has seen it move at real speed** (his standing rule for VFX). The lens went straight into v2; the build's suspects for "cheap": 20 frames of one held frame while it opens, then a whip blur, with Michael readable only about 0.4 s before the expand → nothing new enters this Short until he picks from clips → same RUN.md.
- **An empty overlay slot never reaches him as black.** O1 waited on YouTube and showed as a black screen in v2; he read it as a fault → HUB DELIVERY GATE item 5 (7 Dec): a pending slot keeps the base picture and is named on the first line of the hand-off. v3 (15:24) filled O1 from one paced pull.

## 2026-12-07 · Speed + MJ effects menu: what he picked from real-speed clips (lesson → change made → file)
His words (typed into speed-mj-raw-build, 11:04 UTC, after the menu clips were sent one by one): "Put the effect where you cross out the deli pack of gums and stuff put the put number two as well Put number three as well 4 too 5 as well but I don't know with the light leak like two glowing lines up here the letterbox lines for some reason so remove that ... but I want that lightly transition as well and don't do number 6 do number 7 adn leave the rest".
- **Showing each effect as a real-speed clip next to its 500K+ reference got a clear pick in one message**, after v2's single untested lens was called "cheap AF" → the per-beat menu is the way creative layers reach him → `research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu/MENU.md` (CLOSED).
- **On an AW Short, horizontal light-leak film bands read as letterbox glow lines.** He liked the E17 light-leak bridge but not the two lavender bands (y 470 / 1290) that sweep in with it → E17b keeps only the flare and the capped white → same MENU.md, v4 `build/fx/`.
- **Picked: E03b crossed-out list, E05 eye-line match cut, E09 "YO, IS THAT SPEED?" flood, E10a paparazzi flashes, E17b, E07 photo comes alive (replaces the Memory Lens). Not picked: E12, E14/E14b/E10b, E16/E18.** Log his v4 reaction here; a pick that survives his review becomes a candidate for the AW house kit.

## 2026-12-08 · Gambon × Felton: the 4 Dec "fifth telling" lock missed a 1.76M telling of the same story
- **The 4 Dec C3 YouTube pass found five tellings of the Ferrari story, the biggest 165K (`research/aw-hp-angle-2026-12-04/YT.md` § C3), and locked it at 60K as "the fifth telling". Affan then sent `dpaJPydk5bE` (Fabian, posted 25 Nov, 1,757,454 on 8 Dec), the same story, which none of those searches surfaced** → a freshness count is only as good as the biggest telling found: the report names that telling and its query, and a bigger one he brings voids the lock (another telling at 500K+ is proof the story travels, not a tax) → `research/aw-gambon-felton-2026-12-08/BRIEF.md` (teardown first, new lock).

## 2026-12-08 · Neverland Wasn't For Us final: "sound effects are cheap sounding"
- **On the delivered final (v3) he wrote in its session (7 Dec 19:44 UTC): "sound effects are cheap sounding give me a revamped mp3 file"** → the build re-did the SFX as 12 crisp airy swishes on the same moves (subscribe cues unchanged) and delivered the whole soundtrack as an MP3 for him to lay in himself (34.833 s, −14.1 LUFS, peak −1.6 dBFS, 320k, hub-checked) → `projects/neverland-wasnt-for-us/RUN.md` ▶ STATUS. Second "cheap" note this week after Speed + MJ v2's lens: SFX on AW Shorts follow memory `feedback-premium-sfx` (refined, subtle, never goofy) from the first build, not after his review. His ear on the new MP3 is still open.

## 2026-12-08 · Gambon × Felton raw cut: "what is this stop 1 stop 2 slop"
- **On the raw cut, he wrote in the build session (09:47 UTC): "what is this stop 1 stop 2 slop you have come up with yourself".** The words came from the hub: its briefs, and its own message to him ("go to STOP 2, or watch the raw cut first?"). Change: nothing he reads says STOP 1 / STOP 2 or any coined stage name. Say "the raw cut" and "the full edit". File: memory `feedback-no-stop-jargon`; hub hand-offs.
- **He used the pause itself.** He re-cut the raw cut on his own timeline: deleted the photo and two covers, dragged three face clips to V2 as overlay slots, laid music for timing. Then he sent a Tella walkthrough and "start the build". So the raw-cut pause stays. His timeline edits are the picture lock for the full edit (memory `feedback-creators-hand-is-not-a-bug`). File: `projects/gambon-felton-ferrari/BRIEF-STOP2.md`.

## 2026-12-10 · RDJ Explains Doom To Gwyneth: hub gate findings (lesson → change made → file)
- **Cut or closure?** Digital silence (−90 dB and below) before an onset is an EDIT; a −40s dip is a stop closure.
  - After an edit, the energy rise is the word, and w2v can run ~0.1 s late (I CAN NEITHER: 0.14 s late; the caption-sync flag fired only above 0.15 s).
  - After a closure, the rise can be the previous word (EXPLAIN THIS: the 4.79 rise was "to").
  - Change: the caption sync table flags any energy gap above 0.1 s that follows digital silence. Files: `projects/rdj-explains-doom-to-gwyneth/proof/qa/caption_sync.tsv`, HUB gate step 2.
- **The AW grade crushes deep hair shadow into a hard-edged black patch.** Seen on a sunlit podcast face (RDJ: the opening shot, plus 4 more of his shots the build then found). It wasn't there before the grade. The shadow crush is the cause, not pre-sharpen; a 0.07 shadow lift on all his shots fixed it. Scan: `projects/rdj-explains-doom-to-gwyneth/analysis/crush_scan.py` (flat near-black areas on face shots). The grade's pre-sharpen + saturation also mottle a dim film face (Mark III). Change: check a full-size crop of every face shot's darkest hair or shadow area; fix with a per-shot pre_sharp/shadow override, never globally. File: `projects/rdj-explains-doom-to-gwyneth/RUN.md`.
- **Tool notes from the build:**
  - Chronos came back one frame short again (S17 98 → 97; last frame cloned).
  - `matte.py` (person model) loses a non-person subject (Iron Man once the helmet shuts; hand-traced instead).
  - A 6 GB commit-headroom guard stalls a Topaz pass silently for 20+ min when his Premiere (15 GB) + Media Encoder are open. Log while waiting; a 3.5 GB floor worked.
  - Iris watermark test: sharpened edges read 4-10x, so the 6x threshold false-alarms; 12x, plus a full-size look.
  - The caption pop is scaled to the caption's length, so moving one caption changes its neighbour's animation too. Re-check both neighbours after any caption move.

## 2026-12-11 · Five pitches, one accepted as strong: forced joins (lesson → change made → file)
- His words: the Paris moonwalk is "the strongest one". Emma + Arabella "don't really connect with each other ... two bits force together". "Same goes with the mjolnir short ... horrible". Downey's credit speech "has potential but the ending can be better". Stewart: he likes the sequence, but the earlier Stewart Short "didn't do well", so "kind of iffy". Apart from Paris, none is close to the last research run.
- **The hub's guess at why he liked the last run more (unproven):** every join was direct. Radcliffe talks about Dominic and Dominic talks about Radcliffe's letter; Downey and Gwyneth are in one conversation; Paris tells one story. In this batch Emma talks about Columbus while Arabella talks about Emma, and the Mjolnir Short joined a film scene to a press-day prop.
- **NOT A RULE (his correction, 11 Dec):** the hub turned these notes into checklist rules 1b and 1c, and he had them removed: "we can't make rules right now ... we need to understand what goes viral and then set those things as rules", and "I don't like those rules are set from viral [Shorts] not from these type of things". Read it as: rules come from viral Shorts, never from one rejected pitch. These stay as his taste notes on five pitches.
- **Early numbers he gave on 11 Dec:** the Iron Man (Downey + Gwyneth) Short at 25,000 views; the Michael Jackson Short at 9,000 in its first 6 hours. His read: "basically nothing", "doesn't prove anything". So the last batch is not evidence for its shape either.

## 13 Dec 2026 · Michael Jackson TERRIFIED His Kids (full edit in code, notes not rules)
- Darkening a clip with clipped skin BEFORE the AW grade (gain/gamma) turned the highlight into a flat grey patch → use a small gain plus a low pre_sharp instead. File: `projects/mj-terrified-his-kids/full/finish.py`.
- The 'pink' transition opens on a full white frame over the face → swapped for 'green' (a gentle lift). Same file.
- **v1 went to him without the CapCut caption morph and without Topaz on the webcam, both in HUB DELIVERY GATE item 1, and he caught both.** The build missed them AND the hub passed v1 from a frame sheet ("no flaw seen") without ticking item 1 line by line. Change made: the hub now checks every gate item by name against the file before calling a delivery clean; a frame sheet is not a gate. v2 has both. File: `presets/youtube-shorts/abundance-wisdom/HUB.md` (this entry).
- His Tella walkthrough asked for the Thriller music on this Short ("we'll put the thriller music"): a one-Short exception to no music on AW, not a change to the default.
- v3 locked by Affan 03:47 ("stop rendering btw its locked"). Hub gate item 1 still showed two misses he accepted: a linear marquee pan (house moves ease out) and Topaz Chronos soft in-between frames on fast motion. Note, not a rule: scan fast-motion shots with `projects/mj-terrified-his-kids/full/softdips.py` before delivery.

## 13 Dec 2026 · Anthony Joshua near and dear (research notes)
- The research session fetched YouTube captions with yt-dlp `--write-auto-subs`, which the download rules forbid, and got HTTP 429, blocking YouTube for every lane. Note: put "no `--write-subs` / `--write-auto-subs`" by name in every research brief, not only "no captions".

## 18 Dec 2026 · Downey Copied A HOTEL Worker (his notes on v1, given in the build session, verified in its transcript)
- **An inserted clip with intentional pauses: halve the pauses, never a tight cut.** His words: "cut the pauses in half ... if it's a 3 second pause maybe turn it" into 1.5, "for the sake of my short form retention". Change made in v2: 8 pauses halved (stage line 13.75 s → 10.0 s) with 3-6 frame dissolves and 60 ms audio crossfades. File: `projects/downey-copied-hotel-worker/` (RUN.md). One job so far: a lesson, not yet a rule.
- **Head-to-toe wide shots: move the person down until the face sits just above the caption line** (his note: the face was "all the way up above and very disconnected with the captions"). Fill above with the blurred plate + white line (the Jimmy treatment). v2 moved both wides down 330 px (face y ~440 → ~770). Matches [[feedback-captions-just-below-lips]] in spirit: captions and face read as one unit.
- Tool notes (also in `lanes/chat-only/lab-notes.md`): `build/zoom_layers.json` is NOT regenerated by `run_finish.sh`; rerun `finish.py centers` after any timeline change or every later zoom runs on stale times. Topaz Chronos can return a short clip one frame short on every retry: pass that shot through (topaz False) when its source is clean 4K.

## 18 Dec 2026 · YouTube 429 again from a subtitle fetch (aw-velio-ideas18, Collider Ih8lOTaCnHk, 07:41 PKT)
- The session fetched captions with `--write-auto-subs --write-subs` to find Grint's lines and got HTTP 429, blocking YouTube for every lane, the SAME mistake as 13 Dec. The hub's go message said "a -F ... and a section around the Ron lines" but did NOT name the subtitle ban, so the 13 Dec lesson was not applied by the hub either. Change made: every hub go message for a YouTube pull now names "no --write-subs / --write-auto-subs / --list-subs, no captions of any kind" in the message itself. Lines are found from our own transcripts or Velio's transcript tools. File: this entry; flag `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` (07:42).

## 19 Dec 2026 · "the last overlay" means the last one in TIME ORDER (Marlon v9 fixed the wrong shot)
- Lesson: his v8 note "the last michael overlay is too much to the lft" meant the O2 podium close at the very end (~33.6-34.58 s). The session re-framed AI2 (16.18-19.02 s, the last of the two NEW slots) and the hub relayed it without checking which shot. He had to say it twice.
- Change made: before relaying a note that names a shot by position ("last", "first", "the one after X"), the hub lists the shots in time order, measures the named one on the delivered file and puts its time range in the brief.
- File: this entry; the hub brief to marlon-raw-build (19 Dec).

## 2026-12-20 — eight full edits rejected: "not even the base editing"
- **Lesson:** a full edit built on a lean compositor (no Topaz, head lock, grade, zoom table, kit gates) is not an AW edit, and the hub called four of them finished. Affan: "This is literally not my style", "these are not even drafts and you're portraying them as final renders", "how can you make eight ... with 3% usage".
- **Change made:** all eight are rebuilt on a fork of `projects/hp-literally-the-trio/build/` (the engine behind the shipped `Hermione Final YT.mov`), base style first, then a creative layer unique to each, pilot first (Thor) through a hub gate with full-size side-by-sides against Hermione Final YT. A code build is budgeted at the measured 4-6 %, split across the weekly reset when needed, never cut.
- **Files:** `research/aw-ten-2026-12-19/REVISION-BRIEF.md`, `memory/feedback-aw-full-edit-house-engine.md`.

## 2026-12-21 — Humble v2 pass 1 rejected by Affan (typed in the Humble session, 01:06 PKT)
- **Lesson:** a talking head in a top window with a dark, empty blurred bottom half is not AW. His note: Prince goes in LETTERBOX in the MIDDLE of the frame, one glowing line on top and one at the bottom; Paris in letterbox or full screen, never the blurred split; a B&W key must hold through every light leak and transition across the whole quoted span (pass 1 flashed her back to colour in the leaks); "don't you actually watch the video you make".
- **Change made:** Humble rebuilds every talking head in a centred band (y658-1266) with two glow lines and the blurred twin around it, captions inside the band under the lips, B&W key 11.16-17.30 through both leaks; every build now looks at a contact sheet of every half-second before its finish render. Thor and Damon told the same.
- **File:** `projects/mj-kids-stayed-humble/RUN.md`.

## 2026-12-21 — Affan on Humble v2 + Damon v2 (typed in the hub)
- **Lesson (captions):** "Caption should constantly be just one place only." Humble v2's captions sat under the lips in the talking-head band (~y1165) but jumped up to ~y955 over the inserts (photo, Super Bowl/Bad Tour, mansion split). ONE caption baseline for the whole Short, through every insert and transition. **Change made:** Humble v3 locks one baseline; the hub checks the caption y on a 0.5 s sheet before any Short goes out. **File:** `projects/mj-kids-stayed-humble/build_v2/`.
- **Lesson (red ink):** "Remove the red blob." FX-15 Red Ink Bleed rendered as a large flat red shape at the frame edge (Damon, 23-33 s) and read as cheap. **Change made:** removed in Damon v3. Don't use FX-15 on AW Shorts again unless it is real ink texture at small size and Affan has seen a test frame. **File:** `projects/damon-cruise-safety-guy/build_v2/`.

## 2026-12-21 — hub gate catches on the rebuilds (Thor, Paris)
- **Lesson (caption words):** a fork carries the old Short's `captions-plan.json`. Paris's caption layer was rendered with the HUMBLE Short's words while its own `captions.txt` was right, and its stills were reported as passing because only position was checked. **Change made:** before any stills or finish render, READ the words on 20+ frames against this Short's `captions.txt`; the hub does the same. **File:** `projects/paris-earned-neverland/build_v2/captions/`.
- **Lesson (captions vs lips):** a half-second sheet missed Thor's caption over Mackie's lower lip (~21.2 s). **Change made:** frame-by-frame caption check on every shot where a face looks down.
- **Lesson (place labels):** a place pill must match the footage it sits on. LAS VEGAS sat on a stand-in clip of Paris, France. **Change made:** pills go on the speaker's face or on real footage of that place.
- **Lesson (light leak vs the face rule, 22 Dec):** "faces never flashed out" is about the colour grade. The hub pulled E17 out of Dumbledore and Paris's session cut its white lift to 0.16, both by misreading that rule; both reverted. **Change made:** E17 stays at the house `WHITE_CAP = 0.40` (trio, Thor, Humble); a transition is judged against the same cut in a shipped Short, not against the grade rule.
- **Lesson (the file he watched is the file that ships, 22 Dec):** a session queued a re-render under the same "v2" name after the review had gone to his phone. **Change made:** once a review is sent, that master is frozen; any later change is a new version number and a new review.

## 22 Dec 2026: 2-3 frame warps on faces (Affan, Paris v2 and Tom Cruise v3)
- **Affan:** "you can see literally Paris's nose warping like for two to three frames ... it's definitely something that needs to be fixed before we ship these shorts". The hub had passed both Shorts.
- **Cause:** stage A's optical-flow in-betweens (Paris 1148 of 2139 frames, Tom Cruise 1144 of 2290 face frames) tear on fast moves; Iris at 270 px wide sharpens the tears, repaints teeth and turns skin pinker; overlay setups missing from `pre_sharp` are sharpened at full strength.
- **Change:** real source frames only, Iris at 540 px with 35 % of the input kept, archive video overlays at 0.25 -> `lanes/chat-only/aw-real-frames/README.md`.
- **Gate change:** half-second sheets cannot show a 1-3 frame fault. Every gate now includes 8 consecutive 60 fps frames of the FINISHED file, at full size, at the fastest move of each face shot.
- **Matt Damon's zooms:** Affan wants the zoom to carry an impersonation: wide as himself, tight as the other person, back out after -> Tom Cruise v4 (his reaction still to come).
- **Correction, same night (Affan on Paris v3):** "paris call her daddy footage is now jittery af". Held 24 fps footage stutters inside 60 fps (jerk 7.18 against 0.93 in v2); the hub passed it on stills only. **Change made:** every video shot under about 50 real fps gets Topaz in-betweens from the real frames (held 30 fps was 5-10 times rougher too: Tom Cruise S13-S18, about 20 against 2), and every gate measures motion with `lanes/chat-only/aw-real-frames/jitter_all.py`.
- **22 Dec 2026, Tucker v6: the label named the wrong dog.** Three "Tucker" shots came from a video filmed 11 weeks after he died; the dog was his son Todd. The brief said so in its source table, and six versions passed every picture, motion and sound check. *Change:* for every shot with a name label, or one a line says is a certain person or animal, NOTES_CHECK.md names the source and its date and says how we know who it is. The hub checks that row against the brief before anything goes to Affan.
- **22 Dec 2026, Dumbledore v5 and Speed teacher v6: two faults the numbers hid.** A repainted strip jumped in both the old and the new version, so the comparison passed it; and a rule of the hub's (Iris off on two shots) left the opening shot blocky. *Change:* a repaint is measured for its own movement, and the opening and closing shots are always compared with the last version at full size, side by side -> `lanes/chat-only/aw-real-frames/README.md`.

## 22 Dec 2026, 10:30: what Affan changed himself on Paris before uploading (read from `Earn Final YT.mov` beside our v5)
- **The stuttering clip:** he starts the waving shot about 14 frames later and stretches the rest over the same slot (roughly 0.8x, estimated from the frames). It hid most of the stutter: 84 of 86 steps move, against 77 in v5. -> When a short archive clip stutters, a later start at 0.8x is a fix he accepts.
- **The ending:** 29 frames shorter, with a fade to black over about the last ten frames.
- **The sound:** he adds the music himself (AW Shorts ship without a bed), about 8.6 dB under the voice here. His 12 upload copies measured -16.6 to -22.2 LUFS, ours are -14. That is his mix, not a fault; do not change it, only tell him if he asks why a Short sounds quiet.
- **Hub mistake:** the hub kept rebuilding Paris and Humble without looking at the channel, and both were already public. -> Before every rebuild or new version, list the channel's latest uploads (`yt_api.py hub playlistItems playlistId=UUbLhNRQjyvNTqluyjKiJ8jw`, 1 unit) and look for a new `* Final YT.mov` in Final Renders.

## 23 Dec 2026: Affan on Tucker v8 ("the short is good ... the transitions are bad everything else is fine")
- **No ghost dissolve (FX-37, type `ghost`):** a frozen frame of the other shot shows through, then the shot starts to zoom. -> Fade to black at the cut, both sides live, push-in already moving. File: memory/feedback-no-ghost-or-morph-transitions.md
- **No morph (type `e05` match cut; FX-43 Tape Morph is the same family).** -> Same fade to black.
- **He asked why it took so many versions.** -> Step through every transition frame by frame before the first hand-over; the hub's gate checks transitions for frozen or see-through frames.

## 23 Dec 2026: Doomsday reviewers v3 -> v4 (hub gate)
- **Lesson (captions vs lips, again):** the hub's first pass checked only the shots that looked risky and missed a caption on Kermode's mouth at 20.6 s; the build session caught it. **Change made:** the gate strips EVERY talking shot at 6 fps (crop y620-1380) and checks each caption against the mouth. A dropped head is fixed by putting that shot in the letterbox, which makes room without moving the caption line.
- **Lesson (named shot):** Affan named Doom's two fingers and the default centre crop cut them in half. **Change made:** when he names a detail, the crop is set on that detail first, then checked at full size.
- **Lesson (bright footage):** the brightness hit on a cut (30) turned Kermode's skin and hair white; 12 keeps the detail. Lower it per shot when the footage is already bright.
- **Lesson (Topaz on lightning):** the chr-2 motion model pulses soft and sharp on lightning; apo-8 holds better (build session's finding, shots at 11.9-13.1 s). **Tool:** `projects/youtubers-destroy-doomsday/build_v3/build/sweep.py` sweeps every speaking shot for captions on the mouth; copy it into the next fork.
