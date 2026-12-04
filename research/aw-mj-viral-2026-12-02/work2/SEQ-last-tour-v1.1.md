# "Michael Jackson's LAST Tour 💔": sequence v1.1 (3 Dec 2026), Affan's version

**Affan, 3 Dec (after v0.3):**
> "this has potential But make sure that you do all your research possible before you build out the raw sequence I like this umm the
> 6th bit can just be a news anchor announcing that Michael Jackson has died and us just ending it there the 5th I'm assuming you will
> do the This is a tour where he showed up in front of the public for for the last time but people didn't know it yet with the red
> background and everything"

**v1.1 = his six beats, in the order he saw, with his two changes:**
- Beat 5 = the O2 press conference (red curtain, "KING OF POP" lectern).
- Beat 6 = a news anchor announcing the death. The Short ends there.
- The "18 days" card is gone.

Earlier versions: `work2/SEQ-last-tour-v0.3.md`, `work2/SEQ-last-tour-v1.0.md`. v1.1 applies the Sonnet cold read `work2/COLDREAD-tour-v1.md`
(SEND AFTER FIXES, 10 fixes, each one checked against the word files) and swaps the anchor to CNN's own upload.

**Status (3 Dec, ~09:55): every beat is ON DISK.** The hub cleared YouTube on 3 Dec. All pulls were paced through `pace.sh`, one stream at a time, each 2 min or less, with no block signs:
- Katherine `yL39PTF-xmk` 0:08-1:32 and 3:00-4:05.
- The compilation `uZnAGx457O8` 4:00-6:00 and 6:00-8:00. The 6:00-8:00 guess was pulled at 09:27, before the hub's "no more guessed sections" message reached me.
- CNN `QdvWhOjV-H8` 0:17-2:17 (hub-cleared).

**Silence rule:** nothing has been heard. Lines come from transcripts (medium.en, with small.en and base.en where noted) and are
cut by ear at the build.

## The story (one arc)
1. He admits on camera that touring is hell, then deadpans "I love to tour".
2. Paris, at 14, remembers him telling the kids he was going on his last tour, and that they'd get to watch him from the audience.
3. His mother: it was only 10 shows; he told her "Mother, I don't want to do 50 shows."
4. London, 5 March 2009, the red curtain: "This is really the final curtain call … see you again."
5. CNN: "CNN can now confirm from the LA coroner that Michael Jackson is dead." End.

It's a contrast, never a cause: no caption, label or title says the tour killed him or that he did it for the kids.

## V-1, the cut (≈ 47 s; the house range is 10-55 s, "story-driven", `presets/youtube-shorts/abundance-wisdom/style-spec.md`)
Sources:
- PHM = `E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4` (1440x1080 25p)
- CAI0 = `projects/mj-the-dad-he-never-had/sources/CAI0wqlsL3Q/CAI0wqlsL3Q.mp4` (Paris 2012 Part 2, 854x480)
- KAT = `pulls/yL39PTF-xmk/kat_0008-0132.mkv` (pull t = KAT t − 7.974 s; KAT times from `projects/katherine-never-got-over-him/win/KAT_0_833.wav`)
- O2 = `projects/mj-showed-his-mother/src/BScf_tZsiaw.mp4` (3840x2160 23.976, a 4K upscale of the This Is It film footage)
- CNN = `pulls/QdvWhOjV-H8/cnn_0017-0217.mkv` (640x360 29.97, AAC stereo; times are pull times)

| # | speaker (label) | line (transcript, NOT heard) | source + times (word edges from words.json) | length | status |
|---|---|---|---|---|---|
| 1 HOOK | Michael | "I don't like it, I know, but I go through **HELL**. I go through hell. Okay, I'll make it positive for you." HELL in red; claim only, no label from 0 to 3 s | PHM 298.92 → 308.66 (Michael seated). **Edge:** the producer's "can we just do it again without the negative thing … you don't like the tour, just" ends at 298.92, exactly where Michael starts; cut by ear, and check whether "I know" is his or the producer's | 9.74 | ON DISK, −16.6 LUFS |
| 2 | Michael | "You know the truth… I love to tour." + about 1 s of the laugh, hand over his face. Stay on his face (the head shake is the bit people quote). Hard cut, no sting | PHM 308.66 → ~316.5. "tour" ends 315.48, then the ASR smears laughter into "no" until 323.90, where "no, no, but seriously… there is a good part of touring" begins (330.10-333.26). **Never past 323.90** | ~7.8 | ON DISK |
| 3 | PARIS · HIS DAUGHTER, 2012 | "He finally told us, he's like, okay, so I'm going on my **last tour**, and like we were really excited for him." | CAI0 497.40 → 502.34. In = "he" of her own restart (after "Then he just told me", 496.44-497.40); out = end of "him", before "because" (502.34) | 4.94 | ON DISK, −23.9 LUFS |
| 4 | Paris | "He told us that we were going to sometimes be able to go into the audience and actually watch [it/him] perform." | CAI0 560.52 → 566.28. In = "he" (after "Yeah, we were all excited and"); out = end of "perform." medium.en hears "it"; check by ear. A white flash starts at **567.27**: the picture never passes 567.23 | 5.76 | ON DISK, −26.9 LUFS |
| 4b | KATHERINE · HIS MOTHER (held across both spans) | "[And] it was only ten shows that he had told them that he would do … He said, 'Mother, I don't want to do 50 shows.'" | KAT 32.92 → 36.68 + 48.04 → 49.60 = **pull 24.95 → 28.71 + 40.07 → 41.63**. "do" runs 36.42-36.68: v1.0's 36.42 clipped it. "shows." ends 49.58. "And" is smeared at 31.26-32.92, so cut by ear | 5.32 | ON DISK (1080p, −18.3 / −22.2 LUFS) |
| 5 | LONDON, MARCH 2009 | "This is it." … "This is really the final curtain call." … "Thanks, and see you again." | O2 18.44 → 20.22 · 40.60 → 45.42 · 46.72 → 48.70 (each a whole sentence; v1.0's out-point of 44.62 cut "call", which runs 44.62-45.42). Hold the wide arms-up picture under the last words (49-51 s is picture only) | 8.58 | ON DISK |
| 6 END | CNN · 25 JUNE 2009 | "CNN can now confirm from the LA coroner that **Michael Jackson is dead**." The Short ends on "dead": no card, no music, no tail | CNN 113.84 → 118.88 ("CNN" 113.84, "dead." 118.46-118.88; the file ends at 119.56) | 5.04 | ON DISK, −17.4 LUFS |

**Length:** 9.74 + 7.84 + 4.94 + 5.76 + 5.32 + 8.58 + 5.04 = **47.22 s**. Paris arrives at 17.58 s.
- The optional "I'll be performing the songs my fans want to hear" (O2 34.48-39.10) would add 4.62 s, for 51.84 s.
- "I have to stop you for a second, AJ." before the CNN line (from 111.86) would add 1.98 s.
- Each choice is by ear.

### Beat 5 notes (from the file, 3 Dec)
- **Words:** all three models (medium.en, small.en, base.en) hear the closing words as "**and see you again**" (see p 0.88 · 0.40 · 0.87), not
  "see you in July". This 52 s file is a montage, not the full speech, so the July line may simply be cut. medium.en also hears "Thanks" (46.72-47.10) before "and".
  - "See you again" into "Michael Jackson is dead" is the stronger irony.
  - **Captions follow the final-mix words**, whatever the ear hears ("again" or "July").
  - The full-speech fallback is `1XPyoq9s-kA` (9.2M, SD): only if "see you again" turns out to be a montage join.
- **"I'll be performing the songs my fans want to hear" (34.48-39.10)** is followed by a 1.5 s gap before "this is really…" (40.60). That may be a montage cut, so "This is really the final curtain call." stands as its own sentence. Check by ear.
- **Picture:** the red curtain and the "KING OF POP" lectern, as he described (`proof/o2press_bscf_every2s.jpg`, `proof/o2press_16-52_1s.jpg`).
  - The montage cuts to the crowd under his voice.
  - **~41 s is a crowd shot with a small child in a red shirt:** cover 40.6–41.9 with an adult crowd shot (45–46 s) or the stage wide (22–23 s), keeping his audio.
- **Audio:** a crowd bed sits under his voice, 0.4-2.4 dB under the speech (gaps −24 to −26 dB RMS against −23.6 during speech; RMS, not LUFS).
  - Spectral flatness is 0.33–0.40 with no tonal peaks, so it reads as crowd (cheering), not music.
  - At the build, measure the final-mix level. If it fights his voice (the voice-first rule), duck it under his words. Don't denoise a crowd.
- **Smoothness:** Affan called this exact file "jittery" twice on 8 Nov (`projects/mj-showed-his-mother/RUN.md`). That job ended on a still,
  which can't work here because he speaks.
  - Build plan: his Topaz route, Chronos 23.976 → 60 fps on the trimmed spans only (it's a 4K upscale, so Iris isn't needed).
  - Check lip sync after the interpolation.
- **"Last public appearance":** that's how he described it, and retrospective coverage uses it (Smooth Radio, MJWorld "last official public
  appearance"). He was still seen in public afterwards, so **no label claims it**. The picture does the work.

### Beat 6 (the anchor), 3 Dec
- **The test (advisor):**
  - a flat "has died" sentence, not "TMZ is reporting";
  - complete to its last word;
  - no drug words;
  - the broadcaster's own picture, not another channel's graphics.
- **LEAD: CNN's own upload `QdvWhOjV-H8`** ("CNN: CNN covers Michael Jackson's death", 2:17, 2,098,051 views, 2011). Pulled 0:17-2:17 → `pulls/QdvWhOjV-H8/cnn_0017-0217.mkv`.
  - **Probe:** 640x360 29.97 H.264, AAC 44.1k stereo, 119.56 s.
  - Transcript `work2/asr/cnn_0017.txt` + `.words.json` (GPU medium.en). Frames `proof/cnn_0017-0217_every3s.jpg`, `proof/cnn_103-119_1s.jpg`; full size `scratch_kat/cnn_1165.png`.
  - **The line:** "I have to stop you for a second, AJ. CNN can now confirm from the LA coroner that Michael Jackson is dead." (111.86-118.88; "dead." ends 118.88, 0.68 s before the file ends). It's the flattest confirmation of all, said in full. No drug words. −17.4 LUFS (−16.1 with "I have to stop you").
  - **On screen:**
    - 103-105: the woman anchor (Lou Dobbs Tonight) and A.J. Hammer in a split.
    - 106-110: Hammer full frame (lower third "A.J. HAMMER Host, 'Showbiz Tonight'").
    - 111-113: Hammer in a split with an aerial of the crowd outside UCLA (KABC).
    - **114-119.5: the anchor on camera (left panel) with the crowd aerial.** She looks down at her notes at 114 and up as she reads.
  - **No children identifiable:** the crowd is an aerial of tiny figures. The earlier part of the clip (75-96 s) shows Jackson 5 photos of young Michael behind Wolf Blitzer; that's outside our span.
  - **Graphics in our span (positions in the 640x360 frame), for the build to crop or cover:**
    - Anchor panel x 0-195, y 0-250 (face ~110x150 px). Aerial x 195-640, y 0-250.
    - "7:25 PM" x 525-600, y 18-38; the "KABC" bug x 590-640, y 38-52 (on the aerial).
    - Lower third y 255-320: "BREAKING NEWS" (y 255-282), "REPORTS: MICHAEL JACKSON DIES" (y 282-300), "Fire Dept. answered 911 call to Jackson's home" (y 300-320).
    - "Lou Dobbs .com" box x 395-610, y 268-320.
    - **Ticker y 325-345: "UPDATE Farrah Fawcett, 'Charlie's Angels' actress, dies"**. That's a different death, so always crop it out.
    - No CNN logo in this span.
    - **Keeping or cropping the network graphics (the lower third matches his words) is Affan's call in review: flagged, not decided.** The clean crop is y 0-250.
  - **Sharpness (2 s Iris test, `--out-scale 2`, crop 640x320 → 1280x640 → 1080 wide, `scratch_kat/cnn_iris_1080.png`):** the anchor's face comes out clean. Iris garbles small text ("Fire Dept…", "Lou Dobbs", "7:25 PM", "KABC"); "BREAKING NEWS / REPORTS: MICHAEL JACKSON DIES" survives. If the lower third is kept, keep only those two lines (crop at y 300) or skip Iris on that band.
  - **Variant, "Ending (long)":** the 60 s before it, at 104.50-111.40, is Hammer saying "Well, we do know that he's been in Los Angeles preparing to undertake this major concert event that he was scheduled to perform in London." Then the anchor cuts him off.
    - 104.50 → 118.88 = 14.38 s. It ties London (beat 5) to the death in the broadcast's own words.
    - It's +9.34 s over the lead (56.56 s in all, 54.78 s without "This is it."), over the house's 55 s unless "This is it." goes. It also leans harder toward the cause reading, so it's runner-up only (§ Variants).
- **ALTERNATE: Fox News**, Shepard Smith on camera. `pulls/uZnAGx457O8/detail_0600-0800.mkv` 115.82 → 119.08: "…Michael Jackson has died in Los Angeles this afternoon." (−18.6 LUFS).
  - Sharper (an SD 4:3 broadcast inside 1920x1080, picture x 246-1682), and he's full frame.
  - But: an attribution clause ("the LA Times and the AP are now reporting…") and the tight cut starts inside the sentence. His lower third still says "LA TIMES: MICHAEL JACKSON IN A COMA" (rows ~770-960), so crop above row 760. The source is a competitor's compilation ("the detail." mark at x ~1770-1890, outside the picture).
  - Use it if CNN's 360p fails the eye test.
- **Rejected:**
  - TMZ doc: the anchors cite TMZ, and every frame carries a "TMZ STUDIOS" bug.
  - Jermaine's UCLA statement: two copies, a 20/20 copy with a churchoflatoya watermark and the TMZ copy with its bug; it's not an anchor anyway.
  - Memorial (0-900 s): no death sentence.
  - Compilation 4:00-6:00: every anchor is on "unconfirmed reports … the TMZ website".
  - MSNBC in 6:00-8:00: "Los Angeles Times is reporting that Michael Jackson has died" (95.00-99.42) is a voice over an aerial whose lower third says "coma", and the 99.96-103.82 read is off camera.

### Beat 4b picture (Katherine)
- **The telling we use:** her studio interview, `yL39PTF-xmk` (MJ Classified, 1080p, 833 s).
  - The raw was pruned after "Katherine Never Got Over Him", which used only 249–252 and 509–514 of it.
  - **PULLED 3 Dec, 0:08–1:32** → `pulls/yL39PTF-xmk/kat_0008-0132.mkv` (1920x1080 29.97 H.264, AAC 44.1k stereo, start_time 0/0.011, 84.06 s).
    - Offset by cross-correlation with `KAT_0_833.wav`: **pull t = KAT t − 7.974 s** (peak/mean 557).
    - Frames 22–43 s (`proof/kat_pull_22-43_1s.jpg`, full size `scratch_kat/kat_full_2495.png`): her studio shot in pink, no channel bug, no one else in frame. Soft (an SD upscale), usable.
    - Face at x 900–1550, y 60–620. The burned subtitle box is x 385–1540, rows ~790–940, so frame above row 784 (that job did).
    - Her burned subtitles confirm the words: "And it was only ten shows that he had told them that he would do" … "He told me. He said, 'Mother I don't want to do 50 shows'".
    - **Her very next line** is "But he was proud to see that they had sold out so fast." We end on the quote. That's a fair cut (a new sentence), but never caption her as unhappy or the tour as forced.
  - **The join skips 11.36 s** (36.68 → 48.04) of one locked-off talking head. Either head-lock the join (no visible jump on her face, the "head steady across cuts" rule), or cover the second span with the O2 stage wide (22-23 s) under her voice.
  - **PULLED 3 Dec, 3:00-4:05** (the hub's order) → `pulls/yL39PTF-xmk/kat_0300-0405.mkv` (1920x1080 29.97, AAC 44.1k stereo, 65.11 s).
    - Offset: **pull t = KAT t − 179.964 s** (peak/mean 553).
    - Frames `proof/kat_pull2_every3s.jpg`: Katherine alone, same studio shot, burned subtitles, no one else in frame.
    - It holds the runner-up ending (KAT 191.68 → 232.90 = pull 11.72 → 52.94, 41.2 s): "His children … they got them dressed to go down to see it … 'Grandma, we can't, we can't watch it' … because they hadn't gotten over their father's death … And they haven't seen it to this day."
    - Then: "But I think I am, I can watch it now … The worst thing in the world is to lose a child." (subtitles ~pull 54-63). A strong wound line for a follow-up Short.
- **Other tellings checked, 3 Dec (transcripts in `work2/asr/`):**

  | source | what it has | verdict |
  |---|---|---|
  | 2011 post-verdict interview, `E:\…\Lonely\Katherine Jackson Finally Speaks Out…` (1080p) | "50 concerts … it's greed … I just can't see Michael doing those many concerts" | inside a Murray / "high on something" frame, with no quote from Michael: rejected |
  | Piers Morgan 2012 Part 1 (720p) and the conrad-murray job's KATPM transcripts | no shows telling | rejected |
  | 2010 Part 1 (360p) | no shows telling; the drug word "Propofol" at 1150 s | rejected |

- **Alternative line (B), KAT 138.82 → 149.20 (10.38 s):** "He said, now it's up to 50 shows, Mother. … I said, are you going to do them? He
  said, I can't do those 50 shows. I only committed on 10."
  - **NEEDS PULL**: it's outside both pulls. KAT 138.82 is 2:18.8, so it needs a 2:15-2:32 section.
  - It is a vivid exchange, but longer, and it says "50" three times. It's the build's swap only if (A) doesn't land by ear.
- **No-pull fallback:** her audio over the O2 arrival and stage-wide shots (O2 0–17 s and 22–23 s), labelled "KATHERINE · HIS MOTHER". Precedent: "The Dad He Never Had" ran Paris audio-only over Michael's picture.
- **Never** caption, colour or card the numbers as fact (10, 40, 50): they stay in her voice, under her label.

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
- **G4 freshness: our join is not a Short.** Search e06 ("michael jackson last tour this is it i love to tour", short) returned no Short that joins the two bits.
  - The nearest are a death-day sad edit, "The Day We Lost The King Of Pop💔" (`iQ8FrtVLNCE`, 11,579,354, May 2026), and "Michael Jackson's Final Rehearsal… Just 12 Hours Before He Died💔" (`KXTmkRRv8Po`, 2,801,770).
  - Both prove that the day-he-died ending lands. Neither uses his "I love to tour" or Paris.
  - 23 of 25 searches used.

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

## Variants compared (the gate's item 3)

| | lead (his) | runner-up | why the lead wins |
|---|---|---|---|
| **Hook** | PHM "I go through **HELL**" (the 14.9M bit) | Paris "I'm going on my **last tour**" first (a child's voice in the first 3 s: the teardown's 5-of-7 cell) | His pick. The proven bit lands its claim inside 3 s; Paris first would spend the turn before the setup. |
| **Order** | Paris → Katherine → O2 → anchor | in date order: Paris → **O2** → Katherine → anchor (the press conference came first, on 5 Mar; the 50 came later) | In date order, "Mother, I don't want to do 50 shows" lands straight before "is dead", which reads as the tour killed him (forbidden). His own "see you again" is the better last voice. Katherine's line opens on "when Michael went to England to announce…", so the cut to London plays as her memory. |
| **Anchor** | CNN "CNN can now confirm from the LA coroner that Michael Jackson is dead." (5.04 s) | Fox "…Michael Jackson has died in Los Angeles this afternoon." (3.26 s, sharper picture) · CNN long, with Hammer's "…scheduled to perform in London" first (14.38 s) | CNN is the confirmation itself, said in full, on the broadcaster's own upload, with a lower third that matches the words. Fox attributes it, starts mid-sentence and carries a "coma" lower third. The long CNN version is the best storytelling but pushes the cut to ~56.6 s and leans toward the cause reading. |
| **Ending** | the news anchor (his ask) | Katherine (KAT 191.68 → 232.90, 41.2 s, now on disk): the children "got dressed to go down to see it … 'Grandma, we can't watch it' … they haven't seen it to this day" | His ask. The runner-up is a wound in the family's voice and pays off Paris's "watch him perform", but it runs long and is said years later (c. 2011). Kept for a follow-up Short. |
| **Beat 4b line** | (A) "only ten shows … Mother, I don't want to do 50 shows" (5.32 s) | (B) the phone exchange "now it's up to 50 … I only committed on 10" (10.38 s, NEEDS PULL) | Shorter, and he saw (A) and liked it. |

## Pull list (final, 3 Dec)
- **Done:**
  - `yL39PTF-xmk` 0:08-1:32 (beat 4b) and 3:00-4:05 (the hub's order: the runner-up ending).
  - `uZnAGx457O8` 4:00-6:00 (rejected) and 6:00-8:00 (the Fox alternate).
  - `QdvWhOjV-H8` 0:17-2:17 (beat 6, the lead).
- **Needed for V-1: nothing.**
- Optional only:
  - `yL39PTF-xmk` 2:15-2:32: Katherine's line (B), only if (A) fails by ear.
  - `1XPyoq9s-kA` (the full O2 speech), only if "see you again" turns out to be a montage join by ear.

## Gate statement (PITCH-CHECKLIST § 0, 3 Dec)
| Gate | Result | Evidence |
|---|---|---|
| **IG first filter** | ✅ beats 1, 5 and the death moment · ⚠️ Paris and Katherine unproven on IG (§ IG proof) | PHM "I love to tour": IG `DWHkI4cDykE` 3.4m views / 314.3K likes. O2: `Dau4_s7IOL3` 430K / 72.1K likes. The death moment: `DaANsF7xDY9` 250.5K likes, `DZ_0c7FSqVw` 110.7K (`work2/IG-TOUR.md`, `work2/IG-VIRAL.md`) |
| G1 Quotable image | ✅ | "I go through hell" · "I'm going on my last tour" · "Mother, I don't want to do 50 shows" · "This is really the final curtain call … see you again" · "Michael Jackson is dead" (all from transcripts; only HELL is coloured, never a number) |
| G2 What's on screen | ✅ | Every speaker on camera, plus the red-curtain O2 stage and CNN's anchor beside the live aerial of the crowd outside UCLA (the thing itself), not narrated |
| G3 Tone | ✅ with one risk | His laugh is real, not chat-show. The risk is the laugh-to-death turn reading as cheap (§ prediction). Hard cuts, no stings |
| G4 Freshness | ✅ | Our join is not a Short (search e06 + 22 earlier). The bits themselves are proof: 14.9M (`-H8DW6-NNjw`), 9.2M (`1XPyoq9s-kA`), 1.04M (`A1PYFepVrxQ`). No AW touring or This Is It Short in 294 uploads |
| G5 Facts | ✅ | The PHM, CAI0, KAT, O2 and CNN words are all from transcripts with word times. "18 days" was dropped with the card. Katherine's numbers stay in her voice only. "Last public appearance" is not claimed. The death: CNN's own on-air confirmation from the LA coroner, 25 Jun 2009. By ear: at the build |
| Judgment | ✅ shown in comments | "The genuine look of 'I'm being forced to say this' is so real." (53,482 likes, `api/cx_-H8DW6-NNjw.json`). Reversed by people in their own voices: Paris's "last tour", his mother's "Mother, I don't want to do 50 shows" |
| Shape | ✅ one arc | Setup: he jokes that touring is hell → turn: his last tour (daughter, mother, his own "final curtain call … see you again") → ending: the wound, "Michael Jackson is dead". The join is in their own words (Paris "last tour", Katherine "50 shows", Michael "final curtain call"). A viewer typed the same join: "This makes the final 'this is it' tour even sadder upon reflection" (478) |
| Source quality | ✅ | PHM 1440x1080. Paris 480p **passes with Iris** in a 4:5 window (`proof/paris_sharpness_iris_vs_prince.jpg`). Katherine 1080p (soft), crop above the subtitle bar. O2 4K upscale (jitter: Chronos). CNN 360p: Iris gives a clean face (`scratch_kat/cnn_iris_1080.png`), crop off the ticker. LUFS: −16.6 / −23.9 / −26.9 / −18.3 and −22.2 / O2 with a crowd bed / −17.4. No music under any voice (O2's bed reads as crowd). No minors except Paris at 14 (OK); the O2 child at 40.6-41.9 s gets covered; CNN's crowd is an aerial |
| Proof | see IG row + G4 | YT: 14.9M, 9.2M, 1.04M on the bits; death-day edit 11.6M (`iQ8FrtVLNCE`); CNN's own clip 2.1M |
| His rules | ✅ | No drug words in any line used. No music bed. Two subtle subscribe prompts, both before beat 5. No end screen. Labels low. Captions under the lips. Title ≤ 5 words. Hook = claim only, HELL coloured. Paris at 14 OK (29 Nov). "I go through hell. I go through hell." is one breath, not a retake, so it stays whole |
| **Why it's interesting enough** | | He joked on camera that touring was hell; then his daughter, his mother and his own farewell tell you about the last tour, and the news tells you how it ended. |

## Title (≤ 5 words, blunt, 21-40 chars)
- **Lead: "Michael Jackson's LAST Tour 💔"** (4 words, 27 chars). It's the title he saw on 3 Dec, and it's true and plain.
- Alternative (the cold read's pick): "His LAST Tour Never Happened 💔" (5 words, 28 chars). It's also true (the O2 shows never opened). It promises the ending, which the anchor delivers.
- Never: "HATED" (his next line is "there is a good part of touring") and nothing that says the tour killed him.

## Build notes (for the hub; nothing here has been heard)
- **Ears first:** every line above is from transcripts. Cut each join by ear. Check:
  - the hook's edge (the producer's "just" ends at 298.92, and whose "I know" it is);
  - beat 4's "it/him";
  - beat 5's "see you again" and whether "This is really…" stands alone;
  - beat 6's "CNN" onset at 113.84, right after "AJ.".
- **Picture per beat:**
  - PHM 1440x1080 25p, face-led; stay on his face through "I love to tour".
  - Paris: a 4:5 window plus Iris (§ Beats 3-4).
  - Katherine: frame above row 784 (burned subtitles), Iris. Head-lock the 11.36 s join, or cover it with the O2 stage wide.
  - O2: a 4K upscale, so Iris is not needed; Chronos to 60 for the jitter he named, and cover the child shot at 40.6-41.9 s.
  - CNN: crop off the ticker always. Keeping the lower third is his call (§ Beat 6). Iris for the face only.
- **Labels (low, ~y1260):** PARIS · HIS DAUGHTER, 2012 · KATHERINE · HIS MOTHER (held across both spans) · LONDON, MARCH 2009 · CNN · 25 JUNE 2009.
  - No label in the hook (0-3 s).
  - **No caption, label or title says the tour killed him, that he did it for the kids, or "last public appearance". The anchor's label says nothing about how he died.**
- **Captions:** his standing caption rules, from frame 1, built from the final-mix words. HELL is coloured in the hook. **Never colour or bold "10" or "50".**
- **Sound:** no music bed (AW rule), no sting into Paris or into the anchor.
  - Two subtle subscribe prompts, both before beat 5 (e.g. over beats 3 and 4b). None on the O2 or the anchor. No end screen.
  - The Short ends on "dead": no card, no tail.
- **Drug words:** none in any line used, the anchor's included.

## Locked prediction (3 Dec, before the build; lock again with his cut)
- **Centre 120K. Range 30K-700K. P(≥500K) ≈ 10 %.**
  - Base rate since 25 Oct: 2 of 17 at 500K+, median 108K (`WINNERS.md` § 2).
  - The cold read prices it independently at centre 120K, 30K-650K, ≈ 10 %.
- **For:**
  - first telling (no touring or This Is It Short in AW's 294 uploads);
  - his child's own voice plus his mother's wound line ("Mother, I don't want to do 50 shows");
  - a proven 14.9M bit whose comments already hold the judgment (53K likes on "forced to say this") and our very join (478);
  - an ending type proven at 11.6M (the death-day edit), plus CNN's real on-air confirmation.
- **Against:**
  - the first ~17 s is a 14.9M clip, so there's a seen-it risk;
  - Paris's lines are warm, not a wound (the wound is Katherine's 5.3 s);
  - the joke-to-death turn can read as using his death for a punchline;
  - the middle beats are unproven on IG;
  - n is tiny, so this is a hypothesis.
- **Biggest failure:** "I've seen this" swipes in the first 3 s, before Paris arrives (17.58 s). Fix in the build: open straight on "I go through **HELL**", and keep beat 2's laugh to about 1 s.
- **5K pre-mortem:** it reads as a re-post of the joke Short. The laugh into "is dead" feels cheap. The 360p anchor looks like old TV with a stranger's face, and viewers swipe before the punch.
- **5M pre-mortem:** the head-shake "I love to tour" carries the "he was forced" feeling the comments already hold. Paris's "last tour", his mother's "50 shows" and his own "see you again" make it one story. CNN's flat "Michael Jackson is dead" lands as the cut to black, and people share it as "this makes This Is It so much sadder".

## Reuse check (EDLs, not titles, 3 Dec)
- PHM 298–318 is used by no job: the Katherine Short used the Copenhagen story; "skin-son-tyson" used 4265 s.
- CAI0 496–567 is used by no job: "The Dad He Never Had" used only 261–272, audio only.
- KAT 22–50 is used by no job: the Katherine Short used 249–252 and 509–514.
- **O2 `BScf_tZsiaw`:** "What Michael Jackson Showed His Mother" used 18.64–22.02 as a silent 4 s overlay (the "wig" line). v3 replaced it with a
  Higgsfield still. It was never used with its sound.
- No This Is It or touring Short appears by title in AW's 294 uploads (`api/uploads.json`).
- Still open: pre-August Shorts can't be checked from files. **Affan: have you used the "I love to tour" clip before?**
