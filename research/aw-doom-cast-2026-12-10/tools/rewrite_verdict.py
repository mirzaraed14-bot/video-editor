import sys,re
sys.stdout.reconfigure(encoding="utf-8")
p="VERDICT.md"; s=open(p,encoding="utf-8").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
def span(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
span("# VERDICT","## 2. Title",'''# VERDICT, aw-doom-cast: NO PICK clears the bar. Standing candidate: "Patrick Stewart Made Them CRY 💔" (11 Dec 2026, v2 with Feige)

**NOT max effort yet:** nothing has been checked by a human ear (every line is WhisperX plus burned-in captions); TikTok was not searched;
Feige's line has 1 Instagram phrasing, not 3; rule 5 (the test slot) is the hub's call.

**Recommendation: no pick today. Hold for the 14 Dec LA premiere, with this sequence as the standing candidate.** The reasons are in § 1b.

## 1. The sequence (word for word, as heard; HD first-party, on camera)

**Standing candidate = E: Pugh → Feige → Joe Russo, 40.0 s.** The times are WhisperX word edges (`asr/*.words.json`); the editor adds the
lane's pads.

| # | Label | Source (exact link) | In → out | Len | Words |
|---|---|---|---|---|---|
| 1 | Florence Pugh · BBC | https://www.youtube.com/watch?v=MOOVyP9d5eY (BBC News, 1080x1920 25p, 8 Dec) | **0:02.17 → 0:14.80** | 12.6 s | "Being with Patrick Stewart for the portion of the shoot, and having experiences like that on shoots this size, that was magical. That literally made all of my little childhood dreams come true." |
| 2 | Kevin Feige, Marvel Studios president · ABS-CBN News | https://www.youtube.com/watch?v=MlqYTDCCw50 (ABS-CBN News, 1920x1080 24p, 10 Dec) | **5:59.28 → 6:14.95** | 15.7 s | "And seeing his Charles Xavier with the Avengers, again, was something when I was 26 years old in Toronto on the set of the first X-Men film could never even have dreamed that one day he'd be sharing scenes with Avengers." |
| 3 | Joe Russo, director · AP | https://www.youtube.com/watch?v=gU5VcG971TA (AP, 1080x1920 50p) | **0:23.09 → 0:34.83** | 11.7 s | "The last day of set he gave such a ... sweet, lovely speech to the crew about working in the business and brought a lot of us to tears, and you know, it's just such an honor to work with him." |

**Premise (one line):** the people who made Patrick Stewart's last film say working with him was a dream, and his last-day speech brought
many of them to tears.

**Arc:** setup: a childhood dream (Pugh) → turn: 26 years later, the man who was on the first X-Men set never dreamed he'd see this (Feige)
→ ending: his last day on set, the speech, the tears (Joe). The title's promise is paid in the last beat.

**Notes for the editor:**
- **Beat 1 in-point:** it drops her lead-in "You know, I was just talking down there about" (0:00.09-0:01.73). A 0.44 s breath comes
  before "Being", so the cut lands on a phrase start, not mid-word. The 1.56 s pause after "this size," stays (under 2 s).
  - BBC burns captions in over her chin. Ours go over them, per hub ruling 2.
  - Face-centred scale-up ~1.25x. Her face sits left of centre, so BBC's red side bar stays partly in frame. No crop is aimed at it.
- **Beat 2 in-point:** he restarts the phrase ("and seeing, and seeing his Charles Xavier"). The cut takes the SECOND "and"; there's a dip of
  ~0.1 s at 5:59.15-5:59.25 to cut in. The out-point has 0.45 s of silence after "Avengers." before the interviewer speaks (6:15.40).
  - He drops a word himself ("film could never even have dreamed"). Caption it as he says it; nothing is cut inside the line.
  - Framing: 9:16 at scale 1.78, centred on his face (x 176-784). ABS-CBN's logo and the film title fall outside that frame because of
    where he sits (`proof/feige_916_strip.jpg`). He's on camera for the whole line.
  - 15.7 s on one face needs cover. The same file carries moving Marvel footage of Stewart ("Courtesy: MARVEL STUDIOS", 5:30.7-5:37.6).
- **Beat 3:** Joe is on camera the whole time. The 0.48 s hesitation in "such a ... sweet" stays, and so does the 1.40 s pause after
  "crew" (27.48-28.88, under 2 s). **No tail pad:** AP's file ends at 34.90, 0.07 s after "him.", so the Short ends hard on the last word.
  - **Optional cutaway (hub rulings, 10 and 11 Dec):** at most 3 s, silent, of SFX magazine's copy of Marvel's screened tribute, over
    "speech to the crew": https://www.youtube.com/watch?v=3rYcQyl2swI, 3:06-3:11 (Stewart with both arms raised, "LAST DAY ON SET", the
    crew applauding; `proof/sfx2_lastday.jpg`). Label: "Marvel's tribute, screened at the London event, 7 Dec". No watermark.

**Not shown, by rule:** **the Russos' stage dedication is NOT in this Short.** "None of us knew that it would be his last film" and
"This film is dedicated to Patrick" are heard (`asr/HEARD.md`). But every copy is an audience-phone capture that fails the anchor
test: Ov8Ff8MM864, t70DxTOC1ns 43:38-47:38 and SFX magazine 3rYcQyl2swI 0:00-2:00 (`proof/QUALITY.md`). Disney UK's HD Q&A cuts it. So no
"dedication" in the title, the labels or the words (hub ruling 2). Stewart's own last-day speech isn't shown in HD either: it exists only
in captures of the screened tribute. A search on 11 Dec found no official Marvel, Disney or cinema upload (`yt/LOADS.log`).

## 1b. Why "no pick", and what Feige changed
- p(500K+) = **5 %** (the Marvel base, no boost). AW's Marvel run is 0/7 at 500K (median 63,096), and AW's own Stewart Short did
  14,604 on 31 Oct.
- The speech is described, never shown in HD, and no voice here reverses a belief or leaves a lesson (VIRAL-BAR A).
- **The premiere can fix the first gap:** a fresh HD Stewart line from the Russos, McKellen or Feige, or Marvel releasing the last-day
  film. If it brings nothing better, this candidate is still valid in release week, and all its sources are on disk.
- **Does Feige make it better than Pugh → Joe → Hemsworth? Yes on quality, no on the ending.**
  - Gained: every voice is clean. The music bed under Hemsworth (a named fail in PITCH-CHECKLIST § 2) is gone, so no Demucs is needed.
    The Short gets Marvel's president and a 26-year arc, and the title's "cry" lands in the last beat.
  - Lost: Hemsworth's turn ("I've had the alternative happen, and it's not fun, but he was everything you'd hope"), the only reversed
    belief in the lane. Feige's line also speaks more to X-Men fans than to a stranger.

''')
span("- **Title: \"Patrick Stewart","- **Runner-up:**",'''- **Title: "Patrick Stewart Made Them CRY 💔"** (5 words, 29 characters before the emoji). It is true to Joe's "brought a lot of us
  to tears", which is now the last beat.
''')
span("- **Description (rule 4):**","## 3.",'''- **Description (rule 4):** "Avengers: Doomsday was Sir Patrick Stewart's final film. On the press tour, Florence Pugh, Kevin Feige and Joe
  Russo said what it was like to work with him, right up to the speech he gave the crew on his last day. #PatrickStewart
  #AvengersDoomsday #ProfessorX #XMen #Marvel"
- **Labels (low):** "Florence Pugh · BBC" · "Kevin Feige, Marvel Studios president · ABS-CBN News" · "Joe Russo, director · AP". Add the
  cutaway label if it's used.

''')
span("## 3.","## 4.",'''## 3. Variants compared (3 hooks, 8 orders)
| Variant | Order | Len | Ending | Call |
|---|---|---|---|---|
| **E (standing)** | Pugh → Feige → Joe | 40.0 s | the tears, then "such an honor to work with him" | **standing:** names him in the first half second, all clean HD, pays the title last |
| E-short | Pugh → Joe | 24.4 s | as E | the tightest cut, and it still passes rule 1 (BBC 52 %, AP 48 %). It loses the biggest Marvel name and the 26-year arc. **The fallback if Feige's line drags in the edit** |
| E2 | Feige → Pugh → Joe | 40.0 s | as E | chronological (first X-Men film → last day), and opens on "Charles Xavier with the Avengers". But the hook is a 15.7 s sentence by a less famous face |
| D | Pugh → Joe → Feige | 40.0 s | "sharing scenes with Avengers" | **out:** ends on a fan dream after the tears |
| C (v1, needs Affan's OK) | Pugh → Joe → Hemsworth (8OJUyhSK8uY 0:46.62-0:59.79) | 37.5 s | "everything you'd hope and imagine and want" | the strongest ending in the lane, but TODAY's music bed runs under all of it. It needs an ~80 MB Demucs download (Affan's OK) and a clean result. Full text: `VERDICT-v1-hemsworth.md` |
| C+ | C with TODAY's host before Hemsworth | ~46.6 s | as C | same bed, plus a non-famous voice. Text in v1 |
| B | Hemsworth → Pugh → Joe | 37.5 s | as E | **out:** the bed, and it opens under b-roll |
| A / A2 | Joe → Pugh (or Winston Duke) → Hemsworth | 37.5 / ~47 s | as C | **out:** the bed; "he" has no name for 12 s; Duke's HD picture is just below Prince |

''')
span("- **Rule 1 (2+ sources)","- **Rule 4 (description)",'''- **Rule 1 (2+ sources): PASS.** 3 source videos (BBC, ABS-CBN, AP) and 3 voices. Shares: BBC 31.5 %, ABS-CBN 39.1 %, AP 29.3 %.
- **Rule 2 (one premise): PASS.** Working with him was a dream → the same from the first X-Men set → his last day.
- **Rule 3 (HD on camera): PASS.**
  - All three are first-party uploads of on-camera interviews, 1080 lines, and each speaker is on camera for the whole line.
  - Tiles against Prince: Joe passes (`anchor_ap.jpg`); Pugh is at Prince, with BBC's marks inside her reframe (`anchor_pugh.jpg`); Feige is a
    shade softer than Prince but a pass (`anchor_feige.jpg`).
  - No print, no stills. The stage lines are out.
''')
r('''The last word is "want."''','''The last word is "him."''')
r('''"brought a lot of us to tears"; "I've had the alternative happen ... he was everything you'd hope". The best image''','''"when I was 26 years old in Toronto on the set of the first X-Men film"; "brought a lot of us to tears". The best image''')
r("Three talking heads, plus TODAY's film cutaway of Stewart. The speech itself is never shown in HD; only the optional labelled capture cutaway shows it","Three talking heads, with Marvel's own film footage of Stewart available as moving cover. The speech itself is never shown in HD; only the optional labelled cutaway shows it")
r("YouTube: 14 API searches on 10 Dec + 6 browser search pages. Instagram: 9 phrasings.","YouTube: 16 API searches (14 on 10 Dec, 2 on 11 Dec) + 6 browser search pages. Instagram: 10 phrasings. No re-cut of Feige's line was found (ABS-CBN's own upload 43,870, read 11 Dec).")
span("Beat-level tellings: Hemsworth's answer","Pugh: BBC 25,135","Beat-level tellings: ")
r("The reversal (\"heroes disappoint\") is Hemsworth's own belief, said in his voice","v1's reversal (Hemsworth) is gone with him")
r("None of F1-F7. The closest is F1 (a belief corrected), but without the wound. The arc itself is one topic: setup → turn → warm ending","None of F1-F7. The arc itself is one topic: dream → 26 years → the last day")
span("| Source quality |","| Proof |",'''| Source quality | **PASS** | Pictures as in rule 3. Audio: Pugh -24.0 LUFS, Feige -24.4, Joe -22.9, so they match within 1.5 LU. No music under any of them (earshot; Feige: Speech 0.90, no music class, `proof/QUALITY.md`). One flag: Pugh's frame carries BBC marks (hub ruling 2 covers it). Minors: none in any frame |
''')
span("| Proof | MIXED |","| His rules |",'''| Proof | MIXED | Instagram for the subject: Pop Base reel DgqYmFRoPx3 1.1M views / 138K likes (the tribute capture, not our beats). For our beats: ITV Pugh 14K likes, BBC Pugh 5.7K. Joe's and Feige's lines were not found on Instagram; Joe's two searches served "No results", so that's a thin check, not proof of absence. YouTube: ABS-CBN Feige 43,870 (9:19, the whole interview); BBC 25,135; AP ~20K |
''')
r("No music bed of ours (but see Flag 1).","No music bed, ours or theirs.")
r("say he lived up to everything, and that his last-day speech brought many of them to tears","say it was a dream, and that his last-day speech brought many of them to tears")
r("fresh press-tour footage from 7-8 Dec, about his final film;","fresh press-tour footage from 7-10 Dec, about his final film;")
r("three famous faces in HD (Pugh, Joe Russo, Hemsworth) who worked with him at the very end;","three people who worked with him at the very end, in HD (Pugh, Marvel's president, the director);")
span("  - it ends on warmth","- It's the goodbye",'''  - it ends on his last day and the tears, not on a backstory wound.
''')
span("2. **Music under Hemsworth's payoff**","3. **Stewart fatigue",'''2. **The middle can sag.** Feige's line is one 15.7 s sentence of X-Men lore. If it drags, cut to E-short.
''')
r("- **5M pre-mortem:** the \"he lived up to it\" ending travels beyond Marvel fans in the release week,","- **5M pre-mortem:** the last-day tears travel beyond Marvel fans in the release week,")
span("- All three sources are on disk","## 9.",'''- All three sources are on disk in `src/`: MOOVyP9d5eY_s0-17, MlqYTDCCw50_s319-439 (beat 2 = 40.28-55.95 in that file), gU5VcG971TA_s0-36.
  The cutaways are there too: MlqYTDCCw50 5:30.7-5:37.6 (same file) and 3rYcQyl2swI_s120-240. No new pulls are needed.
- Build-side work: the Pugh trim, Feige's 9:16 reframe, captions and labels, and cover over Feige. No separation, no big gain moves.

''')
r("  - 14 API searches on 10 Dec (`api/READ.md`):","  - 16 API searches (`api/READ.md`): 2 on 11 Dec for Feige's line, 14 on 10 Dec:")
r("- **Per beat, YouTube phrasings that surfaced it:** Pugh 4; Joe/Russo 3; Hemsworth 3; Duke 2 (Duke is not in the lead).","- **Per beat, YouTube phrasings:** Pugh 4; Joe/Russo 3; Feige 3 (2 API, 1 browser); Hemsworth 3; Duke 2.")
r("- **Instagram:** 28 loads, 9 phrasings","- **Instagram:** 29 loads, 10 phrasings")
r("stewart doomsday; the last three served no results),","stewart doomsday · kevin feige patrick stewart; the Russo, Duke and second Hemsworth searches served no results),")
r("@@COUNT@@","15 videos, 24\n  sections; every beat window was transcribed (H-zpoYC8ZT0, a reaction re-up, was checked for picture only).")
r("  - MlqYTDCCw50 ×2,","  - MlqYTDCCw50 ×3 (3:45-9:19, the whole Stewart answer),")
r("Feige (not found on camera)","Feige (found 11 Dec, now in the standing cut)")
r("- **Variants:** 2 hooks and 5 orders (§ 3).","- **Variants:** 3 hooks and 8 orders (§ 3).\n- **Shanghai re-check (11 Dec):** done. XGTAafyzLYw (Shanghai Let's Meet, 50 s) has only the host's introductions: no Feige line, no Stewart.")
r("- **Cold read (Sonnet, 11 Dec 03:37):** no blockers.","- **Cold read of v1 (Sonnet, 11 Dec 03:37):** no blockers.")
s=s.rstrip()+"\n- **Cold read of v2 (Sonnet, 11 Dec): @@COLD@@**\n"
open(p,"w",encoding="utf-8").write(s); print(re.findall(r"@@\w+@@",s)); print(len(s.splitlines()))
