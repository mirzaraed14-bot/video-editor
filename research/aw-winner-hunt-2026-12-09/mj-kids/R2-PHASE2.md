# R2 "The Night Michael Jackson Swore" (Paris on Zane Lowe): phase 2, 9 Dec 2026

The hub's order (9 Dec): (1) the original, its picture and every line timed; (2) a second quality HD source video that pays off the same premise;
(3) if it survives, a full VERDICT.md. Stop early if it dies.

## ▶ Status (9 Dec, night): SUPERSEDED by `VERDICT-R2.md`
- **The hub ruled the Call Her Daddy line IN as source 2** (9 Dec). The full sequence, the variants, the gate statement and p = 50 % (locked at the cell) are in `VERDICT-R2.md`. The step 1 and step 2 records below stand as written; their "no VERDICT, no p" lines are history.

## Status before the ruling (9 Dec, evening)
- **Step 1 PASSES.** It's the first-party Apple Music HD original (`jtFZfXDODnA`), with Paris on camera for the story and every line machine-timed (nothing played).
- **Step 2 is OPEN (SOP rule 1, two source videos).** It is **not dead**, but **no second HD source has been verified**.
  - Corey Feldman is out: his CNN clip has no such line, and every Feldman/MJ upload is framed on the allegations.
  - No sibling, collaborator, Prince, or second Paris telling turned up in saved transcripts, Codex web research or 7 browser searches.
  - No HD footage of Michael's own swearing turned up.
- **Fallback for the hub to rule on (not a VERDICT):** Paris's other sitting, Call Her Daddy.
  - **Source:** YouTube `jR8-dzLECUE`, "Paris Jackson: Love, Loss, & Listening to Your Intuition", 12 Aug 2026, 1:11:54, `hd`, 2,050,686 views (free `videos` call, `api/v_r2_chd.json`). The disk copy is 1920×1080, 4313 s.
  - **The line, 533.0-539.7 s, Paris on camera:** "same thing with like television. Like we weren't allowed to watch television or movies and stuff, either unless we were studying it for film with the sound off". The sentence runs on to 544.0, and the podcast cuts to the host at about 544 s.
  - **Picture:** a medium-wide shot of her in the chair (`dl/chd/full_534.png`). Her face is crisp by eye at native pixels (`dl/chd/face_534.png`). Laplacian variance is 142 on a 260×300 crop, a smaller crop than the Zane Lowe 600×700, so the two numbers aren't directly comparable.
  - **Unused by AW:** the masks Short took Call Her Daddy 901.9-929.4 s and 982.8-984.0 s only (`projects/paris-jackson-masks/edl.json`). The "CHUCK E. CHEESE" caption in `projects/aw-code-trial-parents/captions/graphics_raw.json` belongs to that masks answer ("PUT ON your masks… GO TO CHUCK E. CHEESE AND BE NORMAL THIS WEEKEND"), not to the 530 s line.
  - **SOP fit:**
    - Rule 1's kill line (at least 2 source videos) is met.
    - Its notes: 6.7 s of Call Her Daddy keeps Zane Lowe under 80 % only if the cut is 33.5 s or shorter. And Paris is the only speaker in both sources, so there's no second person on camera.
    - Rule 2: it's a strict-rules line, not a swearing line, so whether it escalates the same premise is the hub's call.
- **So no VERDICT.md, and no p is locked.** If a second source lands, the cell is 50 % (first telling + child on camera).
- **What would revive it:** the hub ruling the Call Her Daddy fallback in, or one HD, on-camera line from a sibling, a collaborator or Prince saying Michael didn't curse, with no allegation topic in the same answer (the hub's rule). The search terms tried are in `work/IG-LOG.md` Y1-Y8.
- **Strongest notes (unmeasured; never added to p):**
  - this exact moment has a **407,289-view YouTube Short** (`vUaJSVA6Faw`, 16 s) and a **181k-likes Instagram reel** (`DcxAGqtIEwB`);
  - the original's first comment in relevance order (655 likes) is about this story;
  - the topic "Michael swearing" has an 825,219-view Short.

## Step 1: the original

**The source.** Apple Music, "Paris Jackson: "the breeze," "just me and you," and Family | Zane Lowe Interview", YouTube `jtFZfXDODnA`.
- Published 31 Aug 2026. 48:18, `hd`, 224,843 views, 5,470 likes (free `videos` call, `api/v_r2_zl.json`).
- **The disk copy was used instead of a paced pull.** File: `E:\Bullshit Folder\Henry\Paris Jackson_ _the breeze,_ _just me and you,_ and Family _ Zane Lowe Interview.mp4`.
  - 2897.1 s against the API's PT48M18S, 1920×1080, 23.976 fps. Same upload, so no download was needed.
- The window 2170-2350 s was copied to `dl/r2/raw/zl_2170.mov` (the original is untouched).
- WhisperX large-v3 ran under gpu.lock: `dl/r2/transcript/words.json`.

**The picture.**
- 1080p and crisp by eye at full size (`dl/r2/swear_face.png`).
- Laplacian variance of a 600×700 luma face crop:
  - the close-up runs 87-208 (2220, 2270, 2310, 2314 s);
  - the C5 Bigi reel was 26-32.

**Shot map** (scene detect plus a 2 fps sheet, `dl/r2/sheet_2321.jpg`; source seconds):

| span | shot | over which line |
|---|---|---|
| 2179.1-2290.5 | Paris close-up | hook, farm, lantern, "creeping", "cobblestones" |
| 2290.5-2292.0 | Zane cutaway | (pause) |
| 2292.0-2303.5 | Paris close-up | "a car drives by", "Dad gets spooked", "Takes off running" |
| 2303.5-2305.0 | Zane cutaway | "You hear a loud crash" (2304.29-2305.41): b-roll or a hold covers it |
| 2305.0-2315.6 | Paris close-up | "the lantern fly", the swear |
| 2315.6-2317.1 | Zane laughs | (laugh) |
| 2317.1-2320.1 | Paris close-up | "Which, now... just like that" |
| 2320.1-2321.6 | Zane cutaway | (pause) |
| 2321.6-2350 | **Wide shot**, both at the desk | "I was not allowed to swear as a child… booty… be quiet" |

- **The wide shot:**
  - Paris is small on the right. Her face there wasn't checked at full size (the 160 reading was a looser crop that took in the desk and mic).
  - A cut can end on the swear (P1) and skip the wide shot.
  - The studio screen behind them shows **a baby photo (a minor: flagged)** across its left two-thirds.
  - A crop on Paris (x ≥ 1350) leaves it out.

**The lines** (WhisperX word times, source seconds):

| # | span | line | on camera |
|---|---|---|---|
| H1 | 2192.50-2200.79 | "someone had written like, where did she learn to curse, because I know, I know her dad and family didn't" | Paris |
| H2 | 2215.81-2217.75 | "I know he didn't swear." | Paris |
| S1 | 2218.01-2220.07 | "Meanwhile, literally one of my favorite childhood memories…" | Paris |
| S2 | 2224.6-2233.9 | "…the middle of nowhere, Virginia. And we were staying on like a farm… cows and fireflies" | Paris |
| S3 | 2266.12-2267.34 | "you get woken up in the middle of the night" | Paris |
| S4 | 2269.80-2272.89 | "and your parent is standing over you with a lantern" | Paris |
| S5 | 2278.24-2280.06 | "And now you're creeping over through the property." | Paris |
| S6 | 2293.09-2294.89 | "And a car drives by on the main road." | Paris |
| S7 | 2296.89-2298.77 | "Dad gets spooked for some reason" | Paris |
| S8 | 2302.65-2303.41 | "Takes off running." | Paris |
| S9 | 2304.29-2305.41 | "You hear a loud crash." | Zane cutaway |
| S10 | 2306.87-2309.49 | "You see the lantern fly in the dark night sky." | Paris |
| P1 | 2310.35-2315.64 | "And then you just hear, sh\*t, I f\*\*\*ed myself up." | Paris |
| P2 | 2322.42-2325.80 | "I was not allowed to swear as a child." | wide |
| P3 | 2327.69-2330.27 | "Instead of saying butt, we had to say booty." (WhisperX writes "but") | wide |

- **The swear, measured** (silencedetect at -38 dB and 0.1 s RMS steps):
  - speech runs to 2311.41 ("sh\*t");
  - **silence 2311.41-2312.59 (1.18 s, under the 2 s clip-pause rule)**;
  - then 2312.6-2313.8 is voiced but WhisperX wrote nothing (earshot: AudioSet Speech 0.75, Snort 0.27, Gasp 0.13), so it's a gasp, a laugh or a word the ASR missed;
  - "I f\*\*\*ed myself up" runs 2313.74-2315.64.
  - Beeps (censor rule): two, on "sh\*t" and "f\*\*\*ed". Their edges must be set from the waveform at build, never from WhisperX stamps. The line stays whole.
- **Budget:** the full telling, with the hook and P2-P3, comes to about 31 s of Paris alone. But the 407K Short (step 2, round 3) carried the payoff on 16 s (S7-P1) with no spoken setup. So the setup can shrink to make room for a second source in a ≤ 35 s cut.

## Step 2: the second source (open)
- **Saved files, checked:**
  - the token scan of 592 `words.json` files;
  - a phrase scan of 816 segment, `*.words.json` and `*transcript*.json` files ("never cursed / didn't swear / bad words / no cursing / cuss…").
  - **No usable line.**
    - Hotboxin with Prince (`prince_tyson_hotboxin` 3759 s): "You know how Mike talks nice… no cursing?" is the co-host's aside inside a Chaka Khan story. It's parked as a note for teardown, since Prince sittings are teardown's lane now.
    - Michael's home movies: "another name, which I don't want to say. It's not a bad word". It isn't about cursing.
- **Out of bounds:** the fan upscale (`E1SPpacyD74`), ruled OUT by the hub (AI upscale on a real face).
- **Outside research:** Codex with live web search, for leads only (YouTube IDs). Each lead was checked with a free `videos` call, then paced sections of 2:00 or less, a resolution probe and a full-size frame, and only then ASR.

**Outside research, round 1** (Codex `gpt-6-luna`, live web search; answer saved as `work/CODEX-R2-second-source.md`):
- **Nothing verified** for any of the three asks: a family member or close collaborator in 2015+ HD saying he never cursed; Paris telling the lantern story elsewhere; Michael himself on camera.
- **Lead 1, Corey Feldman on CNN, `u-rtftB-7qs`.**
  - "Corey Feldman on Michael Jackson", CNN, 29 Oct 2013, 2:47, `hd`, 571,635 views (free `videos` call, `api/v_r2_leads.json`).
  - Codex cites an ABC News report (Nov 2013) quoting Feldman: "He never cursed, did drugs." That's a different interview, not opened here.
  - Paced pull 1 (0:00-2:00, `b[protocol^=m3u8]`) returned "Requested format is not available" (rc=1, not a block, no flag). The formats were listed, then two sections were pulled (round 2).
- **Lead 2, Rolling Stone, Jan 2017 (print; Codex's citation, not opened here):** Paris: "He did have kind of a potty mouth. He cussed like a sailor."
  - The Real panel on disk (`dl/asr_paris`, where the hosts read Rolling Stone quotes) has no "potty", "sailor", "mouth" or "cuss": that quote isn't read there.
  - It backs her story, but it's print only.
  - The only YouTube video tied to it is Hollyscoop `biluH3TNLgI` (24 Jan 2017, 2:15, 75,599 views): a narrated gossip recap whose title names a self-harm topic. **Out** (Paris is not shown speaking; rule 3).
- **Press pickup (unverified, Codex):** EURweb, "Paris Jackson says Michael Jackson taught her to swear", embeds an X post dated 1 Sep 2026.

**More Instagram** (`work/IG-LOG.md` rows 35-41):
- "michael jackson never cursed" and "michael jackson swear": no results.
- "paris jackson lantern" turned up `DcweX6TgeOc` (mjhistoryoficial, Portuguese): "for those who still thought Michael Jackson didn't swear…", **1,755 likes**, 55.9 s.
- `DcvsTmAzJCR` (likes hidden, 10 comments).
- So the strongest Instagram telling is still `DcxAGqtIEwB` at 181k likes.

**Round 2 (Corey Feldman lead, closed)**
- **CNN `u-rtftB-7qs` fully read.** Two paced HLS pulls (232+234, 1280×720): 0:00-2:00 and 1:58-2:47. WhisperX: `dl/feldman_asr*/`.
  - **No "never cursed" line anywhere in the clip.**
  - Its MJ answer (1:02-1:20) includes "I would talk about the abuse that I endured at school… the abuse with my parents". That fails the hub's condition (a) anyway.
  - The ticker runs Sandusky abuse headlines, which fails (b) unless cropped.
  - The picture is clean 720p broadcast, a little soft (face crops 47-148 on the Laplacian measure).
- **The "never cursed" quote is from a separate ABC News interview** framed on his doubts about MJ.
  - A browser search (Y6) shows every Feldman/MJ upload framed on the allegations.
  - **Under the hub's ruling, Feldman is out.**

**Round 3 (browser YouTube, `work/IG-LOG.md` Y1-Y7, no bot page)**
- **No sibling, collaborator or Prince line on swearing was found**, nor Paris telling it elsewhere. Call Her Daddy (on disk) has a strict-rules line (no TV unless studied "with the sound off", 534 s), but not swearing: it's the fallback in ▶ Status.
- extratv `mvUM-SbolrM` (407,769 views, "Strict Rules… at Neverland") is a Call Her Daddy package. It was later pulled (0:00-2:00) and machine-read: it plays the same no-TV line at 40.5-48.0 s (`VERDICT-R2.md` § 5).
- **Outside proof for THIS moment on YouTube** (unmeasured note; under the 500K winner line):
  - `vUaJSVA6Faw`, "Paris Jackson does a candid impression of her dad" (Mathias Werner, 1 Sep 2026), **407,289 views**, 8,410 likes (`api/v_r2_paris_tellings.json`).
  - Pulled and machine-read (`dl/proof_asr/`): it's this exact moment, 16.3 s, from "Dad gets spooked" to "sh\*t, I f\*\*\*ed myself up". It has burned-in captions and a title card: "Her imitation of Michael was not what I was expecting!!".
  - So a 16 s telling with no spoken setup carried it.
  - Smaller tellings: `u8gVtBeXOp4` 28,495; `UuclAp30hRg` 4,264; others under 2K.
- **Topic proof** (Michael and swearing; unmeasured notes): `6PEhHjKjVcI` "Mike saying bad words…" (20 Sep 2026) **825,219 views**; `RWvVknFT-rU` 339,504 (a slur: off-limits); `L8Ic0_9Xpaw` 217,478 (its caption leans on the allegations: off-limits); `3Au-QPqwR4g` 177,568; `aW3y2ULQtAQ` 117,442 (`api/v_r2_cursing_shorts.json`).

- **Michael's own words: none in HD.**
  - `6PEhHjKjVcI` (825K) was pulled and looked at (`dl/proof/6PE_sheet.jpg`; WhisperX found no speech under the music). It's built from:
    - song lines ("Scream", "This Time Around");
    - a 2002 press-event clip;
    - a 1980s SD clip.
  - No HD footage of Michael speaking a swear word turned up, and a song lyric can't carry a spoken line (rule 3, music rights).

## Notes (unmeasured, never added to p)
- **Comments on the original** (free `commentThreads`, top 100 by relevance, `api/cm_zl_relevance.json`):
  - "The story about him falling and the lantern flying has me cackling" is **#2 of 100, at 655 likes**. Only #1 (816) is higher, and that one is about critical fans.
  - Two more comments name the story ("That story of Michael cursing is hilarious", 15 likes).
- **Instagram:** `DcxAGqtIEwB` (mostlyhumour, 2 Sep 2026), a 23 s telling, **181k likes**, 628 comments, 3,965 / 14.1k shares (`work/IG-LOG.md` row 34). `DcwHfregoPv` has 27.8k likes (round 2).
