# M2 verdict: "Michael Jackson's Daughter REFUSED 🥹" (Paris: Josh Peck 30 Nov 2026 + Call Her Daddy 12 Aug 2026)

Lane `aw-mj-speed` (`local_9d33c873`), 10 Dec 2026. **v0.4 (~22:20 PKT, send-ready), after the cold read (`COLDREAD.md`, 13 findings), advisors #3 and #4, and a
narrow re-read of v0.3 (`COLDREAD-2.md`, 0 blockers / 3 major / 6 minor, all fixed here). NOT max effort yet:**
- **no human ear** on any line (I can't hear);
- **JP's sharpness test** (a zoom-out or the 2 s Iris + Proteus, at the build: SOP 3 is OPEN for JP);
- **idea-run thresholds B and D** were not met by this lane (§ 5).

## THE SEQUENCE (V-A, recommended: kept span 27.7 s, Paris on camera for every word but 0.47 s)
Every word below is printed by `tools/seq_words.py` from the transcripts, never retyped:
- JP = `asr/jp_moon.wav.en.json`, large-v3 on `yt/UFk3e5_hI2o_moon.mkv`. YouTube time = 1:00:10 + file time.
- CHD = `projects/aw-mj-scan-2026-11-13/transcript/words.json`, clip `paris_chd.mp4`. File time = YouTube time.

| # | ~s | Label | Exact words | Source, in → out (YouTube time) | Picture (the source's own shots) |
|---|---|---|---|---|---|
| 1 | 4.6 | PARIS JACKSON · MICHAEL'S DAUGHTER | "someone came to my show dressed like my dad and [cut] was like front row and center." | Josh Peck `UFk3e5_hI2o` 1:00:44.14 → 1:00:46.94 + 1:00:47.69 → 1:00:49.48 | Paris close-up, 1080p (her shot runs 1:00:42.30-1:00:57.58) |
| 2 | 3.0 | PARIS | "And I just looked at him and I was like, I'm not going to moonwalk if that's what you came here for." | JP 1:01:39.66 → 1:01:42.70 | Paris close-up to 1:01:42.23, then the source's own cut to Josh Peck's reaction (1:01:42.23-1:01:43.86) on "here for." (0.47 s) |
| 3 | 3.9 | PARIS | "I think he thought it was funny and I think he understood that it was, it was lighthearted and stuff." | JP 1:01:49.10 → 1:01:53.02 | Paris close-up (1:01:43.86-1:01:53.14) |
| 4 | 6.3 | PARIS · CALL HER DADDY | "I'm doing a rock show. I'm screaming into a microphone and someone's like, why didn't you moonwalk on stage? And it's like, that's the wrong show." | CHD `jR8-dzLECUE` 1:03:11.40 → 1:03:17.65 | Paris, pink chair, 1080p, one continuous shot (CHD 1:02:46-1:03:20 has no cut) |
| 5 | 9.9 | PARIS JACKSON · MICHAEL'S DAUGHTER (re-shown) | "if you're going to [cut] try and turn someone into something that is one of a kind when no one else has been able to hold a light to that. [cut] You're going to make yourself miserable doing that." | CHD 1:02:50.76 → 1:02:51.54 + 1:02:55.30 → 1:03:02.05 + 1:03:03.44 → 1:03:05.80 | the same shot |

- **Joints:**
  - Beat 1 cuts the 0.75 s pause inside "and … was" (silencedetect 36.89-37.74 file s, `proof/jp_moon_probe.txt`).
  - Beat 4 starts at the ASR's 1:03:11.40. "grunge show." runs straight into "I'm" with no silence (ASR 11.38 / 11.40), so this is a
    20 ms butt joint for polish-boundaries. The 10 ms RMS shows a −39 dB dip at 11.50, but that is most likely the "d" closure of
    "doing", so cutting there would lose "I'm". The joint is unproven until the build's polish pass (and no ear here).
  - **Fallback in-point if polish-boundaries can't split "show." from "I'm":** 1:03:10.30, the only real gap in that run (after
    "like," 3789.96 → 3790.30). Beat 4 then opens "yeah, I'm doing a grunge show. I'm doing a rock show. I'm screaming…": +1.10 s,
    kept span 28.79 s, CHD 17.24 s (60 %).
  - Beat 5 cuts "kind of, you know," and two pauses.
  - The build runs polish-boundaries on every joint. Hard cut on "that."
- **Length:** kept span 27.69 s. JP is 11.55 s (42 %) and CHD 16.14 s (58 %). The rough cut's dead-air pass still trims the 0.42 s
  pause after "dressed" and the 0.50 s pause before "that's the wrong show".
- **Clean:** no swear, drug or self-harm word. No music (AW rule).

**His call before anything else:** 58 % of this Short is Call Her Daddy, and Affan cut a CHD beat from both recent Paris Shorts:
- 23 Nov: "alex cooper bit is not good" (`research/aw-mj-2026-11-23/SEQUENCE-daughter.md` v2.1);
- 10 Dec: Swore, with no reason given.

If CHD goes, the Short fails SOP rule 1. No other HD sitting has this story (searches s06-s13).

**The arc:** a fan comes dressed as her dad → she tells him she won't moonwalk → he took it well → people keep asking at her rock
shows → why, in her words: trying to "turn someone into something that is one of a kind when no one else has been able to hold a
light to that" will make you miserable.
**What the viewer gets:** Michael's daughter on the people who want her to be him. "Her" and "him" are OUR reading: Cooper's
question (not in the Short) is about the expectations on her "because of … who your father is"; her kept words say "someone" and
"something". Beat 5 re-shows the label "PARIS JACKSON · MICHAEL'S DAUGHTER", so Michael's name is on screen for the payoff.
**Who "someone" is:** beat 5 never names Michael. Her own words carry the link: "my dad" (beat 1) → "moonwalk" (beats 2, 4) →
"something that is one of a kind". CHD context: Cooper's question (1:01:27.6-1:02:00.3) is about the expectations placed on her
"because of, you know, who your father is". Cooper is on camera for that line (cuts at 1:01:46.99 and 1:01:58.72).

**Order note:** in CHD, beat 5 ends 5.7 s before beat 4 starts, inside the same answer to that question. V-A puts the example (the
rock show) before the reason. V-B keeps the source order (§ 6).

## 1. Title, description, p
- **Title: Michael Jackson's Daughter REFUSED 🥹** (4 words, 34 characters before the emoji). It pairs with V-A:
  - "REFUSED" is her own turn in beat 2 ("I'm not going to moonwalk"), heard by about second 7, so the title pays early.
  - 🥹, not 😳: the Short is warm (he laughed, she calls it lighthearted) and ends tender, not on a rebuke.
  - AW's own REFUSED title: "Michael Jackson's Mother Refused To See His Body 💔" 2,020,800 (`xuRARsLf-u4`, 20 Oct).
- **Other pair:** V-B with "Don't Ask Her To Moonwalk 😳" (5 words, 25 characters): source order, ends on the laugh.
- **Dropped:** "Nobody Can Be Michael Jackson" overstates her words (cold read).
- **Description:** "A fan came to Paris Jackson's show dressed as her dad, front row and center. What she told him, and what she says about
  anyone who expects her to be Michael. #MichaelJackson #ParisJackson #Moonwalk #Shorts" (2 sentences, 4 hashtags).
- **p (500K+): 50 %.** The cell is "MJ first telling + one of his children on camera"
  (`research/aw-winner-hunt-2026-12-09/CALIBRATION.md` line 61). The hub rules.

## 2. Which cell, and why
- **First telling:** AW has never told this story.
  - AW's 301 uploads (`research/aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json`) have one moonwalk title: "Jaafar Jackson On
    Perfecting His Uncle's Moonwalk" (`K9EVU1xwyv8`, 25 Apr 2026, 2,629,018). That is Jaafar's biopic prep, a different story, so
    M2 is not a follow-up of it. (v0.2 said "no AW title has moonwalk": wrong, fixed.)
  - No AW project uses JP or CHD 3770-3797. A grep of `projects/` for "hold a light", "wrong show" and "why didn't you moonwalk"
    finds nothing.
  - The idea bank lists it as MJ-056, never built (`research/aw-theory-book-2026-12-05/redo/BANK-mj.md`). The 17 Nov "Moonwalk He
    Promised" never shipped.
- **His child on camera:** Paris (28) speaks every word, on camera for all but the last 0.47 s of beat 2 (the source's cut to Josh).
- **Fit:** the cell's 7 members include the child's own stories (CALIBRATION lines 104-116): Kids Didn't Know Their MOM 637K,
  FORCED To Mask 78K, Daughter Attempted S**CIDE 1.54M. So a Paris story about her dad fits. (v0.2's "Michael is the subject in 5
  of 7" had no source and is deleted.)
- **Caveats the file supports:**
  - n = 7, and no member since 10 Nov;
  - three of the five hits sit at 566-637K, close to the line;
  - by child, Paris is 4/5;
  - the last Paris Short, "Daughter Said THIS" (25 Nov, 51K), was a FOLLOW-UP (`teardown/TEARDOWN.md` line 451), not this cell.
- **Unmeasured notes (never added to p):**
  - Paris on stage with fans is a live wave: `bz52PRfgtH4` 5,061,161 (4 Nov); `A5REKjLFD8A` "Reminds Everyone of Her Father"
    2,193,318 (9 Dec); `3sjL76JuLGk` 634,041 (14 Nov) (`api/s09_fan_dressed.json`).
  - The same moment has ONE Short: `X8EySpOdRro` (pk updates) 722,606, 25 Jul 2026, 20 s. It is a re-upload of a TikTok by
    @demurvdj8qv (a 94-like comment).
  - The 30 Nov telling is unclipped: Josh Peck's own Shorts from the episode are WikiFeet 22,275 and Driving 13,747 (`api/s07`).
    Neither CHD line is clipped (`api/s08`; `api/s10` returned 0 items).
  - Our own Jaafar moonwalk Short (2.63M) shows the word draws on AW.

## 3. The hub's two questions
### (a) What the 30 Nov telling adds over the 17 Nov NO PICK ("The Moonwalk He Promised", ≈115K, `research/aw-mj-2026-11-17/coldread.md`)
The 17 Nov cold read had 20 findings. Against this sequence:

| # | 17 Nov finding | Now |
|---|---|---|
| 1 | BLOCKER: the cut let viewers think Michael answered Paris (Walters 1997 was about his baby son) | **Fixed.** No Walters and no Michael voice. The only words about Michael are hers |
| 2 | BLOCKER: two topics joined by the word "stage"; "wrong show" was a grunge joke, not a refusal | **Fixed, and reframed in her words.** One story: the fan in her dad's look → her refusal (JP beat 2, the event itself) → why. "Wrong show" now carries its own setup ("I'm doing a rock show. I'm screaming into a microphone"), so the genre joke is hers, said as the example before her reason |
| 3 | MAJOR: Judgment invented (one 67-like comment) | **Partly fixed.** 100 comments under `X8EySpOdRro` (`api/c_X8EySpOdRro.json`): "I was waiting for her to start moonwalking" (67), "so does that mean ever or just tonight?" (50), "She is definitely her father's daughter" (367), "Stop constantly comparing her to her father" (81). Real but thin (the top comment has 582 likes) |
| 4 | MAJOR: Instagram first filter empty | **Still weak.** 8 searches, 15 loads (`ig/IG-LOG.md` passes 2-3). The only post of the moment is `DbRxlK9AF6K` (@_.billie.jean.babe._, 27 Jul 2026): 1,869 likes / 62 comments / 188 reposts / 394 shares; top comment "And he'd be so proud of her" (113). No post of the 30 Nov retelling or of either CHD line |
| 5 | MAJOR: beat-1 proof did not prove the line | **Fixed.** The promise line is gone. The moment's own clip is 722,606 |
| 6 | MAJOR: beat 4 was a 9.39M Short already in feeds | **Fixed.** Walters is gone |
| 7 | MAJOR: pricing optimistic, conditional | **Fixed by rule.** p = the cell only (hub, 9 Dec) |
| 8 | MAJOR: hook on a 480p fan re-upload | **Fixed.** The hook is a 1080p close-up from 30 Nov 2026 (anchor in § 4) |
| 9 | MAJOR: title overclaims ("Never Taught Her") | **Fixed.** "REFUSED" is her own beat 2. It is about that night, so a 9 May reel of her moonwalking does not contradict it |
| 10 | MAJOR: "this little boy" confusion | **Fixed** (Walters is gone) |
| 11 | MAJOR: overlap with the unposted Dad Short | **Fixed.** The Dad sources (Walters, 2012) are unused. CHD fed NO Idea, Masks, BEST Dad and Daughter Said THIS, but not these spans |
| 12 | MAJOR: "no Short joins these" overclaimed | **Checked:** `api/s06`-`s13`, all saved (s10: 0 items). The only same-moment Short is the 722,606 fan clip. No upload joins JP and CHD |
| 13 | MAJOR: listening and context not done | **Done by machine:** large-v3 word times (JP), CHD words 3640-3840, camera cuts, joint RMS, per-beat loudness (`proof/beats_loudness.txt`). **No human ear** |
| 14 | MINOR: advisor/final read missing | This run: advisor #1 and #2 before committing, #3 on v0.3, #4 on v0.4 (the final), a cold read (§ 7) and a re-read of v0.3 (`COLDREAD-2.md`) |
| 15 | MINOR: PASS rows with hedges | The gate rows below carry evidence or say OPEN |
| 16 | MINOR: beat 1 timing ambiguous | Every in/out comes from word times, and two joints are measured |
| 17 | MINOR: the 12.08M dance clip used as proof | **Removed** (SHORTLIST corrected 20:58) |
| 18 | MINOR: Motown 25 window unverified | Not used |
| 19 | MINOR: Paris at 14 | Not used. Paris is an adult in both sittings |
| 20 | MINOR: Instagram-first reversed | The hook is the event, in her own voice |

**In one line:** the new telling fixes the sourcing and the story: HD, first-person, one arc, Paris on camera for all but 0.47 s. It does NOT add
proof. The moment's only proof is still the 722K fan clip, and Instagram has one 1.9K-like post.

### (b) Is a second Paris story this week a risk?
- **No source overlap.** "The Night Michael Jackson Swore" (delivered today, per the hub) is all Zane Lowe since Affan cut its CHD
  beat. M2 is Josh Peck + CHD.
- **Spacing data:** two Paris first tellings 7 days apart both hit: BANNED 6,060,678 (5 Sep) → Kids Didn't Know Their MOM 636,947
  (12 Sep). The decay CALIBRATION measures is in FOLLOW-UPS: Paris 1.54M → ELECTROCUTED 35K. That is one pair (n = 1), not a rule.
- **CALIBRATION line 79:** "never plan a batch on two 50 % picks alone". Swore and M2 are both 50 % picks, so the week's plan should
  not count on both.
- **Linked question:** Swore itself now fails SOP rule 1 (one source; `projects/mj-paris-night-he-swore/BRIEF.md` line 49). Both
  Paris Shorts hang on the same question: does Affan want Call Her Daddy at all?
- **Recommendation:** whichever Paris Short posts first, the other goes 3+ days later, as a separate shot, not a pair.

## 4. Gate statement (PITCH-CHECKLIST § 0) and the SOP
| Gate | Result | Evidence |
|---|---|---|
| SOP 1: two source videos | PASS | JP `UFk3e5_hI2o` 11.55 s (42 %) + CHD `jR8-dzLECUE` 16.14 s (58 %). One voice (Paris): a note, as with Books and R2 |
| SOP 3: crisp HD, on camera, on YouTube | PASS CHD / OPEN JP (test at the build) | JP 1920x1080 h264, 29.97 fps, 1.94 Mbps (`proof/jp_moon_probe.txt`). CHD 1920x1080, 23.976 fps. Paris is on camera for every word but the last 0.47 s of beat 2 (the source's own cut to Josh). **Anchor, the same eyes-to-nose region as the Prince tile** (`anchor/eyes_region_vs_prince.png`): top row = Prince 25 (approved), SO (accepted for Books), then JP at 1.78× / 1.33× / 1.0×; bottom row = Prince, SO, then CHD at 1.78× / 1.33×. By eye, **CHD is level with Prince and above SO** (lashes and iris resolve). **JP is level with SO and just below Prince** (soft skin, compression). At the same region every zoom level shows the same source detail. So the checklist's "just below → test a zoom-out on blurred fill" is judged at phone size: `anchor/jp_zoomout_vs_prince.png` (whole face) shows the 1.33× zoom-out reading clearly sharper. **The JP beats are built at 1.33× on blurred fill if the full 9:16 looks soft.** The 2 s Iris + Proteus test stays a build step |
| SOP 5: niche mix | hub | MJ lane. The hub slots the week |
| SOP 6: spoken open and end | PASS | Opens on "someone came to my show dressed like my dad", ends on "…miserable doing that." |
| SOP 7: pitch format | PASS for the 5 beats | Title, premise, exact link and in/out for every beat. The optional Michael cutaway (§ 6) is NOT part of the pitched sequence: it has no in/out and is an SD upscale, so it is his call at the build or dropped |
| Plays from Pakistan | PASS | `regionRestriction` none on both (`api/v02`, `api/s08`). JP pulled here today |
| Not a competitor's re-cut | PASS | Both are the original sittings. The 722K fan clip is proof only, never picture |
| Minors | PASS | None. Paris is an adult, and no child is in frame (sheets) |
| Audio | PASS | `proof/beats_loudness.txt`: JP beats −17.1 to −17.8 LUFS (peaks −6.7 to −8.6). CHD beat 4 −15.5 (peak −3.5), beat 5 span −16.2 (peak −2.5). JP whole-section LRA 3.0 (`proof/jp_moon_probe.txt`). No music under the voice |
| Censor | none needed | No swear, drug or self-harm word in the kept words |
| G1 Quotable image | PASS | "dressed like my dad … front row and center"; "I'm not going to moonwalk if that's what you came here for" |
| G2 What's on screen | ⚠ WEAK | There is no usable footage of the moment: the only copy is the 722K re-upload, phone video from behind heads. The Short is two sit-down talking heads, plus an optional Michael cutaway (§ 6) |
| G3 Tone | PASS | JP light and smiling (`proof/jp_moon_sheet.jpg`); CHD earnest at the payoff, with a laugh line before it |
| G4 Freshness | PASS | Our join exists nowhere found (`api/s06`-`s13`). Same-moment proof 722,606. AW's only moonwalk title is Jaafar's (2.63M, 25 Apr), a different story |
| G5 Facts | PASS | **Her own words in two sittings** (30 Nov; CHD 12 Aug, after the show). **The fan clip** (pulled 21:17, `proof/fan_X8EySpOdRro_sheet.jpg`) shows Paris at the mic on a small stage ("…TX" sign), laughing, uploaded 25 Jul. The fan is never in frame, so his outfit is not confirmed by picture, and nothing about it is shown or claimed on screen (the old beat 2 is dropped). **What she says on stage** (large-v3, `asr/fan.wav.en.txt`): "I'm not going to [moonwalk] because that's what you're hoping for" (1.6-3.7 s; the ASR writes "move long"; I read it as moonwalk from the context, with no ear), then "I'm usually wearing combat boots and it's just anatomically impossible. Also this is like grunge music that died off 30 years ago." That matches both tellings: the refusal, the grunge genre (JP "a genre that died 30 years ago"; CHD "a grunge show"). The event is confirmed on video |
| Judgment | ⚠ thin | In real comments (§ 3a row 3), answered by her in beat 5 |
| Shape | one arc | Setup (fan in her dad's look) → turn (she won't) → ending, her reason: trying to "turn someone into something that is one of a kind" will make you miserable ("her / him" is our reading, § THE SEQUENCE). A feeling, and a lesson in her words |
| Proof | ⚠ thin | YouTube same-moment 722,606. Instagram: one post, 1,869 likes / 394 shares (`DbRxlK9AF6K`) |
| His rules | ⚠ named | No music; labels low; captions under the lips. **CHD is 58 % and he cut CHD twice** (His call, top) |
| Why it's interesting enough | | Michael's daughter tells a fan dressed as her dad she won't moonwalk, then says trying to "turn someone into something that is one of a kind" will make you miserable |

## 5. Max-effort statement (MAX-EFFORT-GATE items 1-8)
**NOT max effort yet:** the same open items as the header: no human ear on any line (I can't hear); JP's sharpness test (SOP 3
OPEN for JP, a build step); idea-run thresholds B and D not met by this lane (below).
- **YouTube (Data API, label `aw-mj-speed`):** 13 searches (`api/s01`-`s13`, all saved), the `videos` stats for each, 3 `videos`
  lookups (`api/v01`-`v03`) and 1 `commentThreads` (100 comments, `api/c_X8EySpOdRro.json`). By beat:
  - **The fan and her refusal (beats 1-3):** s06 "paris jackson moonwalk", s07 "paris jackson josh peck", s09 "…fan dressed as
    michael jackson concert", s10 "…why didn't you moonwalk" (0 items).
  - **"Wrong show" (beat 4):** s06, s08, s10.
  - **The payoff (beat 5):** s08 "…call her daddy expectations dad one of a kind", s11 "…nobody can be michael jackson", s12
    "…compared to her father expectations".
  - **Other voices:** s13 "prince jackson moonwalk dad" (Prince on Jaafar's recreation, ET `VpFNXZfaCYc` 629,538: biopic praise,
    a second topic, not used). Bigi: no on-camera sitting found. Josh Peck's own lines in the section are setup chat ("You
    couldn't."), nothing usable. The 2024-2026 Paris sitting pool was listed as exhausted on 9 Dec (`mj-family/paris/YT-LOG.md` Y18).
  - **Our own channel:** 301 uploads checked: one moonwalk title (Jaafar, a different story). Projects grepped for the CHD and JP
    lines: no repeat.
- **Instagram (a Sonnet helper, `ig/IG-LOG.md`), 18 loads in all, 0 blocks:**
  - pass 1: 3 loads, Christmas only;
  - pass 2 (the moonwalk beat): 6 searches, 2 posts read, 8 loads. One post of the moment, `DbRxlK9AF6K` 1,869 likes. Three
    phrasings returned no results;
  - pass 3 (the 4 unopened moonwalk results + the CHD beats): 2 searches, 5 posts read, 7 loads. No post of either CHD line. The
    nearest is `DcHxZbmAg9q` (12.8k likes, 17 Aug UTC), her CHD answer on what Michael would think of her music: the family of the
    line Affan rejected, not ours. About 13 of 15 "paris jackson call her daddy" results were not opened.
- **Downloaded and read:**
  - **Josh Peck:** 1:00:10-1:02:05 (1920x1080) and 41:50-43:50 (landed; NOT transcribed, M3 dropped).
  - **The fan clip** `X8EySpOdRro` (640x1280, 19 s; fact check only).
  - **CHD from disk:** `E:\Bullshit Folder\KIDS\Paris Jackson- Love, Loss, & Listening to Your Intuition.mp4` (1920x1080,
    4313.45 s = the YouTube length).
  - **Transcripts:** JP and the fan clip by faster-whisper large-v3 on the GPU (the fan clip at 22:15, under the ASR and GPU locks). CHD words.json read 3640-3840 (Cooper's question
    through the line after the payoff).
  - **Checks:** camera cuts (JP 19; CHD 3680-3726 and 3766-3800), 10 ms RMS at the beat-4 joint (no silence there), EBU R128 per beat
    (`proof/beats_loudness.txt`), contact sheets (`proof/jp_moon_sheet.jpg`, `proof/chd_3766_sheet.jpg`,
    `proof/chd_3684_sheet.jpg`, `proof/fan_X8EySpOdRro_sheet.jpg`), anchor tiles (`anchor/`).
- **Variants:** 3 orders (V-A, V-B, V-C) and 3 hooks (§ 6). Runner-up idea named (Books, shown and waiting).
- **Advisor:**
  - #1 before the shortlist (~20:15);
  - #2 before committing (~20:50). Applied: camera per line, CHD context and date, the proof row corrected, the cell fit stated,
    Swore's sources checked;
  - #3 on v0.3 (~21:50). Applied: the beat-4 in-point reverted to 11.40, pending evidence marked pending, two cold-read findings
    relabelled "answered, not applied", the anchor tiles re-cropped to Prince's eyes-to-nose region (JP just below Prince, CHD level), SOP 7 limited to the beats, the status line
    lists every open item;
  - #4 on v0.4 (~22:15). Send after one consistency pass. Applied: stale "final advisor" lines fixed, the § 5 opener matches the
    header, the "her / him" gloss quoted in the Shape and Why rows, a fallback in-point for beat 4. The "Hook = claim only" memory
    was checked: it is a Scott Shorts rule, so it does not bar beat 1's speaker label on AW.
- **Cold read:** done (a fresh Sonnet subagent, files only, `COLDREAD.md`): FIX THEN SEND, 1 blocker, 7 major and 5 minor. Handled in § 7:
  9 applied, 3 partly, 1 answered and not applied (finding 3, the title/ending pair: an open call).
- **Re-read:** the fixes changed the sequence (a beat dropped, one extended, a joint cut), so a fresh Sonnet re-read v0.3
  (`COLDREAD-2.md`): FIX THEN SEND, 0 blockers, 3 major and 6 minor, all label or wording fixes. All are applied in v0.4. It confirmed
  the sequence table, the totals, the cited paths, the numbers and the camera claims.
- **Checklist:** PITCH-CHECKLIST § 0 (above), § 2 source quality, § 3 freshness, § 4 shape, § 5 his rules.
- **Not done, and why:**
  - **No human ear** (I can't hear).
  - **The idea-run thresholds B and D** (20+ Instagram searches, 25+ candidates) were not met by this lane. The 17 Nov run met B
    for the moonwalk lane (24 searches), and this is a one-pick verdict on a beat the hub assigned.
  - **The 2 s Iris + Proteus test** is a build step. The zoom-out fallback is shown in stills.
  - **CLAIMS.md** was not written (not my file). The hub logged the claim in HUB.md.

## 6. Variants, risks, prediction
**Variants compared (same words, different order or hook):**
- **V-A (recommended):** 1 → 2 → 3 → 4 → 5. Ends on her reason ("…one of a kind … miserable doing that.").
- **V-B (CHD in its own order):** 1 → 2 → 3 → 5 → 4. Ends on the laugh ("that's the wrong show."). No reorder, but the reason sits
  in the middle. It pairs with "Don't Ask Her To Moonwalk 😳".
- **V-C (CHD hook):** 4 → 1 → 2 → 3 → 5. Opens on the rock show and "why didn't you moonwalk on stage?". But she quotes someone, so
  it is not her claim in the first 3 s, and the setup is a CHD line (58 % → front-loaded on the source he cut twice).
- **Hooks compared:** H1 beat 1 (the event, a picture in words; chosen), H2 beat 4 (the question), H3 beat 2 (the punchline first,
  then why; it spends the laugh before the setup).
- **Build option, not a beat:** a short cutaway of Michael moonwalking over beat 2 or 5, from VIDEO only (never a still, never a
  competitor's Short). The one Affan has approved for Billie Jean before is the 2001 MSG show `Jg4oHkfM_t4`
  (`projects/mj-last-tour/raw/BJ30_MSG2001_billie_jean_1080.mp4`, 1440x1080). It is an AI upscale of SD: he chose it "because it's
  in 4K", and the Son BRIEF line 87 notes its true source is SD. Its in/out is picked from frames at the build. Motown 25 (SD) is
  out.
- **Shown-and-waiting alternative (not re-pitched):** Books V-B ("Michael Jackson's Kids EARNED Toys 📚", 21.2 s, ~50 %). The hub
  sent Affan the full sequence on 9 Dec ~21:14 PKT; he picked the Paris swear night and the HP raw cuts instead.
- **Speed alternative (SHORTLIST S1):** "Speed's Bodyguard Cried In China 🥹" (Unc's birthday cake for Rudi, `dJJ2bBdn4tA`
  3,310,050 in a day), 10 % cell. **Gap: SOP rule 1 needs a 2nd source video.** The 2025 Unc stream was not located.

**Risks, named:**
1. **CHD is 58 %, and Affan cut a CHD beat from both recent Paris Shorts** (His call, top). If he cuts it, rule 1 fails.
2. **Proof is thin:** one 722K same-moment clip and a 1.9K-like reel, against Books' 604K Short and 113K-like reel.
3. **"Seen it":** a 722K clip of the moment exists. Ours is her telling plus why, not the clip.
4. **Comment risk:** the race doubt (359 likes under the fan clip) and this week's estate fight may show up in comments. Neither is
   in our words.
5. **The last word is "miserable".** If that lands wrong, V-B ends on the laugh.
6. **"someone" / "something" in beat 5** rest on her earlier words for their meaning (§ THE SEQUENCE). A viewer who skips beat 1
   hears a general line.
7. **Picture:** two talking heads for 27 s. That is G2 weak, and the optional cutaway is the only Michael on screen.

**Locked prediction:** p(500K+) = **50 %** (the cell, § 2). No centre is stacked on top (hub scoring rule, 9 Dec).
- **5K pre-mortem:** the first 3 s are a podcast anecdote with no picture of the event. Viewers who saw the 722K clip swipe. Two
  talking heads, and Michael is never seen unless the cutaway goes in.
- **5M pre-mortem:** it rides the Paris-on-stage wave (5.06M; 2.19M on 9 Dec). The comment reflex "she's her father's daughter" is
  strong, and the payoff ("no one else has been able to hold a light to that") is a line MJ fans send.

## 7. Cold read (`COLDREAD.md`, Sonnet, files only): what was done with each finding
| # | Finding | Done |
|---|---|---|
| 1 | BLOCKER: no Michael in the payoff; covers unchosen, stills banned | **Partly applied.** No cover is needed now: Paris is on camera for all but 0.47 s (the source's cut to Josh), and no still is planned. **v0.4:** beat 5 re-shows the speaker label "PARIS JACKSON · MICHAEL'S DAUGHTER", so Michael's name is on screen for the whole payoff. Her own words there still say only "someone" / "something" (risk 6) |
| 2 | MAJOR: "why nobody can be Michael" is a gloss | **Partly applied.** The "Nobody Can Be" title is dropped. The arc quotes her words. The description says "what she says about anyone who expects her to be Michael", which is Cooper's framing, not hers. "What the viewer gets" marks "her / him" as OUR reading. That reading is part of the open call with finding 1 |
| 3 | MAJOR: title, tone and ending disagree | **Answered, not applied.** The finding said don't keep REFUSED with a "miserable" ending. I kept both (the emoji changed to 🥹) because REFUSED is her turn, paid by second ~7, and the ending is her reason for it. The finding's own fix, V-B + "Don't Ask Her To Moonwalk 😳", is offered as the other pair. **An open call for the hub and Affan** |
| 4 | MAJOR: "on camera for every word" false | **Applied.** The wide-shot beat ("I thought it was sweet…") is dropped. Every place now says "all but the last 0.47 s of beat 2" (the source's cut to Josh) |
| 5 | MAJOR: SOP 3 PASS with the test undone | **Partly applied.** Still tiles at Prince's eyes-to-nose region: CHD passes. JP is just below Prince, so SOP 3 is **OPEN for JP** until the zoom-out or the 2 s Iris + Proteus test at the build. Loudness is saved to `proof/beats_loudness.txt`. F0 (not saved) is no longer cited |
| 6 | MAJOR: "no AW title has moonwalk" false | **Applied.** Jaafar's 2.63M moonwalk Short is in § 2 and G4 |
| 7 | MAJOR: s10 missing, count wrong | **Applied.** `api/s10_chd_moonwalk_short.json` saved (0 items, from the API log line 20:55:25). 13 searches = s01-s13 |
| 8 | MAJOR: Instagram stale | **Applied.** Passes 2 and 3 are in § 3a row 4, § 4 Proof and § 5 |
| 9 | MINOR: the fit caveat is unsupported | **Applied.** "5 of 7" deleted; the caveats the file supports are listed (§ 2) |
| 10 | MINOR: G5 on an unviewed clip | **Applied.** Clip pulled and viewed (sheet). The outfit is not confirmed, and is not claimed |
| 11 | MINOR: hook dead air | **Applied.** The 0.75 s pause is cut. "Kept span" is used, not "speech" |
| 12 | MINOR: beat 5 loses its setup; Swore fails SOP | **Applied.** "I'm doing a rock show…" added (a butt joint at 11.40, left to polish-boundaries). Swore's SOP 1 problem is named in § 3b |
| 13 | MINOR: CHD 51 % and his past cuts | **Applied.** Now 58 %, and it is the first thing after the sequence (His call) |
