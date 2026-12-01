# NickEh30 Part 2, text sequence v1.1 (30 Nov 2026): BELOW THE BAR, NOT APPROVED, waiting for Affan's OK

**NOT max effort yet:**
1. **Nothing heard by ear** (silence rule).
   - Quotes come from CPU faster-whisper *small* (free RAM was 1.4-1.9 GB, so no large-v3) plus burned-in captions.
   - Speakers were checked by mouth movement on cam crops only (`frames/j4244_cams_17-30.jpg`, `frames/stable_cams_0-9.jpg`).
   - Word edges and beat windows are not measured.
2. **YouTube proof per beat is by title only.** All 25 of today's API searches are spent (the next Pacific day starts 13:00 PKT), and the YouTube flag stops seeing which Short holds which beat.
3. **Instagram 5 of 10 searches, TikTok 0.** The permission check refused one navigation and I did not work around it.
4. **The NPC beat's clean source is not pulled.** What we have is the X post's video playing inside YourRage's stream (player bar on frame). The source of record is Nick's own Twitch VOD (§ 6), not pulled.
5. **No anchor/Topaz test.** Speed (1.07M) and Kai are not sourced: Speed's reaction is YouTube-only; Kai's Twitch clip is a TikTok edit.
6. **Twitch pacing:** the 35 clips were pulled about 5 s apart before the hub's 180 s rule reached the helper. No block or error. Logged.
7. **Cold read** runs after this version.

**What was done:**
- Twitch 7-day clip lists for 10 channels, Nick's 30-day list, and his VOD list (`api/`).
- 35 Twitch clips downloaded, transcribed and contact-sheeted (`CATALOGUE.md`). Key frames looked at by me.
- YouTube: s05-s09 and s24-s25, 30 Short details, 6 comment threads.
- Instagram: 5 searches, 7 posts (`IG-LOG-NICK.md`).
- One fact check: the fortune teller's scare is scripted for every player (§ 2).
- **Fable advisor:** once on v1. Its fixes are applied here:
  - the NPC card no longer implies she fled because of Nick;
  - Nick's own line added;
  - the prediction re-locked below Part 1;
  - the NOT list completed.

## 0. Verdict, and the hub's 500K question
- **Below the 150K bar. Locked 75K** (80 % band 20K-350K). P(≥ 150K) ≈ 22 %. **P(≥ 500K) ≈ 5 %: low.**
- **Why at or below Part 1:** our own 26 Nov Short in this format is at 82,785, and nothing here changes the format, only the bits. This morning's verdict-angle Nick lock was 70K. The wave peaked 27-29 Nov, and we would post on 1 Dec at the earliest.
- **The format elsewhere:** the best reactor-channel Shorts run 1-7M (Joe Bart 7.17M, Jynxzi 4.51M / 2.65M, Stableronaldo-tagged 4.15M, xQc 1.34M, Speed 1.07M).
- **What would make it 500K-capable (none is guaranteed):**
  1. post within 24 h, while Jynxzi's 4.51M (29 Nov) is still pulling the lane;
  2. a top face and the family-friendly contrast in second 1 (beat 1);
  3. ≤ 35 s, hard cuts;
  4. the viewers' own title, "Fortnite was his prison" (24,030 likes on YouTube `3-B160vGWPU`; 28.6K on Instagram `DgKM57zI4O1`);
  5. Speed's "CHAT WHAT HAPPENED TO HIM???" (quoted in a 338-like comment on his 1.07M) as a second famous face, which is YouTube-only today.
- **Named risk:** Part 1 in this format stalled at 83K while the reactor channels did millions. AW may read as the 10th re-post in this lane.

## 1. The arc (one story)
**The family-friendly Fortnite streamer, through the mouths of the streamers watching him and his own: kids watch him; he burns and hangs people and wants to do it again; "talk to him for 45 seconds, bless his life, then murder him"; and then he sits down with a fortune teller, she looks straight through the screen, and runs screaming.**
- **Shape:** escalation → a comic payoff. All menace words are streamers' or Nick's own; no AW label.
- **The fortune teller's fourth-wall scare is scripted for every player.** She sees the player, screams, and drives off (GTABase "Scarlet Sun (Aura Reading)"). So the card states only what happened, and the joke is left to the setup line. Expect comments saying she does this to everyone: engagement, not a false claim.
- **The viewer gets:** the family-friendly streamer's GTA 6 run is the scariest thing on Twitch.

## 2. The sequence (~34-36 s; clip seconds from the downloaded files; edges to measure at the build)
House kit (Jafaar). Captions just under the lips. Face cams labelled with the name (never blurred). Chat, viewer counters, donation bars and tweet handles blurred. Two subtle subscribe prompts. No music bed. No end screen.

**Burned-in captions:** Jynxzi's and Nick's streams carry purple-highlight word captions at the bottom of the game picture. Every Twitch rendition has them (they're part of the stream). Cost: crop the bottom ~12 % of the stream picture, or sit our caption band over them. The crop loses some ground but no faces.

| # | ~time | Picture | Words (ASR small + burned captions; not yet heard) | Source (Twitch, on disk) | Quality / flags |
|---|---|---|---|---|---|
| 1 | 0-7 s | Jynxzi's stream: Nick's character chases a man down a path as a fire trail burns behind him; Nick's cam + Jynxzi's cam (~30 % width each). Hook card `HE WAS FAMILY FRIENDLY` | **Jynxzi:** "Nick, my baby cousin watches your Fortnite videos… he's like seven, bro… you're setting up a lane to burn people to death." | `clips/jynxzi_2402300969.mp4` (29 Nov, 1080p60, 21.6 s), 0.0-13.5 trimmed to ~7 s (drop "what the actual f*ck" at ~8.5-10, or bleep it) | -21.9 LUFS; counter + chat to blur. A 7-year-old is mentioned only; no minor on frame |
| 2 | 7-13 s | Jynxzi's stream: Jason has a man hung off a bridge on a winch; Nick laughing on cam | **Nick** (by mouth, likely): "Wait, we gotta do that again. We gotta do that again… That's funny." → **Jynxzi** (likely): "Is this not just hanging someone?" | `clips/jynxzi_4244798413.mp4` (29 Nov, clip title "family friendly btw", 1080p60), 18.6-29.4 trimmed | counter "33,527" + chat to blur. **"hanging someone": his censor call** (it's a killing, not self-harm, but asked). Speaker split unknown until heard |
| 3 | 13-19 s | Nick's game: Jason sits down across the fortune teller's roadside table. Stableronaldo's voice over it, with a small `STABLERONALDO` cam inset (his face is ~90 px in the source: Topaz or voice + label) | **Stableronaldo** (speaker confirmed by mouth): "Do it like NickEh30 does: talk to him for like 45 seconds, bless his life, and then murder him in front of his family." | Voice: `clips/stableronaldo_3949295697.mp4` (28 Nov), 0.0-8.46 (his screen is xQc's RP game, never shown). Picture: Nick's stream inside `clips/yourragegaming_3662949519.mp4` ~8-16 s | xQc's stream audio may sit under Stable (unknown until heard). The chat on Stable's screen holds a slur, which is never shown |
| 4 | 19-31 s | **The payoff.** Fortune teller (Scarlet Sun) holds Jason's hands: "Oh… I feel it. We're connecting." She stops: "Wait!" Jason: "Uh… you good?" She stares, backs off and runs: **"Get away from me! Get away from me!"** Nick laughing on his cam throughout. Card `SHE BROKE THE 4TH WALL` (true; no claim that it's because of him) | in-game dialogue (subtitled in game) + Nick's laugh | Nick's stream inside `clips/yourragegaming_3662949519.mp4`: "connecting" 8-23 s, recoil and "you good?" 23-29 s, "Get away from me!" 32-37 s (`frames/rage_npc_8-44s.jpg`, 1 fps from 8 s). Clean source to pull: § 6 | Levels: 8-23 s **-29.0 LUFS** (her voice low; YourRage may talk over it, unknown until heard), 23-29 s -24.7, 32-38 s -18.8. Crop to Nick's stream; YourRage's cam cut out; his chat, the "8637/9000" bar and the X post screenshot (0-7 s) never shown |
| 5 | 31-35 s | Ending: she drives off; Jason alone at the table; Nick still laughing; hold | in-game: "F**k! F**k!" (her, subtitled, bleep) then **Jason: "Well, that was weird."** (subtitle, ~39-41 s) | same clip ~38-41 s (`frames/rage_npc_38-60s.jpg`) | After this, Nick pulls a weapon and the screen tints purple (~46-55 s); not used |

## 3. Variants
**Hooks:**
- **H1 (pick):** Jynxzi's "my baby cousin… he's like seven… burn people to death".
- **H2 (runner-up):** cold open on "Get away from me!" (2 s), then rewind.
- **H3:** Stable's "bless his life, then murder him" (no usable face on screen).

**Orders:**
- **O1 (pick):** burn → hang ("we gotta do that again") → "talk to him for 45 seconds…" → the fortune teller.
- **O2:** NPC cold open first, then O1.

**Beat sets:**
- **S2:** Jynxzi's "the game couldn't render any more police officers. He broke GTA 6" (`jynxzi_1160491572.mp4` 7.96-21.84). Rejected: frozen pause-frame picture, no matching footage on disk.
- **S3:** "first ever streamer to reach irredeemable". Dropped: in `jynxzi_398542013.mp4` from 35 s Jynxzi is playing WestJett's YouTube video, so the voice is most likely WestJett's.
- **S4:** OhnePixel's "killing a train full of people…" Rejected: voice only (tiny cam, full-screen chat).

**Titles (≤ 5 words):**
- `Fortnite Was His Prison 💀` (pick: the viewers' own line);
- `GTA 6 Unleashed NickEh30 💀`;
- `Even The NPCs Run 💀` (risks reading as a claim that she fled from him);
- `NickEh30 Isn't Family Friendly 💀` (too close to Part 1).

## 4. Gate statement (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| Proof (Instagram first) | PASS for the framing, OPEN per beat | IG `DgKM57zI4O1` "The real villain of GTA 6" 223.2K likes / 130K shares (top comment "Fortnite was a prison" 28.6K). `DgHY6uOBg3u` Jynxzi on Nick 254.1K likes (a 24 Nov beat we already used). Per-beat IG not found (5 searches) |
| YouTube proof | PASS for the format, OPEN per beat (titles only) | Jynxzi on Nick: `KyrsKQAh2dE` 4.51M, `E5oCohy69RE` 2.65M, `pk9ub6Jfws8` 1.04M, `2T2wlG98_Ps` 1.03M. Stable-tagged `3-B160vGWPU` 4.15M. The fortune-teller scare: "GTA 6 NPC's are AWARE of NickEh30" `HNWP1xcqqlQ` 286K (likely this beat; unseen); the X post of it shows 1.7M views on screen |
| G1 Quotable image | PASS | "my baby cousin… he's like seven… burn people to death"; "Get away from me!" |
| G2 On screen | PASS | Nick's own gameplay in every beat |
| G3 Tone | PASS | Comic-menacing |
| G4 Freshness | WEAK, named | Every beat is 26-29 Nov, all new since our 26 Nov Short. But the lane is saturated, and the fourth-wall scare has its own Shorts (a known easter egg) |
| G5 Facts | PASS after the fix | The NPC card states only what happened (a scripted scare for every player; GTABase). Nothing about Valkyrae/QT |
| Judgment | PASS | "Fortnite was his prison" 24,030; "Bro was holding in that violence for years" 2,610; "Scary part is that he isn't even smiling anymore" 1,308 |
| Shape | PASS | One subject, escalation → payoff |
| Source quality | PARTLY | 1080p60 Twitch on disk; Stable's face ~90 px (voice + inset); the NPC scene is a capture-in-a-capture until Nick's VOD is pulled; burned captions to crop; not heard |
| His rules | OPEN | "f*ck" bleeps; "hanging someone" asked; no minors on frame; cams labelled, chat and counters blurred; no music; 2 CTAs |
| **Why it's interesting** | — | **Kids watch him play Fortnite, and in GTA 6 he wants to "do that again" while a fortune teller runs from his table.** |

## 5. Locked prediction
- **Centre 75K**, band 20K-350K, P(≥ 150K) ≈ 22 %, P(≥ 500K) ≈ 5 %.
- **5K pre-mortem:** the lane is fully clipped by reactor channels, and AW reads as a re-post.
- **5M pre-mortem:** the fortune teller's scream after "talk to him for 45 seconds" is the clip people send, and the title lands.
- **Re-lock** after his cut and the ear check.

## 6. Pulls for the build (after his OK; Twitch, not under the YouTube flag; the hub's pace: one at a time, ~180 s apart, sections ≤ 2 min, stop at the first error)
1. **Nick's own VOD for the fortune-teller scene** (the source of record).
   - The X post is dated 26 Nov, so it is most likely Day 8 `v2940428084` (35,924 s) or Day 9 `v2941376205` (44,598 s).
   - Find the window by cross-correlating the audio of `yourragegaming_3662949519.mp4` (`projects/nickeh30-family-friendly-gta6/research/xcorr_find.py`, audio-only pull first).
   - Then pull ≤ 2 min of video at source quality (1440p60).
2. **Optional, YouTube-only, after the flag clears:** Speed's reaction (`u4sqswaGNrY`, 1.07M) for "CHAT WHAT HAPPENED TO HIM???".
