# BRIEF: the full edit of "Her Worst Student Got Famous 😭" (AW Short)

**His go (15 Dec 2026, typed in this session, ~12:40 PKT):** "go full edit bas style + creative effort editing" + his Tella
https://www.tella.com/video/affans-video-20w2cvw2 . ("bas style" = the AW base style, README §§ 1-13; "creative effort" = approved layers on top,
README § 14 / HUB gate 5.)

## Sources
- **His Tella (4:26, recorded 15 Dec ~12:36 PKT):** `tella/guide.mp4` (curl + ffmpeg, no browser, nothing played), transcript `tella/guide.txt` +
  `guide.words.json`, frame sheets `tella/sheet_all.jpg`, `tc_all.png` (his playhead timecode at every 4 s), `mon_b.png`. The screen audio was NOT
  muted: his cut plays under his voice, so the transcript mixes the two; his own words are the ones about framing.
- **His live timeline, read-only 15 Dec 12:47 PKT** (`premiere/readback_1247.tsv`; my own raw cut is `premiere/readback_mine_raw53.tsv`). It is
  **45.183 s**, not my 53.03 s. His Premiere view was on "Michael Shut Down Toy Stores - raw cut" (playhead unchanged, proved by the run).
  The recording's program monitor reads 31:05 for its duration, but his playhead reached 42:49 in the recording, so that field is not the length.
  **Re-read and diff his timeline right before the render.**

## His timeline = the picture lock (his edits are decisions)
He dropped my row 1 (the chapel opener "I ain't had no friends") and the middle of row 13 ("See? It's because of me ... Thank you."), kept my
rows 2-12, and RE-ADDED "So watching [the] Super Bowl with my family. / Yes." from the source (tl 3.78-6.67). He set his own Position/Scale on
several clips (hug 194 %, the wide two-shot 131.78 %, the end hug 226.78 %).

| # | tl s | source (VOD) | words |
|---|---|---|---|
| 1 | 0.000-1.383 | 1058.87-1060.50 | (hug) My worst student. |
| 2 | 1.383-2.517 | 1060.25-1061.62 | Oh, don't say that. (Speed) |
| 3 | 2.517-3.783 | 1065.68-1067.20 | I have to tell you the story. |
| 4 | 3.783-6.150 | 1067.33-1069.93 | So watching [the] Super Bowl with my family. |
| 5 | 6.150-6.667 | 1069.70-1070.45 | Yes. (Speed) |
| 6 | 6.667-9.717 | 1070.80-1074.08 | And they have this commercial, I believe it was Dick's. |
| 7 | 9.717-13.217 | 1075.60-1079.35 | And a famous football player is riding a goat. (V2 goat ad 11.517-13.217) |
| 8 | 13.217-14.850 | 1080.20-1082.08 | Tom Brady. (Speed) / Yes, Tom Brady. |
| 9 | 14.850-17.950 | 1082.32-1085.95 | And then all of a sudden, you come out and you do a somersault. (V2 flip ad 16.100-17.950) |
| 10 | 17.950-19.550 | ad 25.60-27.45 | Hm, that's cute. (Suni Lee, in the ad) |
| 11 | 19.550-22.183 | 1088.38-1091.75 | And I said to my family, I know that kid. |
| 12 | 22.183-27.983 | 1091.70-1097.75 | And my son says, "No, you don't. There's no way." You are his idol. And he said, "There is no way." |
| 13 | 27.983-32.250 | 1097.77-1102.75 | And I said, "What's his name?" And my son said, "You tell me." I said, "Darren Watkins." |
| 14 | 32.250-36.933 | 1102.62-1107.55 | And my son all of a sudden gets on his phone and is telling all his friends. / That's crazy. (Speed) |
| 15 | 36.933-42.100 | 1130.80-1136.85 | You wrote me up. You was the only teacher who wrote me up. / Did it make you a better person? / It did. / See? |
| 16 | 42.100-45.183 | 1141.22-1144.55 | Thank you so much, Ms. O'Connor. Oh my gosh. I'm very proud of you. (ends on the payoff) |

## His notes, mapped (Tella time -> his words -> where in his cut -> what the build does)
| # | Tella | his words (short) | where | build |
|---|---|---|---|---|
| N1 | 15-22 | "for this, if we do it in a very zoomed-in letterbox format I think it will be a lot safer" | the hug opener (tl 0-1.4) | **withdrawn by N3** |
| N2 | 25-40 | "keep track of them by left and right motion tracking, not face to face: two people can't be head tracked at once" | two-person shots | when both must be in frame: a left-right follow only, no per-face lock |
| N3 | 103-131 | "I actually screw it, don't do it in letterbox, keep it zoomed but head track it: both people in frame when it's both, one person when it's one. Here she's speaking so she is the priority, but when he says yes, he is the priority" | rows 1-5 | **9:16 zoom (his 177.78 %), no letterbox on the talk shots.** Hug opener: both faces. Row 4 (her): head lock on O'Connor. Row 5 "Yes": switch to Speed |
| N4 | 59-67 | "I can zoom the commercial out also" (over the goat ad) | V2 goat (11.5-13.2); the flip ad (16.1-17.95) the same | the two ad cutaways: **zoomed out = AW letterbox** (the whole 16:9 ad in the band, blurred twin behind, glow bars). Hub/gate: his word was "the commercial", I applied it to both ad cutaways |
| N5 | 134-143 | "for this part we're gonna keep it at Speed instead of the teacher, even though the teacher is speaking" (playhead 9.5-11.3) | row 7 first half, tl 9.717-11.517 | **Speed is the head-lock subject**, O'Connor speaking over his reaction |
| N6 | 146-162 | "pull their faces down, because the captions are gonna be somewhere here, so faces all the way up doesn't make sense" | whole Short | head-lock Y: nose at y~820 (lips ~900), captions just below the lips (y940-1130, the base caption line) |
| N7 | 162-179 | "again, when she says 'and I said to my family' put it here / keep it at her" | row 11 (19.55-22.18) | O'Connor |
| N8 | 180-197 | "why have you tracked so much, bruh, it's a raw build. Put this in your memory: don't head track stuff when I've not given you the full build prompt" | about my raw cut's follow keys | noted for the hub's memory (message sent); here the full build prompt is given, so head lock IS built |
| N9 | 197-214 | "keep this part at her ... keep this at her as well" ("no way ... what's his name ... you tell me") | rows 12-13 up to ~29.4 | O'Connor |
| N10 | 215-225 | "but for here, keep it at Speed" (playhead 29.4-29.7: his arms-crossed laugh) | row 13 from ~29.65 ("Darren Watkins") to 32.25 | **Speed** |
| N11 | 228-238 | "you wrote me up ... when they're both speaking, when they both have to be in frame, zoom it out, let's put it in letterbox" | row 15 (tl 36.93-42.1) | **AW letterbox on the wide two-shot** (his Scale 131.78 window) |
| N12 | 242-248 | "for this part we're just going to zoom in because they're hugging" | row 16 (tl 42.1-45.18) | his zoom-in on the hug (Scale 226.78), kept |
| N13 | 262-265 | "and just fade to black at the end. Start the build." | the end | picture + sound fade to black over the last ~0.7 s |

Nothing else was asked: no music, no stills, no extra cards.

## The base kit (README §§ 1-13, HUB DELIVERY GATE item 1)
Topaz (Iris on the head-locked singles, Chronos for the 24 fps ad, no Iris on the wide), head lock on same-camera jump cuts (Y per setup), zoom per
shot (§ 3 table), the AE grade look, glow bars on the letterboxed shots, captions (base line just under the lips + the CapCut pass), the two
subscribe pills (§ 12, outside the 0-5 s hook, the payoff and the label), SFX on every graphic, the voice-first mix, `source_share.py`, the sync
table. Labels: from the raw cut's two slots only where a shot still carries them. End screen OFF.

## Creative effort on top (his "creative effort") = two ADOPTED layers, each where the beat exists, each removable, gold only
He picked "All five in § A" on 5 Dec; the lens was the one he called cheap, so no lens. Max 3, never in the 0-3 s hook, never over a face wash.
1. **Hidden Answer** on "What's his name? ... Darren Watkins" (tl ~28.0-31.2): the question is spoken, the answer comes 2-3 s later and is NOT said before the
   pill (README § 14 row). Pill text = his spoken words only (D2). Name by ear: the machine hears Aaron/Gary; Speed's name is Darren Watkins.
2. **E05 eye-line match cut** at 19.55 (Suni Lee's close-up -> Ms. O'Connor's "I know that kid"): an 8-frame eye-locked dissolve joins the two faces on one eye line. (Colour Isolate was considered and left out: a matte on two moving people inside a letterbox band; offered, not built.)
Both are timeline picks: delete `reveal` from `build/layers.json` (and `fx` for E05) to remove one. Offered, not built (he has not seen them move): Colour Isolate on "You wrote me up ... It did", FX-37 Ghost Dissolve.

## Open calls for him (non-blocking, in the hand-off)
1. N4 applied to both ad cutaways (he said "the commercial"). 2. N5/N10 "keep it at Speed" read from playhead timecodes, not words. 3. The Hidden Answer name.
4. SOP rule 1: two people speak on camera; source share is ~98 % one stream (he approved the stream as the one source at the raw cut).

## Cost (quoted, SESSION-START)
About 4-5 % of the weekly cap (about $90-110; 1 % = $22), none of it GPU dollars. Stay inside 5 %. Batch steps, no subagents.
