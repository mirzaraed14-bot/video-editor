# Round 6: two new sequences for Affan's OK (15 Dec 2026), v3.2 after the cold read and the advisor

**Status:** NOT built. Text only, waiting for his OK.

**Affan's words (15 Dec, 00:28 UTC):**
- "S8 I don't really think can be built as of right now the idea itself is good how actually Michael got into the Jackson 5 as the lead singer ... we can definitely work up a new text sequence for that"
- "how rich Michael Jackson was also it's just not clicking ... start that short off with ... someone actually saying do you actually know how insanely rich Michael Jackson was ... at 24 he had the best selling album of all time $100 million and then ... Martin Bushy documentary ... antique store literally buys everything out and so many of the things in there are already belonging to Michael"

**Research behind it:**
- `R6-j5-lead.md` and `R6-money.md` (helpers).
- My own checks: transcript panels re-read; frames checked muted with play-then-pause and the thumbnail overlay hidden; Joe's on-disk phrase scan read for 280-400 s.
- `proof/rows/J5_joe_leak_372-388.jpg` and `proof/rows/J5_joe_doc_250-307.jpg` (silent ffmpeg).
- A fresh-eyes cold read (Sonnet) of v3.0 found 5 defects in J5 and 6 in M. v3.1 fixed them ("Cold-read fixes" says how).
- The advisor's check of v3.1 found four blockers and five smaller fixes. v3.2 re-checks frames on the money rows and Gordy, re-orders M, and corrects Joe's year to 2009 (API: uploaded 1 Aug 2009, NewsOne/TV One's Smokey Fontaine). A second cold read covers v3.2.

**Times:**
- "panel" = YouTube transcript-panel time, ±2 s.
- "chunk" = our on-disk phrase scan, ±1 s.
- The build sets every edge with its own word pass.

---

## J5. "Dad Said Jermaine Sang Better" (29 chars, 5 words). How Michael took the lead anyway

**Sources:**
| Key | Video | Picture (checked) |
|---|---|---|
| JOE | Joe Jackson, NewsOne/TV One "leaked" interview with Smokey Fontaine, 2009 (uploaded 1 Aug 2009, `JdoIvouUv4c`). **On disk:** `E:\Bullshit Folder\Henry\EXCLUSIVE LEAK- Joe Jackson's FULL Interview.mp4`, 1920x1080, compressed | Frontal close-up (`proof/rows/J5_joe_leak_372-388.jpg`). A NEWSONE.COM / tvOne bar is burned in along the bottom. A face crop works; at the full edit the bar needs a punch-in |
| TITO | Tito Jackson on VladTV, 2016, `https://www.youtube.com/watch?v=ETfN_f7X4sM`, 1080p, **1.10M views**. Needs a download | Close-up of Tito in sunglasses for all of 2:18-2:43 (checked at 2:18, 2:26, 2:34, 2:41, 2:43). A small VLADTV logo top-left and VLAD TV bottom-right. No name text on the real frames; that was only the thumbnail |
| GORDY | Berry Gordy on The Jonathan Ross Show (ITV), 2016, `https://www.youtube.com/watch?v=qLtr1sC30cs`, 1080p, 66K views. Needs a download | Re-checked: Jonathan Ross asking at 1:12; Gordy in close-up at 1:16, 1:19, 1:25 and 1:29, his face at the right of the frame; an archive clip of the young Jackson 5 on stage at ~1:22, inside the upload |

**Read first: Joe's picture.** The hook and the pivot (~35 %) are Joe's 2009 TV One close-up, the same file S8 leaned on: real 1080, but compressed, with the network bar burned in. If that picture is what kept S8 back, the only no-Joe version is option (b), which needs Jermaine's already-aired line.

**The sequence (about 59.5 s, 3 voices):**
| # | Who | Source · time | Secs | Words |
|---|---|---|---|---|
| 1 HOOK | Joe | JOE 369.4 → 379.9 (chunk) | ~10.5 | "Jermaine, it's kind of hard to tell which one's the better singer, but I think Jermaine may be just a little bit better, better singer than Michael is." |
| 2 | Tito | TITO ~2:19 → ~2:41 (panel) | ~22 | "We hear Michael singing a little thing in kindergarten, singing Climb Every Mountain in the school performance, and he tore it up, man. We couldn't believe, our mouths flew open, couldn't believe that was our brother up there singing. We rush him home, tell him he's in the group." |
| 3 | Joe | JOE 363.2 → 365.2, then 379.9 → 386.9 (chunk), a JUMP CUT in one take | ~9 | "I saw magic in all of them, with Michael leading." + "One thing Jermaine couldn't do, he couldn't dance and play that guitar like Michael could." |
| 4 END | Berry Gordy | GORDY ~1:11 → ~1:29 (panel) | ~18 | "Michael was, of course, he was phenomenal, because he could dance like James Brown. He sang like Jackie Wilson. And even though he was maybe 10 years old, he looked like he was two years old, and he was singing like he had been around for 30 years." |

**How it plays:**
- The father says the other son sang better than Michael.
- The brothers hear Michael at a school show and pull him into the group.
- The father: Michael got the lead, because Jermaine couldn't do what Michael did.
- The Motown boss gives the verdict.

**Source share:** TITO ~37 %, JOE ~33 %, GORDY ~30 % (on ~59.5 s). If the measured total passes 60 s, the Tito trim below (−3 s) is the lever.

**Labels (low):**
- row 1: "JOE JACKSON, MICHAEL'S FATHER";
- row 2: "TITO JACKSON, MICHAEL'S BROTHER", plus a "THE JACKSON 5" card on "he's in the group";
- row 4: "BERRY GORDY, MOTOWN FOUNDER".

**Edges and checks:**
- **Row 1:** the interviewer's question ("So you saw magic in Michael", 360.3) and Joe's 363-369 come before it. Row 1 starts clean at "Jermaine,". "Better, better" is Joe's own repeat. Keep it.
- **Row 2:**
  - In at "We hear", after "Then one day, like a year or two later" (cut, because "later" has nothing to refer to here).
  - Kept whole by default. **Your choice:** cutting "couldn't believe that was our brother up there singing" saves ~3 s, but it's a same-camera JUMP CUT and drops his best line.
  - Out after "he's in the group", before "Marlon said, me too" (the ASR reads "M said"). EAR CHECK both edges.
- **Row 3 (a RE-ORDER of one answer):**
  - In the source, row 3's first sentence (363.2) comes BEFORE row 1 (369.4), and "But one thing Jermaine couldn't do" follows row 1. We play them after Tito, and drop that "But".
  - The scan's real words are "I saw Magic and all of them with Michael Leedon." We read that as "...with Michael leading". EAR CHECK it. If it isn't "leading", only Jermaine's GGN line (option a) says the lead-singer point.
  - The next phrase in the scan, "You got to lead the songs." (365.2-367.3), is out of the default. The scan doesn't split speakers, and it may be the interviewer. Add it only if the build's word pass shows Joe says it.
  - Same camera across the join, so it's a JUMP CUT. Mark it to cover at the full edit.
  - Out after "Michael could", before the interviewer's "Yeah, so Michael could dance, yeah." (~386.9).
- **Row 4:**
  - In at "Michael was", so "he" can only mean Michael.
  - Out after "30 years", before "because he was singing a love song that Smokey had written".
  - Ross is on camera at 1:12 as Gordy starts ("Michael was..."). The source cuts to Gordy's close-up by ~1:16; the first ~4 s of Gordy's voice play over Ross. Keep the source's own cut.
  - The young Jackson 5 archive clip at ~1:22 sits inside the row. Keep it; it's a free cutaway.

**Options (not in the default):**
- **(a) Jermaine's own line as the hook:** GGN 406.79-409.21 (word), "I was the lead singer first, and then Michael came in." It says the lead-singer point in his own words, and it's the only line that carries the title if Joe's "leading" doesn't hear right.
  - **Already aired:** our "Jermaine Jealous" Short (`projects/jermaine-mocked-skin/captions/captions.txt` 17.08-18.55, "I WAS THE LEAD SINGER FIRST").
  - GGN at 406 is a wide two-shot.
  - Before row 1 it makes ~62 s, so it needs the Tito trim (~59 s).
- **(b) No Joe:** (a) → row 2 → row 4, about 42 s. Use it if Joe's 2009 picture is what kept S8 back. It loses the "why Michael, not Jermaine" answer.
- **(c) Joe's "when Michael got involved" line** (JOE 310.3-324.4, +14 s, too long as an add): "When Michael got involved with singing with them... I really saw the real talent there, because he was doing things, spinning and dancing and all that stuff." It could replace row 3 if you prefer it.

**Kept out and why:**
- **Joe in the documentary "My Son Michael Jackson" (YouTube channel "the detail.")** ("my mother... let him sing a song", "he should be leading"). Doc time 249.7-273 is a title card plus photos (`proof/rows/J5_joe_doc_250-307.jpg`). The "leading" line plays over soft SD garden footage with a TV logo, plus the "d." logo.
- **GGN's "let him sing" grandmother lines:** Joe credits HIS mother and Jermaine credits "my mother's mother". Leaving both out keeps one story with no conflict.
- **Smokey (VladTV), Gladys Knight, Suzanne de Passe:** frames not checked, and the lines are weaker (`R6-j5-lead.md`).

**Cards:** none in the default. Joe's "with Michael leading" carries it, if the ear check confirms it. Ages stay Tito's own words, with no card.

**Proof:**
- Tito's clip itself has 1.10M views on YouTube.
- Instagram (2 paced loads): one keyword search had no results. The other showed a grid of posts about the 1967 "Climb Ev'ry Mountain" school performance, with no view counts visible. **Instagram virality is not established.**

**Cold-read fixes:**
- "He" in row 4: it now starts at "Michael was".
- No line said "lead": Joe's "with Michael leading" is now in (ear check pending; option (a) is the fallback).
- The hook had no payoff: the hook is now Jermaine-sings-better, and the end is why Michael anyway.
- "But" stranded after Tito: row 1 is now continuous with its own "Jermaine, it's hard to tell", and row 3 drops "But".
- The card-claim problem: the card is gone.
- Second cold read (v3.2): the title now says only what Joe says ("Dad Said Jermaine Sang Better"); Gordy's seconds are corrected to ~18; the labels say "MICHAEL'S"; there's a "THE JACKSON 5" card on "the group"; the options' seconds are re-added.

---

## M. "$200,000 Checks At 12" (21 chars, 4 words). How rich Michael was, young

**Read first:**
- **No on-camera "insanely rich" hook was found.** About 12 searches covered comedians, podcasters and family.
- The only plain one is Steve Harvey's "other kind of money", which is already in S3.
- So the hook is the plainest "how rich" exchange on camera: Bashir asks Michael what he's worth, and he says over a billion. The $200K-at-12 line comes second.
- The YouTube API search quota reopens at 13:00 PKT if you want one more hunt for a comedian or podcaster hook.

**Face time:** about **29 s of ~59 s** has a speaker's face on screen (Michael ~10 s across rows 1, 2 and 5; Quincy ~10 s; Prince ~9.5 s). The rest is Vegas B-roll, the shop and Michael from behind. Bashir's documentary is fly-on-the-wall, so this is the real picture of the shop scene.

**Sources:**
| Key | Video | Picture (checked) |
|---|---|---|
| B4 | *Living with Michael Jackson* (Bashir, filmed 2002), Part 4, "4K upscale" series, `https://www.youtube.com/watch?v=ULQ2VQj7nno`, 255K views. Needs a download | An SD upscale, 1646x1080, the same series as the parts already on disk. Re-checked: Vegas fountain B-roll 2:08-~2:13; Michael's face in the limo from ~2:14 (2:14.9, 2:16.4, 2:17.9, 2:18, 2:26); palm-tree B-roll 2:33-2:35; his face again from ~2:37 (2:37.4, 2:38, 2:44, 2:47, 2:49) |
| B5 | Same documentary, Part 5, `https://www.youtube.com/watch?v=AY7-TcM_74E`, 247K views. Needs a download | SD upscale. Fly-on-the-wall. Re-checked: Michael's face at the frame edge walking in (0:11), the crowd and security (0:14), the shop (0:17); Michael from behind or the side at 1:43, 1:50 and 2:07; his face pointing at a painting (3:42), from behind (3:45), the street outside (3:48), from behind in a shop (3:51), the street again (3:55) |
| QJ | Quincy Jones, Entertainment Tonight 2008 (ET Vault upload, 2024), `https://www.youtube.com/watch?v=VlM29Kn132E`, 77K views. Needs a download | Quincy in close-up at 0:01, 0:08 and 0:11, with a "2008" tag and an ET VAULT logo. A Thriller-video cutaway at ~0:05; the "QUINCY JONES" name strap is burned in at the start |

**The sequence (about 59 s; voices: Michael, Bashir, Quincy, Prince, the shop manager):**
| # | Who | Source · time (panel ±2 s) | Secs | Words | Picture |
|---|---|---|---|---|---|
| 1 HOOK | Bashir, then Michael | B4 ~2:34 → ~2:38 + ~2:47 → ~2:51 | ~8 | BASHIR: "How much do you think you're worth?" MICHAEL: "A billion dollars, yeah. It's over a billion dollars." | Question over palm-tree B-roll, then Michael's face (on camera from ~2:37) |
| 2 | Michael | B4 ~2:07 → ~2:17 | ~10 | "I remember getting $200,000 checks in the mail when I was like 12, 13 years old. I used to get these monthly." | Vegas fountain until ~2:13, his face from ~2:14 ("monthly" on camera) |
| 3 | Quincy Jones | QJ 0:00 → ~0:12 | ~12 | "We made Thriller in eight weeks. We had three studios at the time. Anybody that would say 'we're going to make a record that's going to sell 50 million records' is lying, 'cause it's not possible." | Quincy close-up, Thriller-video cutaway ~0:05 |
| 4 | Prince Jackson | Hotboxin 4238.73 → 4240.80 + 4246.36 → 4253.88 (word, on disk) | ~9.5 | "It's 2700 acres of land. And you'd look out and it was like a Lion King moment where everything the light touches is yours." | Prince on camera, HD; "NEVERLAND" on screen from his first word |
| 5 | Michael | B5 ~0:11 → ~0:16 | ~5 | "See, this is the shop I like. I bought so much stuff here." | Michael's face at the frame edge, then the crowd and security |
| 6 | Michael, the manager | B5 ~1:41 → ~1:45 | ~4 | MICHAEL: "We bought these, right?" MANAGER: "Mm-hm." MICHAEL: "And these?" MANAGER: "Yes." | The shop; Michael from behind |
| 7 END | Bashir, then Michael | B5 ~3:44 → ~3:54.5 | ~10.5 | BASHIR: "What about 80% of the shop's been bought by you?" MICHAEL: "You want to look at it that way. Let's go to the next shop." | Michael from behind (3:45), the street outside (3:48), Michael from behind in a shop (3:51) |

**How it plays:**
- Asked what he's worth: over a billion.
- He was getting $200K checks at 12.
- At 24 he made the record nobody could plan for.
- His son: Neverland was so big you couldn't see the property line.
- He walks into his favourite shop, where so much is already his.
- Asked whether he's bought 80 % of the shop, he walks out to the next one.

**Your "already belonging to Michael" beat** is rows 5 and 6, in Michael's own voice.

**Source share:** Bashir's documentary (B4 + B5) ~37.5 s of ~59 s = **~64 %**, Quincy ~20 %, Prince ~16 %. B4 and B5 are separate uploads of one documentary; I count them as one source.
- Prince's Hotboxin row is now in the default, which takes Bashir well clear of the 80 % line.
- Without Prince, Bashir was ~77 %, within timing error of 80 %.

**Cards (full edit):**
- **Row 3:** "THRILLER · MICHAEL WAS 24 · THE BEST-SELLING ALBUM OF ALL TIME". That is Guinness's standing title, so it goes on flat.
  - No sales number on screen: certified sales are ~70 million, and "100 million" is the popular claim.
  - Quincy's "50 million" is his "nobody could plan this" figure, not a sales claim.
- **Row 4:** "NEVERLAND" from Prince's first word, so "it" has something to point at.
- **Before row 5:** "LAS VEGAS, 2002".

**Labels (low):**
- row 1: "MARTIN BASHIR" on the question, "MICHAEL JACKSON, 2002" on his face;
- row 3: "QUINCY JONES, THRILLER'S PRODUCER" (his "we" = him and Michael);
- row 4: "PRINCE JACKSON, MICHAEL'S SON".
- The billion is Michael saying it in his own voice, so it needs no "he says".

**Edges and checks:**
- **Row 1 (hook):**
  - A cut from "worth?" to "A billion dollars". It drops "It's way up there, but I don't...", "Oh go on now, go on, just how much, come on Martin" and "Uh, I've done really well".
  - The panel reads "a billion dollars yeah it's over there it's over a billion dollars". "It's over there" is likely a false start; the default drops it. EAR CHECK.
  - Optional: keep "It's way up there" (+1.5 s).
  - The question plays over palm trees; that's fine, as Bashir is off camera anyway.
- **Row 2:**
  - In at "I remember". Before it is Bashir's "Have you always been good with your money?" / Michael's "Yes, yes. I mean,". It's not needed after the hook.
  - ~6 s of voice over the Vegas fountain before his face.
- **Row 3:**
  - The panel reads "...at the time you think anybody that would say...". The default drops "you think"; EAR CHECK that joint.
  - The interviewer's "Wow" (~0:02) is inside the take. Keep it or trim it.
- **Row 4:** Prince's two word ranges are from the v2 word pass (same file as S2's Hotboxin rows). Cutting out "...You literally cannot see the property line" keeps it at ~9.5 s.
- **Row 5:** the panel reads "...boycome expensive as well see this is the shop I like I bought so much stuff here". In at "See".
- **Row 6:** the speakers overlap; set the edges by ear.
- **Row 7:**
  - Out after "next shop", before "Where do we go" (~3:54.5). The answer plays over the street and the next shop, not his face.
  - Check that Bashir's question starts while Michael is still in the gallery (3:42-3:46).

**Options (not in the default):**
- **(a) Bashir's bridge in place of row 5** (B4 ~2:52-3:02, +5 s): "We headed straight for Jackson's favourite shopping mall. He told me he wanted to spend some serious money, and he wasn't joking."
- **(b) The price line after row 6** (B5 ~2:06-2:12, +6 s), the manager: "Oh, that's only 275,000 each. So that's half a million dollars for those two." It would push past 60 s unless something else comes out.
- **(c) The candy line after row 2** (B4 ~2:20-2:33, +11 s): Bashir "You were 12 years old?" Michael "Yeah, but he would give me a certain amount to buy things that I wanted to buy. What I would buy was some bubble gum, some candy and stuff like that." Too long with the rest.
- **(d) Bashir's "favourite shop" line in place of row 5** (B5 ~0:18-0:24): "This is Michael Jackson's favourite shop in Las Vegas, with the luckiest manager in the world."
- **(e) A comedian hook,** frames not checked: Deon Cole, VladTV `oy5OjgugmLk` ~2:01-2:17, "Michael Jackson paid $47 million for the Beatles catalog... it's like 200 million a day". Bleeps nearby, and the figure is hyperbole. Not recommended.

**Kept out:**
- Branca's "sold 100 million albums" (you said the money version wasn't clicking).
- Steve Harvey (already in S3).
- Akon's "owned half of Sony" (inaccurate as worded).

**Past verdicts, as notes, not kills:**
- The 17 Nov pass killed "I can't go to the store → Bashir shopping spree" in the fame-prison framing (74-89K). This is a wealth framing.
- The money lane's "$600M a Year" did 40K.
- No AW Short has used the shop scene. "Speed and Michael Can't Go Shopping" used his 2003 home-movie audio, not Bashir's shop.

**Proof:**
- The shop scene alone, "Michael Jackson goes shopping in Las Vegas" (Regis Galerie, `HRnCX-8hA4A`, SD, 6:56), has **15,951,074 views** (`R6-money.md`). The 17 Nov pass logged another upload at 6.19M.
- Instagram: 1 paced helper load, a grid with no counts. **Not established.**

**Minors:** none seen in the checked frames (the shop, the limo, adult crowds outside). The build checks every frame.

**Cold-read fixes:**
- Seconds re-summed from the ranges.
- The "these" / "the shop" antecedent: row 4, Michael's "this is the shop I like", is now in the default.
- Quincy's garbled opener: "you think" is dropped.
- The billion: it's his own voice, so it stays flat.
- "Best-selling of all time": Guinness's standing title, so it stays flat, with no number.
- **Ending vs hook:** the hook is now the billion ("how rich is he?"), and the end is him buying 80 % of a shop and walking out to the next. Hook and ending now match.
- **Face time** (advisor): measured and printed at the top of M; the hook moved onto the on-camera billion exchange.
- Second cold read (v3.2): Prince is now in the default (Bashir 64 %); the card says "MICHAEL WAS 24"; "It's over there" is dropped; row 7's out point and picture are corrected; row 6 is trimmed to the "we bought these" exchange.

---

## Downloads these need (NOT approved yet)
- **J5:** Tito `ETfN_f7X4sM` (section ~1:50-2:50); Gordy `qLtr1sC30cs` (whole, 1:57). Joe and GGN are on disk.
- **M:** Bashir Part 4 `ULQ2VQj7nno` (section ~2:00-3:05); Part 5 `AY7-TcM_74E` (section ~0:05-3:58); Quincy `VlM29Kn132E` (section 0:00-0:20).

## Load log (round 6, this session)
- **YouTube API:** `videos` ×2, `playlistItems` ×1 and `commentThreads` ×7 by me, plus the helpers' `videos` calls. No searches.
- **YouTube pages:** Chrome, muted. Quincy, Bashir P4, Bashir P5 ×2, Tito ×2, Lionsgate channel search.
- **Instagram:**
  - me: 2 loads, both paced, muted and read-only, no block;
  - money helper: 1 load;
  - J5 helper: 0.
