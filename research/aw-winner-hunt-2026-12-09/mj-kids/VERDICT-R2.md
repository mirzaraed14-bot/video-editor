# R2 verdict: "The Night Michael Jackson Swore" (Paris: Zane Lowe + Call Her Daddy)

**NOT max effort yet:**
- **No human ear on any line.** I can't hear. Every line is a large-v3 machine transcript with word times, plus RMS and silence measurements.
- **One sound inside the payoff is unidentified.** At source 2312.6-2313.6 (timeline 27.35-28.35) there's a voiced sound WhisperX didn't write (an audio classifier rates it Speech 0.75, Snort 0.27, Gasp 0.13). Affan must hear it before the beeps and captions are set.
- **The first swear's word edges need an ear** (§ 2, Censoring): the waveform shows one fricative and one vowel where WhisperX wrote two words, "hear, sh\*t".
- Cold read done (Sonnet, 11 findings, fixed or named); advisor on the final: § 7.

▶ STATUS (9 Dec 2026, mj-kids lane): **the hub ruled the Call Her Daddy line in as source 2.** This verdict holds the full sequence.
- **p is locked at the cell: 50 %** (first telling + his child on camera; Paris 4/5). Outside proof is listed apart as notes and never added.
- **Waiting on Affan's OK on the text sequence.** Nothing has been built.

Plain words used below:
- **cell:** the channel's measured hit rate for that kind of Short (`../CALIBRATION.md`);
- **ZL:** the Zane Lowe interview;
- **CHD:** the Call Her Daddy interview;
- **pace.sh:** the shared download queue.

## 1. The verdict, in numbers

| Reading | p (500K+) |
|---|---|
| **MJ first telling + one of his children on camera** (`../CALIBRATION.md` line 61: 5/7 since Aug; Paris 4/5, line 115) | **50 %, locked** |

**The closest AW Shorts** (`../CALIBRATION.md` lines 104-110):
- **Winner:** "Michael Jackson BANNED His Own Birthdays" (6.06M, Paris). It's the same shape: a strict rule of Michael's house, told by Paris on camera.
- **Loser:** "Michael Jackson Was FORCED To Mask His Kids" (78K, Paris). Also a strict rule, and from this same Call Her Daddy sitting (`projects/paris-jackson-masks/`).
- **The difference here:** the strict rule is only the set-up. The Short ends on a reversal, Michael swearing, in Paris's own voice.

**Unmeasured notes** (listed apart, never added):
- **This exact moment already went wide once.** These are proof, not a kill (PITCH-CHECKLIST § 0, G4):
  - **YouTube:** `vUaJSVA6Faw` "Paris Jackson does a candid impression of her dad", **407,289 views**, 16.3 s, 1 Sep 2026 (`api/v_r2_paris_tellings.json`). Pulled and machine-read: it runs "Dad gets spooked" → "I f\*\*\*ed myself up", with no set-up.
  - **Instagram:** `DcxAGqtIEwB`, **181k likes**, 628 comments (`work/IG-LOG.md` row 34). Also `DcwHfregoPv` at 27.8k likes (row 12) and `DcweX6TgeOc` at 1,755 likes.
- **The belief shows in comments on the original** (`api/cm_zl_relevance.json`). "The story about him falling and the lantern flying has me cackling" is first in YouTube's relevance order, at 655 likes.
- **The topic, Michael and swearing:** `6PEhHjKjVcI` "Mike saying bad words…" has 825,219 views (`api/v_r2_cursing_shorts.json`).
- **Fresh to AW:**
  - The ZL span (2195-2316 s) has never been used by AW. `projects/abw10-comp07` used ZL 7.08-13.43; `projects/paris-jackson-both-versions` used ZL 974-980 and 1155-1190.
  - The CHD span (534-540 s) has never been used either. The masks Short took 901.9-929.4 and 982.8-984.0; the long-form took 1050-4018 (`projects/paris-jackson-both-versions/work/quote-map.json`).
- **Our join of the two interviews was not found as a Short** (searches Y1-Y10, below).

**Pre-mortems:**
- **5K:** the moment has already been seen. A 407K Short carried it in 16 s, so ours reads as a re-upload, and it's 30 s against their 16. The CHD line slows the open.
- **5M:** "fans swear he never cursed" is a belief most viewers hold. The strict-house line makes the swear land harder, and the payoff loops: the line stays whole, so the swear itself carries the beat even beeped.

## 2. The pitch (SOP rule 7)

- **Title:** "The Night Michael Jackson SWORE 😭" (5 words, 31 characters before the emoji).
  - AW style (PITCH-CHECKLIST § 5: role + verb + reversal + emoji): the verb carries the reversal; the role is cut to stay at 5 words. The version with the role: "MJ's Daughter Heard Him SWEAR 😭" (5 words, 29).
  - Runner-up: "Michael Jackson Did SWEAR Once" (5 words, 30).
  - Third: "Paris Heard Michael SWEAR" (4 words, 25).
- **Single premise:** Michael Jackson, the strict dad fans swear never cursed, swore one night when a lantern went flying.
- **Description (rule 4):** "Fans are sure Michael Jackson never cursed. Paris Jackson remembers the night a flying lantern proved them wrong. #MichaelJackson #ParisJackson #KingOfPop"
- **Sources (both HD, both first-party, both on disk):**
  - **ZL:** Apple Music, "Paris Jackson: "the breeze," "just me and you," and Family | Zane Lowe Interview", 31 Aug 2026: https://www.youtube.com/watch?v=jtFZfXDODnA. `hd`, 224,843 views (`api/v_r2_zl.json`).
    - On disk: `E:\Bullshit Folder\Henry\Paris Jackson_ _the breeze,_ _just me and you,_ and Family _ Zane Lowe Interview.mp4`, 1920×1080, 23.976 fps, 2897.1 s. This matches the API's PT48M18S.
  - **CHD:** Call Her Daddy, "Paris Jackson: Love, Loss, & Listening to Your Intuition", 12 Aug 2026: https://www.youtube.com/watch?v=jR8-dzLECUE. `hd`, 2,050,686 views (`api/v_r2_chd.json`).
    - On disk: `E:\Bullshit Folder\KIDS\Paris Jackson- Love, Loss, & Listening to Your Intuition.mp4`, 1920×1080, 4313 s. This matches PT1H11M54S.

### Recommended sequence (V1): hook → strict house → the night, one continuous take to the swear

Every in and out point is set on a measured quiet point (RMS in 10-20 ms steps, `dl/r2/edges/`). The exceptions are named under the table.

| # | Timeline (s) | Speaker | Spoken line | Source, in → out (s) | Picture |
|---|---|---|---|---|---|
| 1 | 0.00-4.96 | Paris (lips move with the words: 8 fps strip `dl/r2/lips/hook_2195.9.jpg`) | "Where did she learn to curse, because I know, I know her dad and family didn't." (She is reading a fan's comment in a mocking voice. The caption goes in quotes.) | ZL 2195.89 → 2200.85 | ZL close-up, Hollywood-sign backdrop |
| 2 | 4.96-10.80 | Paris | "We weren't allowed to watch television or movies and stuff, either, unless we were studying it for film with the sound off." | CHD 534.12 → 539.96 | CHD medium-wide, Paris in the chair (one shot; the next cut is to the host at 543.835) |
| 3 | 10.80-12.18 | Paris | "You get woken up in the middle of the night" | ZL 2265.95 → 2267.33 | ZL close-up, city-lights backdrop |
| 4 | 12.18-15.32 | Paris | "and your, your parent is standing over you with a lantern." | ZL 2269.72 → 2272.86 | ZL close-up |
| 5 | 15.32-17.34 | Paris | "Dad gets spooked for some reason." | ZL 2296.85 → 2298.87 | ZL close-up |
| 6 | 17.34-30.31 | Paris; Zane in the source's own cutaway at 18.22-19.76 | "Takes off running. You hear a loud crash. You see the lantern fly in the dark night sky. And then you just hear, sh\*t, … I f\*\*\*ed myself up." | ZL 2302.59 → 2315.56 (one continuous take) | ZL close-up. The source's own Zane cutaway runs 18.22-19.76, under "You hear a loud"; "crash" lands back on Paris |

**Inside beat 6** (timeline seconds):
- "Takes off running" at 17.40.
- The source cuts to Zane listening at 18.22: 0.82 s of him with no speech, then "You hear a loud" from 19.04. That's the source's own cutaway, in sync and in HD (rule 3 allows a cutaway over a line).
- Back on Paris at 19.76, so "crash" (19.78-20.16) is on her.
- "You see the lantern fly…" runs 21.62-24.24.
- "And then you just hear" starts at 25.10.
- "**sh\*t**" ends at 26.16 (the WhisperX stamp says 26.06, but the waveform puts the "sh" at 25.69; see Censoring). Silence follows until 27.34 (1.18 s, under the 2 s clip-pause rule), then the unidentified voiced sound runs 27.35-28.35.
- "I" at 28.35 (measured vowel; WhisperX says 28.49); "**f\*\*\*ed**" 28.54-29.31 with its drawn-out "f" (WhisperX: 28.97-29.29); "up" ends 30.31.
- The pauses are kept, as the 407K telling kept them (`dl/proof_asr`): after "crash", 1.46 s here against 1.42 s there; from "sh\*t" to "I", 2.43 s in both (WhisperX stamps on both sides, so like for like).

**Edges that are not clean:**
- **Beat 4 out ("lantern"):** no silence; "lantern" runs straight into "that he found somehow". The out is set at the deepest dip, 2272.86 (-30.9 dB against a -61 dB floor). Use a 15 ms fade there. A jump cut to beat 5 follows, so the clipped onset of "that" is cut away, but **it needs an ear.**
- **Beat 2 in:** "Like" runs straight on from "television." (no gap), so the in point is the dip before "we", 534.12 (-40.3 dB against a -43 dB CHD floor). That drops "Like".
- **Beat 2 out cuts off her exception.** Her sentence goes on: "…with the sound off or, you know, it was on the weekends if we had like done everything we were supposed to." Ending at 539.96 makes the rule sound absolute. That's named here and in G5. V1-full keeps the whole sentence; the hub picks.
- **Beat 6 out:** the picture cuts to Zane laughing at 2315.562, and "up." is stamped to 2315.64. RMS shows the vowel ending at about 2315.54 and the level at -38.6 dB at 2315.56. Zane's laugh burst starts at 2315.76.
  - So the out is 2315.56, the last Paris frame. Nothing of Zane shows and the payoff isn't clipped, unless the "p" release (2315.60-2315.72, -25 to -33 dB) is heard as missing. **Ear check.**

**Length and shares:** 30.31 s of dialogue: ZL 24.47 s (**80.7 %**), CHD 5.84 s (19.3 %).
- Rule 1's kill line (at least 2 source videos) is met.
- The 80 % share is a note under the hub's reading of 9 Dec, and this is over it by 0.7 points. V1-alt (below) brings it to 77.6 %.
- Paris is the only speaker in both sources, so there's no second person speaking on camera (a note). Zane appears listening in the cutaway.
- The hub's draft said about 25 s. Its own order times at 30.3 s because beat 6 keeps its comic pauses whole. The 25 s version is V3.

**Build notes:**
- **The hub's "cover it" for the crash:** kept as the source's own Zane cutaway. No HD footage of the night exists, so anything else over it would be a still as padding (rule 3).
- **Head steady across cuts:** beats 3 → 4 → 5 → 6 are jump cuts within the same ZL close-up, so head lock applies. The camera drifts slowly in this shot.
- **Level match:** the CHD room floor is about -46 dBFS against ZL's -60. The step at both CHD joints must be checked.
- **Censoring:** two beeps, the line stays whole. The windows come from the waveform (20 ms spectra, `dl/r2/edges/zl.wav`), not the WhisperX stamps:
  - **"sh\*t": source 2310.94-2311.41, timeline 25.69-26.16.** A "sh"-shaped fricative (centroid 3.6-4.4 kHz) runs 2310.94-2311.07, then one vowel 2311.08-2311.36, then silence from 2311.41. WhisperX wrote "hear," (2311.03-2311.29) and "shit," (2311.31-2311.41), but there is no second fricative at 2311.31. So either "hear" is swallowed or it isn't said. **Ear check:** if "hear" is audible before the "sh", start the beep at the "sh".
  - **"f\*\*\*ed": source 2313.79-2314.56, timeline 28.54-29.31.** A quiet fricative (-40 to -46 dB, centroid about 4 kHz) runs 2313.80-2314.22, then the vowel at 2314.24, then the "-ed" release to 2314.56; "myself" starts at 2314.58. **Ear check:** if that hiss is a breath, not a drawn-out "f", start the beep at 2314.20 (timeline 28.95).
  - Captions read "SH\*T" and "F\*\*\*ED".
- **The unidentified sound (27.35-28.35):** no caption and no beep until Affan has heard it. It stays in the sound, because the take is continuous. The "I" vowel measures 2313.60-2313.72 (timeline 28.35-28.47), so its caption starts at 28.35.
- **Captions** from frame 1, just under the lips, with the hook in quotes.
- **Crop (measured on test frames at delivery scale, `dl/anchor/`):**
  - **ZL:** a full-height 9:16 window centred near source x 960 (x 656-1264 of 1920). The Apple Music logo (top-left) falls outside it. The face moves, so it is tracked (keep the person centred).
  - **CHD:** the window is centred near x 996 (x 692-1300). Paris sits small in this medium-wide shot (her face is about 220 px wide at delivery), so the alternative is the AW letterbox with blur fill. Pick by eye.
- **Name label:** "PARIS JACKSON · Michael's daughter", 4.96-7.96 s. It comes in on the cut to CHD, the first moment after the hook (no credit line under the hook), and sits low (README § 8).
- **Subscribe prompts (README § 12, 2.8 s each):** 10.80-13.60 (36-45 %, in on the beat-3 cut) and 21.40-24.20 (71-80 %, over "You see the lantern fly"). Neither is in the 0-5 s hook, on the payoff line or in the last 3 s.
- No music bed. No end screen.
- **Cost to build:** both sources are already on disk (E:), so there are no downloads. One code build: 6 cuts, head lock on beats 3-6, 2 beeps, captions, 1 label, 2 prompts.

### Variants compared

| Variant | Order | Length / ZL share | For | Against |
|---|---|---|---|---|
| **V1 (pick)** | hook → CHD no-TV rule → woken, lantern → spooked → one take to the swear | 30.31 s / 80.7 % | Belief → strict-house evidence → the night → reversal. The lantern is set up before it flies. Beat 6 plays whole, with its comic timing | 0.7 points over the 80 % note; longer than the 407K's 16 s |
| V1-alt | same, but CHD starts at 532.91: "Same thing with, like, television. Like, we weren't allowed…" | 31.52 s / 77.6 % | Under 80 %. The in point is clean (a dip of -49 dB at 532.90-532.92) | In the source, "same thing" points back at a be-good reward rule. After our hook it would seem to point at cursing, a link she never made. Named for the hub only |
| V1-full | as V1, but CHD runs to the end of her sentence: 534.12 → 544.18 ("…if we had like done everything we were supposed to."; "to." ends 544.11, silence until the host's "Okay" at 544.24) | 34.53 s / 70.9 % | Word for word: her exception stays in. Well under the 80 % note | The open runs 4.2 s slower, and the reward clause softens "strict". The source cuts to the host at 543.835, so "supposed to" plays over her (a cutaway over a line, rule 3). **The hub's choice against V1** |
| V1-long hook | hook from "Someone had written, like," (ZL 2192.50), then as V1 | 33.70 s / 82.7 % | Says out loud that she's reading a comment | 3.39 s longer before the quote; further over 80 % |
| V2 (the hub's comparison) | hook → woken, lantern → spooked → running/crash/lantern flies → **CHD** → "And then you just hear…" | 29.57 s / 80.3 % | Uses the full set-up | Stops the action one line before the punchline to cut to another sitting (new outfit, new room). The comic timing breaks right where it matters most. Rejected |
| V3 (short) | hook → CHD → spooked → one take to the swear | 25.79 s / 77.4 % | Closest to the hub's 25 s draft and to the 407K pacing; under 80 % | "the lantern fly" arrives with no lantern set up; the "middle of the night" image is lost. **Runner-up** |
| V4 (H2 hook) | "And I know that this is true. I know he didn't swear." (ZL 2213.90 → 2217.81) → as V1 | 29.26 s / 80.0 % | A shorter, blunter hook | Paris is mimicking fans, but on its own the line reads as HER claim, so it misframes her. The hook in V1 keeps it as a quoted comment |

## 3. Gate statement (PITCH-CHECKLIST § 0)

**SOP rules (rules 1, 3 and 5 are kills):**

| Rule | Result | Evidence |
|---|---|---|
| 1 Two sources | **PASS** | ZL + CHD, two first-party videos. Notes: ZL 80.7 % (V1-alt 77.6 %, V3 77.4 %); one speaker |
| 2 One premise | **PASS by the hub's ruling** (9 Dec), weak link named | The premise: "a strict, clean-living dad who never swore, until one night". **Weak link:** the CHD line is a TV rule, not a swearing line. It backs the belief only as proof of a strict house. The link to swearing is the edit's, not Paris's own words (PITCH-CHECKLIST § 4). Support: Extra used this same line as its example of her strict upbringing (§ 5) |
| 3 HD on camera | **PASS** (first-party 1080p, what the rule measures) | Both 1080p `hd`. Paris is on camera for every word except "You hear a loud" (the source's own Zane cutaway). **The checklist's anchor test is only partly done** (`dl/anchor/anchor_compare.jpg`): by-eye 1:1 crops at delivery scale (plain bicubic, no build recipe), set beside the approved Prince ABC panels at 25 s and 32 s. The face regions differ. ZL shows lashes, skin texture and the nose ring clearly. The one number points the other way (Laplacian: ZL 12, CHD 28, against Prince 35 and 54), so it proves nothing either way. The CHD face is only about 220 px wide at delivery, so any punch-in softens it further |
| 4 Description | **PASS** | § 2, written for this Short only, 3 hashtags |
| 5 Niche 5/2 | **PASS** | Last 6 posted (`../aw_uploads_2026-12-09.json`): Draco (HP), Neverland (MJ), Speed & MJ, Speed's Mom, Tour (MJ), NickEh30 (test). With this one: 6 pillars, 1 test. **The queue:** the hub's last record (HUB.md, the rule-5 line, read 2 Dec) lists Gambon (HP) and Neverland (since posted), both pillars. Nothing newer was read here. This pick is MJ, a pillar, so wherever it lands in the queue it can't take a 7-window under 5 pillars |
| 6 Cold open, spoken end | **PASS** | Opens inside "Where did she learn to curse"; ends on "up" (2315.56) before Zane's laugh. No outro |
| 7 Format | **PASS** | § 2 table, every in and out time, both links |

**Experience gates:**

| Gate | Result | Evidence |
|---|---|---|
| First filter: Instagram | **PASS** | The moment: `DcxAGqtIEwB` 181k likes; `DcwHfregoPv` 27.8k; `DcweX6TgeOc` 1,755. The CHD line: no Instagram telling found (rows 42-45: three phrasings, two with no results; reel `Db8s2YFMDF8` is the masks answer). `work/IG-LOG.md` rows 12 and 19-45 |
| G1 Quotable image | **PASS** | "your parent is standing over you with a lantern"; "you see the lantern fly in the dark night sky" |
| G2 What's on screen | **WEAK, named** | Talking heads only: the night itself has no footage (rule 3 bars stills as padding). The picture is Paris acting it out (the lantern throw, `dl/r2/cutpts/f_2272.91.jpg`) |
| G3 Tone | **PASS** | She laughs through it, and the comedy is the point |
| G4 Freshness | **Crowded, named first** | The moment: YouTube 407,289 / 28,495 / 4,264 / under 2K (`api/v_r2_paris_tellings*.json`); Instagram as above. Our join of ZL + CHD wasn't found (Y1-Y10). Since 11 Nov, prior virality counts as proof |
| G5 Facts | **PASS, one cut named** | It's Paris's own first-hand memory, from the first-party upload, and the title's "swore" is her word. **One cut changes her emphasis:** V1 ends beat 2 before "…or on the weekends if we had done everything we were supposed to", so the TV rule sounds absolute. V1-full keeps it |
| Judgment | **PASS** | The held belief, shown in real posts: Paris quotes a fan's comment (the hook itself); a YouTube Short title "Paris has a funny story for all the parasocials that say michael never swore" (`dxK6TJ1dZ1s`); an IG caption "for those who still thought Michael Jackson didn't swear…" (`DcweX6TgeOc`). Reversed by Paris in her own voice |
| Shape | **PASS** | One topic, one arc: belief → evidence → the night → the swear |
| Source quality | **PASS, with four ear checks** | 1080p both; plays from Pakistan (no `regionRestriction` in `api/v_r2_zl.json` or `api/v_r2_chd.json`). **No music under any beat:** the audio classifier's labels are speech only on every span, with no Music label. Hook, CHD and beat 6: `dl/r2/edges/span_*.wav`. Beats 3-4: `span_b345.wav`, Speech 0.72. Beat 5: Speech 0.84. On beats 3-5, music-genre matches stay at z 2.16 or lower, under the 2.5 "plausible" line. **LUFS:** hook -19.9, beats 3-4 -18.1, beat 5 -14.0, beat 6 -13.9, CHD -17.0. **Room floor:** CHD about -43 to -46 vs ZL -61 dBFS. **RMS at every edge:** `dl/r2/edges/RMS-EDGES.md`. **Ear checks:** beat 4's out, beat 6's out, and both beep windows |
| Proof | **PASS** | As in § 1's notes. Beat 2: Extra used the same CHD line as its example of a strict upbringing (§ 5), as support only, with no view credit |
| His rules | **PASS, with flags** | **Minors:** none in the chosen spans. The ZL wide shot after 2321.57 has a baby photo on the studio screen, and the cut ends before it. CHD's shelf photo is two adults (`dl/chd/shelf_photo.png`), mostly outside the 9:16 window. **Censor:** two beeps, the line whole; no drug or self-harm words in the spans. **Allegations:** none in the spans, title, description or hashtags. **Face cam:** the payoff runs 6.11 s with no overlay; see the note under this table. **Current news:** Paris's legal fight with the estate is in the news this week (Y9: fee-ruling Shorts, 1 day old). Nothing here touches it. Keep it that way |
| **Why it's interesting enough** | **Strong** | Everyone "knows" Michael never cursed, and his own daughter has the story that proves he did, with a lantern |

**Face cam ≤ ~4 s without an overlay (his rule for all Shorts, 23 Oct):** the stretches without an overlay are:
- the hook, 0-4.96 (captions only, since the hook is claim-only);
- 13.60-17.34;
- **24.20-30.31 (6.11 s, the payoff).**

AW's README bars a CTA or cutaway on the payoff line, so the payoff is broken up by one keyframed push-in (10-20 %, landing within about 1 s) from 25.10 "And then you just hear", plus the beeps. His rule also tightens pauses. This cut keeps the 1.46 s and 1.18 s comic pauses, as the 407K telling did: his call.

**The Corey Feldman check (the hub's ruling, 9 Dec): not used.**
- CNN `u-rtftB-7qs` was read in full (two paced pulls plus ASR). It has no "never cursed" line, and its Michael answer includes "the abuse that I endured", which fails (a). The ticker runs abuse headlines, which fails (b).
- The "He never cursed" quote comes from a separate ABC News interview, framed on his doubts about Michael. That interview was not opened here.
- Every Feldman/Michael upload found is framed on the allegations (Y6). `R2-PHASE2.md` § Round 2.

## 4. Max-effort statement (MAX-EFFORT-GATE items 1-7)

1. **Research, every beat:**
   - **Instagram:** 27 loads in this lane's phase 2 (`work/IG-LOG.md` rows 19-45), plus row 12 from phase 1.
     - Phrasings: "michael jackson never cursed", "michael jackson swear" (no results), "paris jackson zane lowe", "paris jackson lantern", "paris jackson call her daddy", "paris jackson strict" (no results), "paris jackson neverland rules" (no results).
     - Reels read: DcxAGqtIEwB, DcwHfregoPv, DcweX6TgeOc, DcvsTmAzJCR, Dcwb5mWo7Qt, Db8s2YFMDF8.
   - **YouTube:** 10 browser result pages (Y1-Y10), Codex web research with live search (`work/CODEX-R2-second-source.md`), and free `videos` and `commentThreads` calls. The lane's 16 API searches (`api/k01.json`-`k16.json`) were people searches before R2; none was on this story.
     - Phrasings per beat: the swear moment (Y3, Y5); the belief (Y1, Y2, Y5, Y7); the CHD line (Y8, Y9, Y10).
   - **Other tellings of each line:**
     - Paris's lantern story elsewhere: none found (Codex web research, Y3, Y5, IG).
     - Her strict-house lines: CHD 534 s (used). Extra's package `mvUM-SbolrM` plays the same line (pulled and read, § 5).
   - **Other voices:** Corey Feldman (out, above); siblings, Prince, collaborators (none found on swearing, Y4, Y7); Michael's own words (none in HD, `6PEhHjKjVcI` pulled: songs and SD clips).
   - **Our own channel:** both spans are unused by AW (§ 1).
2. **Downloaded, transcribed, read around the line:**
   - ZL 2170-2350 s (disk copy) and CHD (disk copy, transcript from `projects/aw-mj-scan-2026-11-13`), read 518-548 s.
   - Frames: a shot map, a cut-point sheet `dl/r2/cutpts/sheet.jpg`, lip strips, face crops.
   - Audio: RMS at every edge (`dl/r2/edges/RMS-EDGES.md`), 20 ms spectra at both swears, silencedetect at the swear, and the audio classifier's music check on every beat.
3. **Variants:** 6 rows in § 2's table: 4 orders (V1, V1-alt, V2, V3) and 3 hooks (H1 as in V1; H1 from "Someone had written, like," at 2192.50, 3.39 s longer; H2 in V4).
4. **Advisor (Fable):** called before committing (9 Dec, evening) and on the final (§ 7).
5. **Cold read:** a Sonnet cold read of the files (§ 7).
6. **AW checklist:** § 3.
7. **Not done:**
   - a human listen (I can't hear): the 4 ear checks and the unidentified sound;
   - the full anchor test (the build recipe on a 2 s test, the same face region as Prince). Only a by-eye partial was done.

## 5. Extra's "Strict Rules" package (`mvUM-SbolrM`, 407,769 views): a mainstream outlet used this exact line
- **Pull:** one paced pull, 0:00-2:00 of 2:21, machine-read (`dl/extra_asr/`).
- **It plays our exact CHD line:** "We weren't allowed to watch television or movies and stuff, either unless we were studying it for film with the sound off…" at Extra 40.54-48.04 s. The narrator calls it "her surprisingly strict upbringing".
- **What that shows:** a mainstream outlet picked this exact line as its example of a strict upbringing. It's a 2:21 package on several topics, so its 407,769 views (`api/v_r2_paris_tellings.json`) can't be credited to this line. It's a note, never added to p.
- **The rest of the package:** the masks answer, homeschooling at Neverland, and the rides being for underprivileged children.
- **Not ours to use:** Extra's own frames include Paris as a child at the 2009 memorial (minors) and the engagement news. We build from CHD itself, never from Extra.

## 6. Files
- `R2-PHASE2.md`: step 1 and step 2 records.
- `api/`:
  - `v_r2_zl.json`, `v_r2_chd.json`, `cm_zl_relevance.json`;
  - `v_r2_paris_tellings.json`, `v_r2_paris_tellings2.json`, `v_r2_cursing_shorts.json`, `v_r2_leads.json`, `v_r2_mj_cuss.json`, `v_r2_once_said.json`.
- `dl/r2/`:
  - `raw/zl_2170.mov` (source 2170-2350) and `transcript/words.json`;
  - `cuts.txt` (shot changes, clip seconds + 2170);
  - `cutpts/sheet.jpg`, `lips/*.jpg`;
  - `edges/`: 16 kHz WAVs, the span WAVs (`span_hook`, `span_chd`, `span_b345`, `span_end`) and `RMS-EDGES.md`.
- `dl/chd/`: `full_534.png`, `face_534.png`, `shelf_photo.png`, `sheet_518.jpg`.
- `dl/anchor/`: the Prince ABC anchor test (`anchor_compare.jpg`, `overview.jpg`, the 9:16 test frames).
- `dl/extra/` and `dl/extra_asr/`: Extra's package, 0:00-2:00, machine-read.
- `dl/proof/` and `dl/proof_asr/`: the 407K Short, pulled and machine-read.
- `work/IG-LOG.md`: Instagram rows 12 and 19-45, and YouTube browser rows Y1-Y10.

## 7. Advisor and cold read
- **Advisor (Fable), before committing (9 Dec, evening).** Applied:
  - the CHD in point moved off "Like" (measured at 534.12);
  - "same thing" offered only as V1-alt;
  - tight edges measured;
  - the shelf photo checked;
  - music checked;
  - the speaker checked by lip strips.
- **Cold read (Sonnet, files only, 9 Dec): 11 findings.**
  - **Fixed:**
    - § 7 itself;
    - rule 5 (the pillar logic and the hub's queue record);
    - the description and premise, which named a car and a farm that aren't in the cut;
    - the cutaway wording ("crash" is on Paris);
    - rule 2's weak link, now named;
    - the pause numbers;
    - source quality: RMS tables saved, beats 3-5 checked, the Prince anchor test, Pakistan, cost;
    - the editor actions: beep windows, crop, label, prompts, the unidentified sound;
    - citations: comment rank, IG row 12, the API files, the long-hook variant, R2-PHASE2's status;
    - Instagram row 45 and the Y9/Y10 wording.
  - **Kept as a named risk:** V1 is 0.7 points over the 80 % note. If the hub wants the literal SOP line, V3 (77.4 %) is the swap.
- **Advisor (Fable) on the final (9 Dec, night):** verdict nearly ready to send, and V1 kept as the pick. It re-added the new numbers and they hold. Applied:
  - beat 2's dropped exception named, and V1-full added (34.53 s, 70.9 %);
  - the Extra claim reworded (no view credit);
  - the anchor test called a partial and moved to Not done;
  - the face-cam rule checked (the payoff span is flagged, with a push-in);
  - the unidentified span ends at 28.35;
  - R2-PHASE2's comment rank fixed.
