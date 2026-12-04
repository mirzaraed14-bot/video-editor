# WINNERS: every AW upload at 500K+, and what the MJ winners have that the controls don't (2-3 Dec 2026)

Every number here is copied from `api/uploads.json` (API refresh, label `aw-mj-viral`, 18:38 UTC 2 Dec), an `api/*.json` file, or a
named project file. **Limit, said first:** all 106 uploads at 500K+ are listed in § 5, but only the 39 from 2026 were torn down
(`work/winners-table.md`), and 16 of those 39 rows are thin or blank in our files: Police HUMILIATED, MTV, ALWAYS Innocent, Thriller,
Moonwalk, Funniest Story, Controversial Opinion, Murray Blamed, K\*ller LYING, Jonah Hill, the three MrBeast Shorts, Jelly Roll, KSI and
Winnie (no job folder, no transcript). The April-July MJ winners were mostly read from `research/instagram-beat-mining/FRAMEWORKS.md`,
not from the posted cut. Per-winner top comments sit in `api/cm_*.json`, not in the table.

## § 1. Dated block for the hub (copy into RESULTS.md)
**2 Dec 2026, 18:38 UTC, YouTube Data API (`yt_api.py`, label `aw-mj-viral`), public view counts:**
- **294 uploads; 106 at 500K+**, 67 of them from the 2024-25 business era. **30 MJ Shorts at 500K+.**
- MJ at 500K+, oldest first: Nephew Thriller 1,523,546 · Funniest Story 504,783 · Jaafar Moonwalk 2,627,912 · CRUEL Father 5,159,102 ·
  CRUELEST Bully 904,531 · Parents AVOIDED Casket 4,837,423 · Police HUMILIATED 5,947,908 · ALWAYS Innocent 637,415 · MTV Humiliated
  1,474,431 · Never Hit His Kids 651,439 · This Rumor BROKE 6,627,957 · Controversial Opinion 660,594 · Biggest Misunderstanding
  10,376,545 · Sister Exposes TRUTH 2,349,787 · Joe LOVED 735,379 · Sister's PAINFUL History 3,968,213 · Murray DESTROYED 2,133,381 ·
  Murray Blamed 521,750 · FINAL CALL 688,435 · FRAUD Sister 666,529 · Family United vs La Toya 1,706,196 · K\*ller Caught LYING
  1,216,429 · Daughter NO Idea 566,346 · BANNED Birthdays 6,059,827 · Kids Didn't Know MOM 635,343 · Daughter S\*\*CIDE 1,538,515 ·
  Mother Refused 2,019,866 · Family Found Out 597,684 · Son Saw AGAIN 572,457 · BEST Dad 629,612.
- Non-MJ 2026 at 500K+: Jonah Hill 15,651,318 · MrBeast Knew 12,882,086 · KSI Is Gone 1,686,361 · Winnie COW 1,172,820 ·
  Oldman/Sirius 1,001,992 · Jelly Roll 848,979 · Hacker MrBeast 692,879 · Nick Walker HUMILIATED 645,069 · MrBeast Chandler 535,911.
- Latest MJ (under 500K): Siblings Saw AGAIN 218,033 · Brother JEALOUS 125,780 · FIRED His Father 53,765 · Daughter Said THIS 42,421
  (8 days) · Broke His Father's Cycle 28,172 (4 days).
- **The RESULTS header's "4.1K day-one video now past 850K" is Winnie Harlow "Called A COW" (`hqCBg3-r_TU`)**: 4.1K in its first 23 h
  (RESULTS.md, 5 Sep table), 1,172,820 now.

## § 2. Base rates (MJ Shorts ≤ 75 s, `api/uploads.json`)
| Window | MJ Shorts | at 500K+ | median |
|---|---|---|---|
| Apr-Jul 2026 | 44 | 22 (50 %) | 504,783 |
| since 1 Aug | 32 | 8 (25 %) | 125,780 |
| since 25 Oct | 17 | 2 (12 %) | 108,105 |

By month: Apr 3/6 · May 4/11 · Jun 6/10 · Jul 9/17 · Aug 1/3 · Sep 2/8 · Oct 3/10 · Nov 2/11. Non-MJ since 1 Aug: 3 of 41.
**The lane is cooling, not dead:** two of eleven in November won, and both were stories the channel had never told.

## § 3. The teardown: first telling vs follow-up, and his child's own voice
**How I coded it (after the fact; the views were in the same listing, so treat every cell as a hypothesis):**
- **First telling (F):** the Short's core event or wound had never been the subject of an earlier AW Short.
- **Follow-up (U):** it had been, at any time.
- **Child (C):** Prince, Paris or Bigi speaks on camera in their own voice.
- Coded from titles, `work/winners-table.md`, `research/aw-mj-2026-11-27/work/controls.md`, RESULTS.md and the job folders.

**Excluded from the counts:**
- Diana's Son (not MJ).
- DISRESPECTFUL Interview: no file says what it was.
- Daughter Said THIS and Broke Cycle: too young to judge (8 and 4 days old).

The judgment calls are marked "?" so they can be checked.

| date | Short | views | F/U | why | C |
|---|---|---|---|---|---|
| 08-05 | Drug Addiction REVEALED | 11,143 | U | Murray/addiction (Jul) | — |
| 08-15 | Daughter Had NO Idea | **566,346** | F | Paris on his fame | Paris |
| 08-19 | Dead Body Was A DECOY | 9,921 | F | conspiracy | no |
| 09-05 | BANNED His Own Birthdays | **6,059,827** | F | birthdays | Paris |
| 09-07 | Son SURPRISED Jaafar | 283,987 | F | Prince × Jaafar fist bump | Prince on screen, no wound line (?) |
| 09-09 | What He Was AFRAID Of | 176,523 | U | Joe's cruelty (May) | no |
| 09-12 | Kids Didn't Know Their MOM | **635,343** | F | the kids' mother | Paris |
| 09-21 | Marriage To Lisa Marie FAKE? | 17,970 | F | conspiracy question | no |
| 09-24 | The Police Did THIS | 12,336 | U | police (May) | no |
| 09-29 | FORCED To Mask His Kids | 77,393 | F | the masks | Paris |
| 10-14 | Son On His Dad's Skin | 127,719 | U | vitiligo (Jun) | Prince |
| 10-18 | Daughter Attempted S\*\*CIDE | **1,538,515** | F | Paris's attempt | Paris |
| 10-20 | Mother Refused To See His Body | **2,019,866** | U | "mother won't go" was in Parents AVOIDED Casket (May) | no |
| 10-22 | How His Family Found Out | **597,684** | U | the day he died, 2 days after | no |
| 10-25 | Kids Wouldn't Leave His Body | 187,686 | U | his body | — |
| 10-26 | HATED His Own Birthday | 144,095 | U | birthdays | Paris |
| 10-27 | Dad Couldn't Save Him | 275,576 | U | Joe's regret (Jul) | no |
| 10-29 | Mother Still CRIES | 108,105 | U | Katherine's grief | no |
| 10-29 | Told His Sister Before He Died | 120,068 | U | grief after his death | no |
| 10-31 | Doctor Accuses Him Of S\*\*CIDE | 28,632 | U | Murray | no |
| 11-01 | Disguised GANGSTER | 90,223 | F | trivia | no |
| 11-03 | Daughter ELECTROCUTED | 34,692 | U (?) | Paris's mental health, after S\*\*CIDE | Paris (?) |
| 11-05 | Sister BETRAYED | 21,219 | U | La Toya (Jul) | no |
| 11-08 | Under His Burnt Hair | 101,121 | F | the Pepsi burn | no |
| 11-10 | Son Saw His Dad AGAIN | **572,457** | F | the film brought him back | Prince |
| 11-13 | Brother Was JEALOUS | 125,780 | F | Jermaine | no |
| 11-14 | Siblings Saw Him AGAIN | 218,033 | U | Son, 4 days after | no |
| 11-16 | Became The BEST Dad | **629,612** | U (?) | the hook is Joe's cruelty (May); the turn is new | Prince, Paris |
| 11-20 | FIRED His Own Father | 53,765 | U | Joe | no |

**What the counts say (n is small and the coding is mine, so these are hypotheses, not rules):**
1. **First telling is a modifier, not a rule:**
   - first tellings won **5 of 12 (42 %)**;
   - follow-ups won **3 of 17 (18 %)**.
   - Seven first tellings lost: DECOY, Lisa Marie, GANGSTER, Burnt Hair, JEALOUS, Masks and Jaafar SURPRISED.
2. **Inside the first tellings, the split is his child's own voice:**
   - **first telling + his child speaking: 5 of 7 won** (NO Idea, BANNED, MOM, S\*\*CIDE, Son Saw; lost: Masks 77K, Jaafar SURPRISED
     284K);
   - **first telling with no child speaking: 0 of 5** (DECOY, Lisa Marie, GANGSTER, Burnt Hair, JEALOUS).
   - Follow-ups with a child speaking won 1 of 4 (BEST Dad; lost: Skin, HATED Birthday, ELECTROCUTED).
   - So a child's voice doesn't rescue a retelling.
3. **The death run shows depletion in real time:**
   - Mother Refused 2.02M and Family Found Out 598K;
   - then Kids Wouldn't Leave 188K, Dad Couldn't Save 276K, Mother CRIES 108K, Told Sister 120K and Doctor 29K, all within 11 days.
4. **Tested before and confirmed again: these do NOT separate winners from controls** (`research/aw-mj-2026-11-27/work/controls.md`):
   - an interviewer's question as the hook;
   - Michael's own voice on screen;
   - warmth-only;
   - retention (stayed-to-watch 71-78 % on both sides);
   - "Michael visibly hurt".
5. **Comments (`api/cm_*.json`):**
   - The 5-10M Shorts' top comments are about the world's cruelty to him: "This world owes MJ AN APOLOGY" 4,455; "He left this world
     thinking everybody hated him" 11,909; "people make up rumors and it hurts me" 17,393.
   - The outside Bigi and balcony Shorts get "He raised them well":
     - Bigi "very sweet and kind" `MtnQ7ZYC6tU` 3,579,345: "The Jackson's are raised well" 5,501; "I hope this world leaves him
       alone" 1,819.
     - Bigi at the Berlin premiere `BrxtxAt2tSw` 380,107: "Michael's baby ❤🫂" 738.

**Applied to the pick:** the lead must be a first telling with his child's own voice. On this coding that cell is 5 of 7, but n = 7, the
coding is after the fact, and November runs at 2 of 11, so the lead's price stays well under 5 of 7 (see the SEQ file).

## § 4. Where I agree or disagree with each earlier read
- **`research/aw-mj-2026-11-23/TEARDOWN.md`** ("one relationship, wound then warmth, the kid speaks for themselves, ~35 s"):
  - AGREE that the kid's own voice matters: it is the only separator I found inside first tellings.
  - DISAGREE that "the kids' own trauma loses": Daughter S\*\*CIDE (Paris's own pain) is 1,538,515. Trauma retold loses (ELECTROCUTED);
    trauma told first won.
- **`research/aw-mj-2026-11-27/TEARDOWN-v2.md`:**
  - AGREE: "reused old words = proof", since BEST Dad re-cut a 651K passage and won.
  - AGREE: "same pair soon after a win is a risk". My follow-up count, 3 of 17, is the wider form of their 4 lost / 2 won.
  - AGREE: "retention doesn't separate".
- **`research/aw-mj-2026-11-27/LEADS.md` + `FINAL-SEQUENCES.md`** (NO PICK, Culkin 120-130K):
  - AGREE with not pricing Culkin above the bar. By this coding it is a follow-up in the father lane, and no child of Michael speaks
    except Paris at the end, three days after "Daughter Said THIS".
- **`X:\Claude Projects\Abundance Wisdom\MJ-VIRAL-FACTORS.md`** (1 Nov: "Paris and Katherine taboo-act Shorts get priority"):
  - AGREE for first tellings.
  - DISAGREE as a standing rule. The Katherine and Paris follow-ups after it lost: Mother CRIES 108K, ELECTROCUTED 35K, HATED 144K.
- **`MJ-NICHE-AUDIT.md` and `FINDINGS.md` § 2** (inventory depletion):
  - AGREE: it is the best single explanation in the files, and the 3-of-17 follow-up rate is that model in numbers.
  - FINDINGS' 15 Sep refinement (the judgment must already be in the viewer's head or installable in 5 s) also fits the lead: the
    balcony judgment is one of the most famous MJ images.
- **`MJ-IDEAS.md`** (5 Sep: the bathroom Christmas line #1):
  - DISAGREE now. By this coding it is the third use of the no-celebrations wound (BANNED 6.06M → HATED 144K).
  - It was rejected 5 Sep and killed on proof 17 Nov (CLAIMS row 71).
  - Instagram today does prove the first-Christmas FOOTAGE every December: 425.9K likes / 81.4K shares on 25 Dec 2025, `work/IG.md`.
    So it stays as the seasonal backup, priced as a follow-up.
- **`research/aw30-mjspeed/`** ("MJ only wins in 🥹 family form, and that form is spent"):
  - DISAGREE with "only 🥹": five of the eight winners since August are 💔 (BANNED, MOM, S\*\*CIDE, Mother Refused, Family Found Out).
  - AGREE that the BEST Dad 🥹 storyline is spent (Daughter Said THIS 42K, Broke Cycle 28K).
  - What is spent is the retelling, not the family lane. A new event told by his child is still the best cell on the channel.

## § 5. All 106 uploads at 500K+ (live counts, 2 Dec)
See `work/all106.md` (generated from `api/uploads.json`; 106 rows). Only the 39 from 2026 are torn down, in `work/winners-table.md`.
