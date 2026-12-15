# BRIEF: "Michael's Disguise Didn't Fool Marlon" (AW Short, S5), from Affan's Tella direction

- **15 Dec ~14:55 — real overlays chosen (build/overlays/ovdef.json, previews in overlays/o2/prev2.jpg, overlays/yt/prev3.jpg).** S14 WALK = O2 2009 press-event news clip (`mj-showed-his-mother/src/BScf_tZsiaw.mp4`, 3840x2160, 10.5-11.5 s: Michael steps off the bus and walks toward camera, sunglasses, guards; sharp, full 9:16 fill, scale 0.95). S15 BODY = same clip 13.45-14.8 s: Michael hurries up the stage steps, hand to face, arm out (body language; he is not speaking in it). S19+S20 SWARM = The Hollywood Fix airport clip `B1hmd7InrTg` (1080p H.264 copy of 1980s SD footage, pace.sh, video only): 36.3-37.2 s Michael between guards and photographers, then 41.95-43.34 s at 0.75x, close, hands reaching, red jacket. Soft (SD origin), so it runs in the house LETTERBOX band 370-1470 with the blurred twin behind; the band crop starts at source y 150 so the corner watermark (x 1232-1861, y 18-132) is never in the picture. Source picture is x 188-1747, so the crop centre stays inside 660-1281. Stage A chunks 1343-2075 re-rendering (win/stagea_chunks.sh); Topaz after that.

## ▶ STATUS: resume here (15 Dec 2026 ~13:30 PKT, his direction is read and resolved; the full edit waits for his go + the Higgsfield credit OK)
- His Tella: https://www.tella.com/video/affans-video-bznv0biy, "Michael Jackson Video Editing Instructions", 3:10, sent as a bare link in chat
  (no "start the build" typed with it). Ingested silently: `direction/guide.mp4`, `direction/tella_words.json` (word times),
  `direction/frames/` (26 frames + a timecode sheet). Nothing was played.
- He opened our sequence, trimmed it to **34.58 s** (we delivered 39.67 s) and dragged 7 clips up to **V2: those are the overlay slots**.
  Read back from his live timeline at 13:13 (read-only, his playhead at 34.32 s unchanged): `premiere/readback.tsv`;
  our delivered state is kept in `premiere/readback_delivered_0616.tsv`.
- His hand is a decision. Not one word was removed: only pauses and edges (all 127 delivered words still sit in a clip).
- **15 Dec ~14:10 update:** the hub ruled the Tella = the full-edit go (Higgsfield excepted, see RUN.md). The code build is under way on his 34.58 s cut
  (ABW12 read-only). Style-catalog pass written first: `CATALOG-PASS.md`. Built so far: timeline, tracking, dialogue (-17 LUFS), mix, captions
  (50 layers, two sync measures), stage A render running. Real overlays for WALK / BODY / SWARM are being sourced (`overlays/SCOUT.md`,
  `overlays/o2/`, `analysis/yt/`); AI1 / AI2 keep the speaker's picture until his credit OK. Still nothing written to the sequence.

## His words (Tella, in order; the screen audio was NOT muted: our cut plays under him, his voice is in between)
1. (0:00) "visiting Disneyland, use that here." Then (0:31): "If you can't find like overlays ... you can artificially generate it, you
   know, in that vintage 2000 aesthetic ... through Higgsfield, make a slow motion video. We have done that in the past ... people like it."
2. (0:50) "Actually, you know what, I prefer that. Make Higgsfield ... artificial animated slow motion type overlays for these, whatever
   Paris is saying ... But keep it somewhat realistic ... We don't have to go too overboard with the animated cartoonish aesthetics. Keep it
   like close to realistic."
3. (1:34, playhead on Marlon's "how did you know it was me?") "Same thing here."
4. (1:47) "For here we will use ... the actual real overlays, not the animated ones ... I know how you walk, so Michael Jackson walking."
5. (2:00) "I know your body language. And here's just Michael talking or laughing, you know, while walking ... something which screams body language."
6. (2:40) "of trying to experience what we take for granted ... here you will use a real overlay, Michael being overwhelmed by paparazzi and stuff like
   that, you know, when he's coming out or something ... just use the highest quality footage available of Michael Jackson getting swarmed and
   swarmed by the public. Absolutely." (3:00) "And then yeah, just fade to black."
7. (3:03) "Again, creative effort, editing on top of the base style, Abundance Wisdom."
- 2:15-2:21 "What is this? ... Whatever." is a Windows "open with" pop-up on his screen, not a note.

## Where each note lands (timeline seconds in HIS current sequence; the V2 clips are the slots, found by the playhead at each "here")
| Slot | V2 clip(s) | Time | Speaker line under it | What he wants |
|---|---|---|---|---|
| S1 | V2 0-1 | 3.93-9.17 (5.23 s) | Paris: "was happiest when he was like in disguise and he could like we went to Disneyland several times and" | **Higgsfield AI**, slow motion, vintage 2000s look, close to realistic (not cartoonish) |
| S2 | V2 2-3 | 16.18-19.02 (2.83 s) | Marlon: "He turned to me and said, Marlon, how did you know it was me?" | **Higgsfield AI**, same look ("same thing here") |
| S3 | V2 4 | 23.33-24.33 (1.00 s) | "I know your walk. I" | **Real** footage: Michael walking |
| S4 | V2 5 | 24.33-25.68 (1.35 s) | "I know your body language." | **Real**: Michael talking or laughing while walking (body language) |
| S5 | V2 6 | 31.83-34.58 (2.75 s) | "of trying to experience what we take for granted." | **Real**: Michael swarmed by paparazzi / the public, the highest quality available. Then **fade to black** at the end |
- Everything else stays on the speaker. Audio stays on A1 under every slot (the V2 clips only carry the picture we replace).
- The whole Short then gets the AW house style: `projects/mj-son-step-outside/` as shipped (Topaz, head lock, zoom table, transitions,
  captions, mix, AE grade), per SESSION-START. His words: "creative effort, editing on top of the base style".

## His current cut, word for word (34.58 s)
1. INTERVIEWER: "What do you think is happiest, your dad?" PARIS: "I would probably say he was happiest when he was like in disguise and he could
   like we went to Disneyland several times and he would be in disguise and he could just act like normal."
2. MARLON: "I walked up behind him and said, Michael, what are you doing in this store?"
3. MARLON: "He turned to me and said, Marlon, how did you know it was me?"
4. MARLON: "I told him, you're my brother. I can spot you anywhere, regardless of your makeup. I know your walk. I know your body language. And those shoes did not help."
5. MARLON: "Michael wore the same shoes wherever we went. But I guess that was his way of trying to experience what we take for granted."

### What he changed from our 39.67 s delivery (all pauses / edges, no word cut)
- **Correct reading of a readback row: the true source span is `in + (end - start)`.** Premiere's `outPoint` column reads about 0.233 s too far
  (BUILD.md § 4 of the house template says the same). My first pass used `outPoint` and wrongly reported two "doubled words". **There are none:**
  V2 1 ends at mezz 20.017 exactly where V1 3 starts, and V2 4 ends at 31.333 with V2 5 starting at 31.517 (a 0.18 s cut).
- Paris: cut the 0.77 s pause inside "he ... was happiest" (mezz 13.517-14.283) and 0.50 s after "could" (17.433-17.933); the question and the
  answer are joined with the "Um" and the gap gone.
- Marlon: row 2 "store?" tail trimmed ~0.15 s (word still whole by the word file; check by ear), rows 4-5 trimmed to his taste; the
  CRAWL/label/SUBSCRIBE markers moved with the cut.

## Shot list for the two AI slots (NOT generated: needs his OK on credits)
Model Kling 3.0 (pro), 9:16, sound off, 5 s. **Quoted live 15 Dec: 8.75 credits per 5 s clip** (balance 1057, plan pro).
- S1a (Paris, "in disguise ... Disneyland"): slow motion, vintage early-2000s camcorder look, warm grain, a man in a cap, big sunglasses and a scarf
  walks away from camera through a crowd toward a fairytale castle in a theme park. Seen from behind. Nobody recognisable.
- S1b (Paris, "he could just act normal"): same look, close on the same man's hand pulling the cap lower and pushing his sunglasses up, small relieved
  smile, face mostly covered, soft sunlight. Head angle locked.
- S2 (Marlon, "how did you know it was me?"): same look, a man in a cap and sunglasses stands in a record-store aisle, turns his head toward
  the camera mid-step, slight surprise. Slow motion.
- Total 3 clips = **26.25 credits**; allow one retry each: **at most about 53 credits**.
- Rules: no text in any shot (generated digits and signs morph), no children, no logos; a generic disguised man, not a copy of any real
  person's face. Scale to 1080x1920 in the edit, then the same Topaz/grade as the rest.

## Real overlays to source (on his go; downloads only through `pace.sh`, no captions, HD, stop on a bot check)
- S3 Michael walking, S4 Michael talking or laughing while walking: video, no stills. S5 the crowd / paparazzi swarm: his words, "the highest
  quality footage available". Full-size quality check per clip; check every clip edge for promo frames; no child other than his own; no silence over 2 s.
- Search E:\Bullshit Folder first, then YouTube.

## Defaults chosen (change with a word)
- The two AI slots stay generic (no real person's likeness); the real slots use real footage.
- Fade to black = a short fade of the picture at the very end (about 0.5 s); the voice finishes first. His words give no length.
- The CTA slots: SUBSCRIBE SLOT 1 now sits 5.65-8.45, inside S1; slot 2 20.82-23.62. Prompts are low graphics, so they can stay over the overlays.

## Gates before building
1. ~~His full-edit go~~ **GIVEN (hub, 15 Dec ~13:50 PKT):** the hub reads the Tella as the full build prompt, citing his words in aw-mj14 (origin human, 2026-12-15T00:28:42Z): "you can start the build of them inside of Premiere Pro so that I can give you the edit video S that you can start the edit afterwards after I give you the actual creative direction videos for it".
2. **Higgsfield: HOLD.** Spend only on his own yes (the hub is asking him: 3 clips, 26.25 credits, up to about 53). The two AI slots stay OPEN in the build (they keep the speaker's picture, never black) as a swappable layer.
