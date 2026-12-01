# NickEh30 Part 2, text sequence v1.4 (30 Nov 2026): BELOW THE BAR, NOT APPROVED, waiting for Affan's OK

**NOT max effort yet:**
1. **Nothing heard by ear** (silence rule).
   - Quotes come from CPU faster-whisper *small* (free RAM was 1.4-1.9 GB, so no large-v3) plus burned-in captions. Its word-level times did not save, so every window below is a **segment** time, and word edges are unmeasured.
   - Speakers were read from mouth movement on cam crops only.
2. **YouTube proof per beat is by title only.** All 25 of today's API searches are spent, and the YouTube flag stops seeing which Short holds which beat.
3. **Instagram 5 of 10 searches, TikTok 0.** The permission check refused one navigation and I did not work around it.
4. **The fortune-teller scene's clean source is not pulled.** It is the X post's video inside YourRage's stream; the source of record is Nick's Twitch VOD (§ 6).
5. **Not done:**
   - no anchor/Topaz test;
   - Speed (1.07M) and Kai not sourced (Speed is YouTube-only);
   - other reactor voices beyond these 10 channels not searched.
6. **Twitch pacing:** the 35 clips were pulled about 5 s apart before the hub's 180 s rule reached the helper. No block or error. Logged.
7. **Reviews:**
   - Fable advisor: once on v1.
   - Cold read: once on v1.1. Its 10 defect groups are applied here: beat 2 re-described as a car on a winch (not a hanging), the windows re-timed, the doubled footage removed, Stable's line cut, the ending moved to the scream, the promo frames and subtitles flagged, and the 24 h upside named as lost.
   - Fable advisor on v1.2: its 4 checks are applied in v1.3. Beat 1 re-timed off the burned captions. Beat 2's speaker split marked unknown (both mouths move). The Thanksgiving beat added (proven 1.04M / 523K). WestJett's narration rejected. YourRage's read made voice-only (no lip-sync break).
   - A narrow re-read of v1.3 found 14 small defects; all are fixed in v1.4. No full cold read was run on v1.3/v1.4.

**What was done:**
- Twitch 7-day clip lists for 10 channels, Nick's 30-day clip list and his VOD list (`api/`).
- 35 Twitch clips downloaded, transcribed and contact-sheeted (`CATALOGUE.md`). Key frames looked at by me.
- YouTube: s05-s09 and s24-s25, 30 Short details, 6 comment threads.
- Instagram: 5 searches, 7 posts (`IG-LOG-NICK.md`).
- Web: 1 fact check (the fortune-teller scare is scripted).

## 0. Verdict, and the hub's 500K question
- **Below the 150K bar. Locked 75K** (80 % band 20K-350K). P(≥ 150K) ≈ 22 %. **P(≥ 500K) ≈ 5 %: low.**
- **Why at Part 1's level:**
  - our own 26 Nov Short in this exact format is at 82,785;
  - the family-friendly contrast and Jynxzi as reactor are shared with it;
  - only the bits are new;
  - the wave peaked 27-29 Nov.
- **The format elsewhere:** the best reactor-channel Shorts run 1-7M. Those are clipper uploads (iboclips, JB4Clips, StreamerHQ), not the streamers' own channels.
- **What 500K would need:**
  - posting within 24 h of the peak: **already lost** (the earliest post is 1 Dec);
  - a top face and the contrast in second 1 (beat 1 does this);
  - ≤ 35 s with hard cuts;
  - the viewers' own title;
  - a second famous face (Speed's "CHAT WHAT HAPPENED TO HIM???"), which is YouTube-only today.
- **Plainly: this is a Part 2 at Part 1's level, not a 500K shot.**

## 1. The arc (one story)
**Kids watch NickEh30's Fortnite videos. In GTA 6, other streamers watch him burn people, shell a beach full of umbrellas with a tank on Thanksgiving, and dangle a dead driver's car off a bridge ("what if we got someone who's actually alive"). Then, in an NPC scene from his run, a fortune teller breaks the fourth wall and backs away screaming "Get away from me!"**
- **Shape:** escalation → a payoff the game itself delivers.
- **Every menace word is a streamer's or Nick's own.** AW adds only quote cards and the true 4th-wall card.
- **The scare is scripted for every player** (Affan's call whether the card adds a small "scripted" note; it is honest but blunts the payoff) (GTABase: she sees the player behind you, screams, and drives off). So nothing in the Short says she fled because of Nick. YourRage's own line sets it up as what it is: "an NPC broke the fourth wall" in Nick's run. Expect comments saying she does this to everyone.
- **The viewer gets:** the family-friendly streamer's GTA 6 run is the scariest thing streamers watched this week.

## 2. The sequence (~40 s with every line whole; beat 3 is the cut if it runs long, to ~33 s; segment times in the downloaded clips; word edges to measure at the build)
- House kit (Jafaar). Captions just under the lips. Face cams labelled with the name (never blurred).
- Chat, viewer counters, donation bars and the X screenshot are blurred or never shown.
- Nick's **"Code NickEh30" lower third and stream-title banner are promo frames:** crop them out or cover them in every beat.
- **Burned-in word captions** (purple highlight) on Jynxzi's and Nick's streams: crop the bottom ~12 % of the stream picture, or our caption band covers them.
- Two subtle subscribe prompts. No music bed. No end screen.

| # | ~time | Picture | Words (segment times; not yet heard) | Source (Twitch, on disk) | Flags |
|---|---|---|---|---|---|
| 1 | 0-10.5 s | Jynxzi's stream: Nick's character runs down a path with a fire trail burning behind him (seen at 0-2.5 s on `frames/jynxzi_2402300969.jpg`), then climbs into a black 4x4 (the "Scooter Bros 4x4 delivered" notice); Nick's cam + Jynxzi's cam (~30 % width each). Quote card on frame 1: `"FAMILY FRIENDLY GTA 6"` (Nick's own stream title) | **Jynxzi:** "Nick, my baby cousin watches your Fortnite videos, man, he's like seven, bro…" [the swear cut] "…you're setting up a lane to burn people to death." | `clips/jynxzi_2402300969.mp4` (29 Nov, 1080p60). Timed off the burned word captions (`frames/j2402_captions.jpg`, 2 fps): "Bro Nick" ~2.5 s, "my baby cousin" 3.5-5.0, "watches your Fortnite" 5.5-6.0, "videos man he's" 6.5-8.0, "like seven bro" 8.5-9.5, "what the actual *****" 10.0-12.0 (cut), "you're setting up a lane to burn people to death" ~12.0-15.4 ("you're" shows from 11.0 and the swear caption holds to 12.5, so the cut-in may carry the tail of "bro?"; "death" is still on screen at 15.0 and "all" appears at 15.5). The captions trail speech by an unknown amount; measure at the build | counter + chat; his burned captions show the swear as "*****"; a 7-year-old is mentioned only, no minor on frame |
| 2 | 10.5-16 s | Jynxzi's stream: at sunset Nick's tank shells a beach full of umbrellas (no people visible; the ASR has "There's no one on the beach" earlier); explosions; Jynxzi's cam (bottom-right, open-mouthed) | **Jynxzi:** "A Thanksgiving beach massacre. Yo, this dude's a psychopath." | `clips/jynxzi_2705823094.mp4` (27 Nov, 1080p60), ASR segment 34.17-52.51 (the words sit somewhere inside; measure at the build). Frames: `frames/j2705_30-58.jpg` | **Some of Jynxzi's open-mouth frames may be yawns** (the catalogue saw a yawn): pick frames where he is speaking. "Psychopath" was Tim's word in Part 1 (a different clip and speaker). "Thanksgiving" names a past event (26 Nov), not a time word for the post date. Proof by title match only: "Jynxzi Checks NickEh30's Stream on Thanksgiving" 1.04M `pk9ub6Jfws8` and 523K `2coP621eSBs` (whether they show this beach is unseen) |
| 3 | 16-23 s (cut first if long) | Jynxzi's stream: a dark car hangs off the bridge side on Jason's winch (seen at 0-5 s on `frames/jynxzi_4244798413.jpg`; "on my winch… dead in their car" per the ASR), then Jason walks on through a building; Nick laughing on cam | "What if we got someone who's actually alive and not dead in their car?… Wait, we gotta do that again." (**speaker unknown:** both mouths move at 10-15 s, `frames/j4244_leftcol_10-30.jpg`) → **likely Jynxzi** (both cams laugh at 26-29 s): "Is this not just hanging someone?" | `clips/jynxzi_4244798413.mp4` (29 Nov, clip title "family friendly btw"): 10.50-15.14 + 26.84-29.42 (~7.2 s; "we gotta do that again" 18.6-20.5 added only if time allows) | "hanging someone" is Jynxzi's word for a hypothetical (the picture is a car, not a person): **his censor call** |
| 4 | 22-27 s | Nick's stream (inside YourRage's capture): Nick sits at the fortune teller's roadside table. YourRage's **voice only** (his cam cropped out here, so no lip-sync break), label `YOURRAGE` | **YourRage** (reading the X post; "in" reconstructed from the ASR's "they could 30"): "…the first time in NickEh30's GTA 6 run, an NPC broke the fourth wall. Wait, wait, what?" | `clips/yourragegaming_3662949519.mp4`: voice 0.72-6.10 (5.4 s; on his screen at that moment is the X screenshot) laid as a voice-over on the scene from ~8 s, so the voice and the picture come from different moments, labelled as his voice | his chat, the "8637/9000" bar; the X screenshot (0-7 s) never shown |
| 5 | 27-37 s | **The payoff.** Fortune teller holds Jason's hands: "Oh… I feel it. We're connecting." → "Wait!" → Jason: "Uh… you good?" → she backs off screaming **"Get away from me! Get away from me!"** Nick laughing on his cam. Card `SHE BROKE THE 4TH WALL`. End on Nick's laughing face, cut to black | in-game dialogue (subtitled) + Nick's laugh | same clip: "connecting" ~2 s taken from 14-16 s (beat 4's picture runs 8-13 s, so no frame is used twice), "Wait!"/"you good?" ~26-28 s, the scream ~34-37 s (`frames/rage_npc_8-44s.jpg`) | Levels: "connecting" **-29.0 LUFS** (low; YourRage may talk over it), scream -18.8. Her later "F**k! F**k!" (~38 s, subtitled) is NOT used |

## 3. Variants
**Hooks:**
- **H1 (pick):** "Nick, my baby cousin watches your Fortnite videos, he's like seven". A top face and the contrast from frame 1.
- **H2 (runner-up):** cold open on "Get away from me!" (2 s), then rewind. It spends the payoff.

**Orders:**
- **O1 (pick):** burn (+ "he's like seven") → Thanksgiving beach → car on the winch → YourRage's setup → the scream.
- **O2:** NPC cold open first, then O1.

**Beat sets:**
- **S1 (pick):** § 2.
- **S2:** + Stableronaldo's "talk to him for 45 seconds, bless his life, and then murder him in front of his family" (`stableronaldo_3949295697.mp4` 0.0-8.46, speaker confirmed by mouth). **Cut:** it is roleplay coaching about xQc's scene, not a reaction to Nick, and over the fortune teller it implies she fled from him.
- **S3:** "first ever streamer to reach irredeemable" and "five to six days… Nick plays 12 hours a day" (`jynxzi_398542013.mp4` 10-56 s). Dropped: the frames show Jynxzi watching WestJett's YouTube video (the "Unemployed" thumbnail); the narration is WestJett's voice, not Jynxzi's. The matching top comments on the 4.51M Short are about WestJett's point, not a Jynxzi line.
- **S4 (bench, proven):** Jynxzi's "Nick killed so many people… the game couldn't render any more police officers. He broke GTA 6." (`jynxzi_1160491572.mp4` 7.96-21.84; title match: "Jynxzi Reacts to NickEh30 Breaking GTA 6 by Eliminating Too Many People" 1.03M `2T2wlG98_Ps`). Picture: a paused close-up of Nick's face with Jynxzi's cam gesturing, a usable verdict shot. Left out only for length; it can replace beat 3.
- **S5:** OhnePixel's "a train full of people": voice only, no picture.

**Titles (≤ 5 words, 21-40 characters):**
- `Fortnite Was His Prison 💀` (pick: the viewers' own line, 24,030 + 28.6K likes);
- `GTA 6 Unleashed NickEh30 💀`;
- `NickEh30 Scared The NPCs 💀` (implies cause: no).

## 4. Gate statement (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| Proof (Instagram first) | PASS for the framing, OPEN per beat | IG `DgKM57zI4O1` "The real villain of GTA 6" 223.2K likes / 130K shares (top comment "Fortnite was a prison" 28.6K). `DgHY6uOBg3u` Jynxzi on Nick 254.1K (a 24 Nov beat we already used). Per-beat IG not found |
| YouTube proof | PASS for the format, OPEN per beat | Jynxzi on Nick (clipper uploads): `KyrsKQAh2dE` 4.51M, `E5oCohy69RE` 2.65M (in `../api/s24_nickvillain.json` / `s25_streamersnick.json`), `pk9ub6Jfws8` 1.04M, `2T2wlG98_Ps` 1.03M. The fortune-teller scare: `HNWP1xcqqlQ` "GTA 6 NPC's are AWARE of NickEh30" 286K (title match only; unseen); the X post of it shows 1.7M views on screen |
| G1 / G2 / G3 | PASS | quotable lines; Nick's own gameplay in every beat; comic-menacing |
| G4 Freshness | WEAK, named | All bits are 26-29 Nov and new since Part 1. But the family-friendly contrast and Jynxzi as reactor repeat Part 1, the lane is saturated, and the 4th-wall scare is a known easter egg with its own Shorts |
| G5 Facts | PASS | The car (not a person) described as shown; the scare's scripted nature kept honest; nothing about Valkyrae/QT |
| Judgment | PASS | "Fortnite was his prison" 24,030; "Bro was holding in that violence for years" 2,610; "Scary part is that he isn't even smiling anymore" 1,308 |
| Shape | PASS | One subject; each beat steps up (burn → shelling a beach → "someone actually alive" → the game's own scream); the ending is the biggest picture |
| Source quality | PARTLY | 1080p60 Twitch on disk; the scene is a capture-in-a-capture until the VOD pull; burned captions and promo frames to crop; not heard |
| His rules | OPEN | the swear cut; "hanging someone" asked; no minors on frame; cams labelled; chat, counters and promo frames covered; no music; 2 CTAs; hook card is his own stream title |
| **Why it's interesting** | — | **A seven-year-old's favourite streamer wants to "do that again", and a GTA 6 fortune teller screams at his table.** |

## 5. Locked prediction
- **Centre 75K**, band 20K-350K, P(≥ 150K) ≈ 22 %, P(≥ 500K) ≈ 5 %.
- **5K pre-mortem:** reads as a re-post of a lane the clippers already emptied.
- **5M pre-mortem:** the escalation plus a GTA 6 NPC breaking the fourth wall in his run becomes the clip people send.
- **Re-lock** after his cut and the ear check.

## 6. Pulls for the build (after his OK; Twitch only; the hub's pace: one at a time, ~180 s apart, sections ≤ 2 min, stop at the first error)
1. **Nick's own VOD for the fortune-teller scene** (the source of record).
   - The X post is dated 26 Nov, so Day 8 `v2940428084` or Day 9 `v2941376205`.
   - Find the window with the audio of `yourragegaming_3662949519.mp4` and `projects/nickeh30-family-friendly-gta6/research/xcorr_find.py` (audio-only sections first).
   - Then ≤ 2 min of video at 1440p60. Beat 3 keeps YourRage's voice and cam from his clip.
2. **A large-v3 pass and an ear check** on beats 1-5 (with word timestamps; the CPU pass lost them) (one ASR job, under the locks).
3. **Optional, YouTube-only, after the flag clears:** Speed `u4sqswaGNrY` for "CHAT WHAT HAPPENED TO HIM???".
