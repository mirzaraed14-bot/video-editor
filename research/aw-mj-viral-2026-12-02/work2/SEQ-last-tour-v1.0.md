# "Michael Jackson's LAST Tour 💔": sequence v1.0 (3 Dec 2026), Affan's version

**Affan, 3 Dec (after v0.3):**
> "this has potential But make sure that you do all your research possible before you build out the raw sequence I like this umm the
> 6th bit can just be a news anchor announcing that Michael Jackson has died and us just ending it there the 5th I'm assuming you will
> do the This is a tour where he showed up in front of the public for for the last time but people didn't know it yet with the red
> background and everything"

**v1.0 = his six beats, in the order he saw, with his two changes:**
- Beat 5 = the O2 press conference (red curtain, "KING OF POP" lectern).
- Beat 6 = a news anchor announcing the death. The Short ends there.
- The "18 days" card is gone.

v0.3 is kept at `work2/SEQ-last-tour-v0.3.md`. Everything else is a named runner-up (§ Variants), never the lead.

**Status of every beat (3 Dec, 09:40): every beat is ON DISK.**
- The hub cleared YouTube on 3 Dec.
- Two pulls were needed: Katherine `yL39PTF-xmk` 0:08-1:32, and the anchor `uZnAGx457O8` 4:00-6:00 + 6:00-8:00.
- Each pull was paced and probed, with no block signs.

**Silence rule:** nothing has been heard. Lines come from transcripts (medium.en, with small.en and base.en where noted) and are
cut by ear at the build.

## The story (one arc)
1. He admits on camera that touring is hell, then deadpans "I love to tour".
2. Paris, at 14, remembers him telling the kids he was going on his last tour, and that they'd get to watch him from the audience.
3. His mother: it was only 10 shows; he told her "Mother, I don't want to do 50 shows."
4. London, 5 March 2009, the red curtain: "This is really the final curtain call … see you again."
5. A news anchor: Michael Jackson has died. End.

It's a contrast, never a cause: no caption, label or title says the tour killed him or that he did it for the kids.

## V-1, the cut (~46 s)
Sources:
- PHM = `E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4` (1440x1080 25p)
- CAI0 = `projects/mj-the-dad-he-never-had/sources/CAI0wqlsL3Q/CAI0wqlsL3Q.mp4` (Paris 2012 Part 2, 854x480)
- KAT = `projects/katherine-never-got-over-him/win/KAT_0_833.wav` (audio of YouTube `yL39PTF-xmk`)
- O2 = `projects/mj-showed-his-mother/src/BScf_tZsiaw.mp4` (3840x2160 23.976, a 4K upscale of the This Is It film footage)

| # | speaker (label) | line (transcript, NOT heard) | source + times | status |
|---|---|---|---|---|
| 1 HOOK | Michael | "I don't like it, I know, but I go through **HELL**. I go through hell. Okay, I'll make it positive for you." HELL in red; claim only, no label from 0 to 3 s | PHM 298.92 → 308.66 (Michael seated) | ON DISK, −16.6 LUFS |
| 2 | Michael | "You know the truth… I love to tour." + the laugh, hand over his face. Hard cut on the laugh (~2 s of it), no sting | PHM 308.66 → ~317.5. ASR times are coarse ("love" 310.68–314.98 smears into laughter), so cut by ear. Never past ~323.9: the next words are "no, no, no, but seriously … it's the fans" | ON DISK |
| 3 | PARIS · HIS DAUGHTER, 2012 | "He finally told us, he's like, okay, so I'm going on my **last tour**, and like we were really excited for him." | CAI0 497.40 → 502.34 (cut before "because … London") | ON DISK, −23.9 LUFS |
| 4 | Paris | "He told us that we were going to sometimes be able to go into the audience and actually watch [him/it] perform." | CAI0 560.52 → 566.28 (ends on "perform"; "him" vs "it" by ear). A white flash starts at **567.27**: the picture never passes 567.23 | ON DISK, −26.9 LUFS |
| 4b | KATHERINE · HIS MOTHER | "…it was only 10 shows that he had told them that he would do … He said, '**Mother, I don't want to do 50 shows.**'" | KAT 32.92 → 36.42 + 48.04 → 49.60 (~5.1 s; the join is by ear) = **pull 24.95 → 28.45 + 40.07 → 41.63** | **PULLED 3 Dec** (`pulls/yL39PTF-xmk/kat_0008-0132.mkv`, 1080p 29.97, AAC stereo; −18.3 / −22.2 LUFS per span). See § Beat 4b picture |
| 5 | Michael, London, 5 Mar 2009 | "This is it." … "I'll be performing the songs my fans want to hear. This is really the final curtain call." … "And see you again." | O2 18.44 → 19.74 · 34.48 → 44.62 · 46.72 → 48.70, ending on the wide arms-up shot (49–51 s) | ON DISK |
| 6 END | FOX NEWS, 25 JUNE 2009 (Shepard Smith on camera) | "…**Michael Jackson has died** in Los Angeles this afternoon." The Short ends on "afternoon": no card, no music | `pulls/uZnAGx457O8/detail_0600-0800.mkv` **115.82 → 119.08** (tight). Long version from 112.10: "the Los Angeles Times and the Associated Press are now reporting Michael Jackson has died in Los Angeles this afternoon" (~7 s). Never past 119.08 ("Fox News cannot…") | **PULLED 3 Dec**, −18.6 LUFS. See § Beat 6 |

**Length:** 9.7 + ~8.8 + 4.9 + 5.8 + 5.1 + about 8 for beat 5 (trimmed by ear) + 3.3 for beat 6 ≈ **46 s**. To reach the cold read's 38-44: beat 2 to the laugh only (~5 s) and beat 5 to ~7 s.

### Beat 5 notes (from the file, 3 Dec)
- **Words:** all three models (medium.en, small.en, base.en) hear the closing words as "**and see you again**" (see p 0.88 · 0.40 · 0.87), not
  "see you in July". This 52 s file is a montage, not the full speech, so the July line may simply be cut.
  - "See you again" into "Michael Jackson has died" is the stronger irony.
  - Confirm by ear. The full-speech fallback is `1XPyoq9s-kA` (9.2M, SD): NEEDS PULL.
- **Picture:** the red curtain and the "KING OF POP" lectern, as he described (`proof/o2press_bscf_every2s.jpg`, `proof/o2press_16-52_1s.jpg`).
  - The montage cuts to the crowd under his voice.
  - **~41 s is a crowd shot with a small child in a red shirt:** cover 40.6–41.9 with an adult crowd shot (45–46 s) or the stage wide (22–23 s), keeping his audio.
- **Audio:** a crowd bed sits under his voice at about the same level (gaps −24 to −26 dB RMS against −23.6 during speech).
  - It looks like crowd, not music: spectral flatness 0.33–0.40 and no tonal peaks. Confirm by ear.
- **Smoothness:** Affan called this exact file "jittery" twice on 8 Nov (`projects/mj-showed-his-mother/RUN.md`). That job ended on a still,
  which can't work here because he speaks.
  - Build plan: his Topaz route, Iris, then Chronos 23.976 → 60 fps, on the trimmed spans only.
  - Check lip sync after the interpolation.
- **"Last public appearance":** that's how he described it, and retrospective coverage uses it (Smooth Radio, MJWorld "last official public
  appearance"). He was still seen in public afterwards, so **no label claims it**. The picture does the work.

### Beat 6 (the anchor), 3 Dec
- **The test (advisor):**
  - a flat "has died" sentence, not "TMZ is reporting";
  - complete to its last word;
  - no drug words;
  - the broadcaster's own picture, not another channel's graphics.
- **On disk, rejected:**
  - TMZ doc: the anchors cite TMZ, and every frame carries a "TMZ STUDIOS" bug.
  - Jermaine's UCLA statement: two copies, a 20/20 copy with a churchoflatoya watermark and the TMZ copy with its bug. It's not an anchor anyway (Affan asked for one).
  - Memorial (0-900 s): no death sentence.
- **Pulled (hub-cleared `uZnAGx457O8`, "the detail.", "The Death of Michael Jackson | NEWS COMPILATION", 909K):**
  - 4:00-6:00 → `detail_0400-0600.mkv`. Every anchor is still on "unconfirmed reports … the TMZ website" (NZ One News at 78.96). Rejected.
  - 6:00-8:00 → `detail_0600-0800.mkv`: 1920x1080 29.97 (an SD 4:3 broadcast pillarboxed), AAC stereo. Transcript `work2/asr/detail_0600.txt` + `.words.json` (GPU medium.en). Frames `proof/detail_0600-0800_every4s.jpg`, `proof/detail_0746-0800_1s.jpg`, full size `scratch_kat/fox_1175.png`.
    - **USE: Fox News, Shepard Smith on camera from ~113 s**, reading: "Breaking news now on Fox News Channel, the Los Angeles Times and the Associated Press are now reporting Michael Jackson has died in Los Angeles this afternoon." Words: "Michael" 115.82, "died" 117.34-117.68, "afternoon" 118.76-119.08, then "Fox News cannot" (cut before it).
    - **His lower third still says "LA TIMES: MICHAEL JACKSON IN A COMA"** (rows ~770-960): **crop above row 760**. The broadcast picture is x 246-1682 (cropdetect). "The detail." mark is at x ~1770-1890, outside it. Face at x 740-1100, y 90-560. Soft SD, so run Iris; it reads as archival TV, which is the point.
    - He looks down at his paper on "has died" (117-119 s): a real breaking-news read.
    - Rejected in the same section: MSNBC "Los Angeles Times is reporting that Michael Jackson has died" (95.00-99.42, a dramatic "I'm gonna cut you off" before it), because it's a voice over an aerial whose lower third says "coma". Also MSNBC "Los Angeles Times saying Michael Jackson has died, 50 years old" (99.96-103.82), off camera.
- **Still asked of the hub:** CNN's own `QdvWhOjV-H8` (2:17, 2,098,051 views, "to the time he's confirmed dead"). It's the broadcaster's own upload, so it's cleaner against the checklist's "not a re-cut of another channel's edit". Not needed: Fox passes as is.
- The compilation is a 20-min long-form (909K), not a Short, and the crop keeps only the original Fox broadcast, so there's no "seen it" from a competitor Short.

### Beat 4b picture (Katherine)
- **The telling we use:** her studio interview, `yL39PTF-xmk` (MJ Classified, 1080p, 833 s).
  - The raw was pruned after "Katherine Never Got Over Him", which used only 249–252 and 509–514 of it.
  - **PULLED 3 Dec, 0:08–1:32** → `pulls/yL39PTF-xmk/kat_0008-0132.mkv` (1920x1080 29.97 H.264, AAC 44.1k stereo, start_time 0/0.011, 84.06 s).
    - Offset by cross-correlation with `KAT_0_833.wav`: **pull t = KAT t − 7.974 s** (peak/mean 557).
    - Frames 22–43 s (`proof/kat_pull_22-43_1s.jpg`, full size `scratch_kat/kat_full_2495.png`): her studio shot in pink, no channel bug, no one else in frame. Soft (an SD upscale), usable.
    - Face at x 900–1550, y 60–620. The burned subtitle box is x 385–1540, rows ~790–940, so frame above row 784 (that job did).
    - Her burned subtitles confirm the words: "And it was only ten shows that he had told them that he would do" … "He told me. He said, 'Mother I don't want to do 50 shows'".
    - **Her very next line** is "But he was proud to see that they had sold out so fast." We end on the quote. That's a fair cut (a new sentence), but never caption her as unhappy or the tour as forced.
- **Other tellings checked, 3 Dec (transcripts in `work2/asr/`):**

  | source | what it has | verdict |
  |---|---|---|
  | 2011 post-verdict interview, `E:\…\Lonely\Katherine Jackson Finally Speaks Out…` (1080p) | "50 concerts … it's greed … I just can't see Michael doing those many concerts" | inside a Murray / "high on something" frame, with no quote from Michael: rejected |
  | Piers Morgan 2012 Part 1 (720p) and the conrad-murray job's KATPM transcripts | no shows telling | rejected |
  | 2010 Part 1 (360p) | no shows telling; the drug word "Propofol" at 1150 s | rejected |

  The 60 Minutes Australia interview (2013, 1080p) is listed under § Beat 6 scan.
- **No-pull fallback (needs nothing):** her audio over the O2 arrival and stage-wide shots (O2 0–17 s and 22–23 s), labelled
  "KATHERINE · HIS MOTHER".
  - She is describing that very announcement, so the picture matches her words.
  - Precedent: "The Dad He Never Had" ran Paris audio-only over Michael's picture.
- **Alternative line (B), same file, 138.82 → 149.20, ~9 s:** "He said, now it's up to 50 shows, Mother. … I said, are you going to do them? He
  said, I can't do those 50 shows. I only committed on 10."
  - It is a vivid exchange, but longer, and it says "50" three times. Kept as the build's swap if (A) doesn't land by ear.
- **Never** caption or card the numbers as fact (10, 40, 50): they stay in her voice.

### Beats 3-4 picture (Paris, 2012)
- CAI0 is 854x480 with a **JACKSONOLOGY bug** at the bottom right (x 660-835, y 435-465). There are no burned subtitles at 500 s.
- **Sharpness test, 3 Dec (PITCH-CHECKLIST § 2), against the softest approved footage (the Prince ABC panel, `Why Michael Jackson's Son Had To Step Outside`, 25 s):**
  - Plain Lanczos is clearly below Prince, both full-bleed 9:16 (242x430, 4.46×) and a 4:5 window (`proof/paris_sharpness_vs_prince.jpg`).
  - **His Iris recipe on a 2 s test** (`workflows/topaz-iris.py --out-scale 2 --no-stab --no-fi`, 4:5 crop 344x430 at x 403, y 0, so above the bug) **≈ Prince: PASS** (`proof/paris_sharpness_iris_vs_prince.jpg`, full frame `scratch_kat/iris_full.png`).
  - No Topaz watermark (the token is live).
  - **Build:** a 4:5 window (1080x1350), not a full-bleed crop. Full-bleed was not Iris-tested.
- Paris was 14 in 2012: on screen is OK (Affan, 29 Nov). No other child is in frame at 497-503 or 560-567.

## Evidence for the gates (3 Dec)
- **The judgment is already in the comments** on the 14.9M "I love to tour" Short (`api/cx_-H8DW6-NNjw.json`, top 100 by relevance):
  - "The genuine look of 'I'm being forced to say this' is so real." (53,482 likes)
  - "The body never lies. The way his head shakes 'no' when he says he loves to tour 😢" (10,672)
  - **Our join, typed by a viewer:** "This makes the final 'this is it' tour even sadder upon reflection 😢" (478)
  - **The cause comments we must not echo:** "He wasn't lying about going through hell while touring. The last one literally killed him." (802) and "It was the pain of preparing for a tour that killed him." (142)
    The comments will say it. The Short never does, in any caption, label or title.
  - **Build note from the comments:** stay on his face through "I love to tour": the head shake is the bit people quote.
- **G4 freshness: our join is not a Short.** Search e06 ("michael jackson last tour this is it i love to tour", short) returned no Short that joins the two bits.
  - The nearest are a death-day sad edit, "The Day We Lost The King Of Pop💔" (`iQ8FrtVLNCE`, 11,579,354, May 2026), and "Michael Jackson's Final Rehearsal… Just 12 Hours Before He Died💔" (`KXTmkRRv8Po`, 2,801,770).
  - Both prove that the day-he-died ending lands. Neither uses his "I love to tour" or Paris.
  - 23 of 25 searches used.

## Variants compared (the gate's item 3)

| | lead (his) | runner-up | why the lead wins |
|---|---|---|---|
| **Hook** | PHM "I go through **HELL**" (the 14.9M bit) | Paris "I'm going on my **last tour**" first (a child's voice in the first 3 s: the teardown's 5-of-7 cell) | His pick. The proven bit lands its claim inside 3 s; Paris first would spend the turn before the setup. |
| **Order** | Paris → Katherine → O2 → anchor | in date order: Paris → **O2** → Katherine → anchor (the press conference came first, on 5 Mar; the 50 came later) | In date order, "Mother, I don't want to do 50 shows" lands straight before "has died", which reads as the tour killed him (forbidden). His own "see you again" is the better last voice. Katherine's line opens on "when Michael went to England to announce…", so the cut to London plays as her memory. |
| **Ending** | the news anchor (his ask) | Katherine (KAT 191.68 → 232.90): the children "got dressed to go down to see it … 'Grandma, we can't watch it' … they haven't seen it to this day" | His ask. The runner-up is a wound in the family's voice and pays off Paris's "watch him perform", but it runs after the death (~15 s) and is said years later (c. 2011). Kept for a follow-up Short. |
| **Beat 4b line** | (A) "only 10 shows … Mother, I don't want to do 50 shows" (~5 s) | (B) the phone exchange "now it's up to 50 … I only committed on 10" (~9 s) | Shorter, and he saw (A) and liked it. |

## Pull list (final, 3 Dec)
- **Done:** `yL39PTF-xmk` 0:08-1:32 (beat 4b), and `uZnAGx457O8` 4:00-6:00 (rejected) + 6:00-8:00 (beat 6).
- **Needed for V-1: nothing.**
- Optional only:
  - CNN `QdvWhOjV-H8` 0:17-2:17, as the broadcaster's own anchor, if the hub clears it and Fox doesn't land by ear.
  - `yL39PTF-xmk` 2:14-4:05: Katherine's line (B) and the runner-up ending, only if (A) fails by ear.
  - `1XPyoq9s-kA` (the full O2 speech), only if "see you again" turns out to be a montage join by ear.

## IG proof per beat (3 Dec, `work2/IG-TOUR.md`: Sonnet helper, 36 paced loads, no block; the line is 65K+ likes)
| beat | best IG proof | over the line? |
|---|---|---|
| 1-2 PHM "I love to tour" | `DWHkI4cDykE` 3.4m views / 314.3K likes (`IG-VIRAL.md`) | ✅ |
| 3-4 Paris "last tour" | none found ("paris jackson last tour" = no results) | ⚠️ unproven |
| 4b Katherine 10 → 50 shows | `DZu3LyLyAo9` (michaeljackson_ar) 20.7K likes / 2.2K shares: her claim retold in a caption, not her quote | ⚠️ under |
| 5 O2 "final curtain call" | `Dau4_s7IOL3` 430K / 72.1K likes; `DaB4m4ONGxm` 14.2K (the press conference plus 10 → 50 plus the death in one caption) | ✅ |
| 6 the death moment | `DaANsF7xDY9` "Someone's biggest heartbreak" 250.5K likes / 41.2K shares; `DZ_0c7FSqVw` 110.7K likes (opens on a news anchor, "17 years ago today"); `DXQV7OwAD1Q` 6.8m / 716.8K (known) | ✅ for the moment. No clean single-anchor reel exists on IG |
| the whole arc | `DMy3JwZMvxG` 58.2K likes: the last rehearsal plus "10 became 50" in the caption. **No reel tells our arc** | just under; the arc itself is fresh |

- Reading: the ends of the Short are proven (his joke, the O2, the death moment). The middle (Paris, Katherine) is new and unproven: that's the first-telling bet the teardown favours (first telling plus a child's own voice, 5 of 7), and it is also the biggest risk named in the prediction.
- A sad-death framing in general earns big numbers on IG (`DU6oKNACfhu` 654.1K likes, accusation-related, NOT our beat; noted only as a ceiling).

## Gate statement (PITCH-CHECKLIST § 0, 3 Dec)
| Gate | Result | Evidence |
|---|---|---|
| **IG first filter** | ✅ beats 1, 5 and the death moment · ⚠️ Paris and Katherine unproven on IG (§ IG proof) | PHM "I love to tour": IG `DWHkI4cDykE` 3.4m views / 314.3K likes. O2 "This is it … final curtain call": IG `Dau4_s7IOL3` 430K / 72.1K likes (over the 65K line). Death and sleep: IG `DXQV7OwAD1Q` 6.8m / 716.8K likes (context only, no line used) (`work2/IG-VIRAL.md`) |
| G1 Quotable image | ✅ | "I go through **hell**" · "I'm going on my **last tour**" · "Mother, I don't want to do **50 shows**" · "This is really the **final curtain call** … see you again" · "Michael Jackson **has died**" (all from transcripts) |
| G2 What's on screen | ✅ | Every speaker on camera, plus the red-curtain O2 stage and the Fox desk (the thing itself), not narrated |
| G3 Tone | ✅ with one risk | His laugh is real, not chat-show. The risk is the laugh-to-death turn reading as cheap (§ prediction). Hard cuts, no stings |
| G4 Freshness | ✅ | Our join is not a Short (search e06 + 22 earlier). The bits themselves are proof: 14.9M (`-H8DW6-NNjw`), 9.2M (`1XPyoq9s-kA`), 1.04M (`A1PYFepVrxQ`). No AW touring or This Is It Short in 294 uploads |
| G5 Facts | ✅ | The PHM, CAI0, KAT, O2 and Fox words are all from transcripts with word times. "18 days" was dropped with the card. Katherine's numbers stay in her voice only. "Last public appearance" is not claimed. LA Times/AP confirmed the death on 25 Jun 2009 (the Fox read itself). By ear: at the build |
| Judgment | ✅ shown in comments | "The genuine look of 'I'm being forced to say this' is so real." (53,482 likes, `api/cx_-H8DW6-NNjw.json`). Reversed by people in their own voices: Paris's "last tour", his mother's "Mother, I don't want to do 50 shows" |
| Shape | ✅ one arc | Setup: he jokes that touring is hell → turn: his last tour (daughter, mother, his own "final curtain call … see you again") → ending: the wound, the anchor's "has died". The join is in their own words (Paris "last tour", Katherine "50 shows", Michael "final curtain call"). A viewer typed the same join: "This makes the final 'this is it' tour even sadder upon reflection" (478) |
| Source quality | ✅ | PHM 1440x1080. Paris 480p **passes with Iris** in a 4:5 window (`proof/paris_sharpness_iris_vs_prince.jpg`). Katherine 1080p (soft), crop above the subtitle bar. O2 4K upscale (jitter: Chronos). Fox SD, crop above the "coma" lower third. LUFS: −16.6 / −23.9 / −26.9 / −18.3 and −22.2 / O2 crowd bed / −18.6. No music under any voice (O2's bed reads as crowd). No minors except Paris at 14 (OK); the O2 child at 40.6-41.9 s gets covered |
| Proof | see IG row + G4 | YT: 14.9M, 9.2M, 1.04M on the bits; death-day edit 11.6M (`iQ8FrtVLNCE`) |
| His rules | ✅ | No drug words in any line used. No music bed. Two subscribe prompts, no end screen. Labels low. Captions under the lips. Title ≤ 5 words. Hook = claim only, HELL coloured. Paris at 14 OK (29 Nov). "I go through hell. I go through hell." is one breath, not a retake, so it stays whole |
| **Why it's interesting enough** | | He joked on camera that touring was hell; then his daughter, his mother and his own farewell tell you about the last tour, and the news tells you how it ended. |

## Title (≤ 5 words, blunt, 21-40 chars)
- **Lead: "Michael Jackson's LAST Tour 💔"** (4 words, 27 chars). It's the title he saw on 3 Dec, and it's true and plain.
- Alternative (the cold read's pick): "His LAST Tour Never Happened 💔" (5 words, 28 chars). It's also true (the O2 shows never opened). It promises the ending, which the anchor delivers.
- Never: "HATED" (his next line is "I love my fans") and nothing that says the tour killed him.

## Build notes (for the hub; nothing here has been heard)
- **Ears first:** every line above is from transcripts. Cut each join by ear, and check beat 2's "him/it" and beat 5's "see you again".
- **Picture per beat:**
  - PHM 1440x1080 25p, face-led.
  - Paris: a 4:5 window plus Iris (§ Beats 3-4).
  - Katherine: frame above row 784 (burned subtitles), Iris.
  - O2: a 4K upscale, so Iris is not needed; Chronos to 60 for the jitter he named, and cover the child shot at 40.6-41.9 s.
  - Anchor: crop inside the 4:3 broadcast picture (§ Beat 6).
- **Labels (low, ~y1260):** PARIS · HIS DAUGHTER, 2012 · KATHERINE · HIS MOTHER · LONDON, MARCH 2009. No label in the hook (0-3 s). **No caption, label or title says the tour killed him, that he did it for the kids, or "last public appearance".**
- **Captions:** his standing caption rules, from frame 1. HELL is coloured in the hook. Never caption Katherine's numbers as fact.
- **Sound:** no music bed (AW rule), no sting into Paris or into the anchor. Two subtle subscribe prompts, no end screen. The Short ends on the anchor's last word: no card, no tail.
- **Drug words:** none in any line used. The anchor line must also have none (§ Beat 6).

## Locked prediction (3 Dec, before the build; lock again with his cut)
- **Centre 120K. Range 30K-700K. P(≥500K) ≈ 10 %.** Base rate since 25 Oct: 2 of 17 at 500K+, median 108K (`WINNERS.md` § 2).
- **For:**
  - first telling (no touring or This Is It Short in AW's 294 uploads);
  - his child's own voice plus his mother's wound line ("Mother, I don't want to do 50 shows");
  - a proven 14.9M bit whose comments already hold the judgment (53K likes on "forced to say this") and our very join (478);
  - an ending type proven at 11.6M (the death-day edit).
- **Against:**
  - the first ~10 s is a 14.9M clip, so there's a seen-it risk;
  - Paris's lines are warm, not a wound (the wound is Katherine's ~5 s);
  - the joke-to-death turn can read as using his death for a punchline;
  - n is tiny, so this is a hypothesis.
- **Biggest failure:** "I've seen this" swipes in the first 3 s, before Paris arrives (~15 s). Fix in the build: open straight on "I go through **HELL**", and keep beats 1-2 at or under 15 s together.
- **5K pre-mortem:** it reads as a re-post of the joke Short. The laugh into "has died" feels cheap. The anchor clip looks like old TV with a stranger's face, and viewers swipe before the punch.
- **5M pre-mortem:** the head-shake "I love to tour" carries the "he was forced" feeling the comments already hold. Paris's "last tour", his mother's "50 shows" and his own "see you again" make it one story. The anchor's flat sentence lands as the cut to black, and people share it as "this makes This Is It so much sadder".

## Reuse check (EDLs, not titles, 3 Dec)
- PHM 298–318 is used by no job: the Katherine Short used the Copenhagen story; "skin-son-tyson" used 4265 s.
- CAI0 496–567 is used by no job: "The Dad He Never Had" used only 261–272, audio only.
- KAT 22–50 is used by no job: the Katherine Short used 249–252 and 509–514.
- **O2 `BScf_tZsiaw`:** "What Michael Jackson Showed His Mother" used 18.64–22.02 as a silent 4 s overlay (the "wig" line). v3 replaced it with a
  Higgsfield still. It was never used with its sound.
- No This Is It or touring Short appears by title in AW's 294 uploads (`api/uploads.json`).
- Still open: pre-August Shorts can't be checked from files. **Affan: have you used the "I love to tour" clip before?**
