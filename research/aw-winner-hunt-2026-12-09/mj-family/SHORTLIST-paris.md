# SHORTLIST: new Paris sittings (mj-family lane, 9 Dec 2026)

> **▶ STATUS (9 Dec ~20:41 PKT): NO PICK clears every gate.**
> - **P1 (books as currency):** the best story, but it is from 2021-2022, outside the window. Only ONE source is proven (Steve-O, crisp 1080p). The second, Naomi, is unproven: a webcam half-frame, a title across the lower third, times from captions only.
> - **P2 and P3:** in the window, one source each.
> - **Still open:** the Josh Peck pull for P3's speaker check (queued in pace.sh since 20:21).
> - **Not done:** an Instagram check for the books beat, and a cold read of this file.
> - **Reported to the hub ~20:43 PKT** (NO PICK, P1 + P2 with their failed gates).
> - **Phase 2 (hub, ~20:44): P1 went ahead.** The full sequence, gates and variants are in `VERDICT-books.md` (~21:25). P2 and P3 are benched.

**Task (hub):** find NEW Paris sittings from 2024-2026 that are not on disk, where she tells a story about her father that AW has never told. Gates:
- 2+ source videos, every one HD and crisp;
- Paris on camera for her lines;
- a cold open on the spoken hook and a close on the spoken payoff;
- never told by AW (`aw_uploads_2026-12-09.json`);
- not a follow-up of the Paris run.

Score: p = the 50 % cell only (an MJ first telling with one of his children on camera, CALIBRATION.md), notes apart.

**What was done:**
- **31 YouTube loads** in Claude in Chrome: 9 searches and 22 watch or Shorts pages.
  - Read-only, own tab, muted, no bot page.
  - Transcripts were read in the page; frames were taken where a source had to be named.
  - Spacing: until ~19:49 the scripted wait was 15-25 s plus page time; every wait after was ≥ 30 s.
  - Log: [`paris/YT-LOG.md`](paris/YT-LOG.md).
- **1 Instagram load** (after `pace.sh instagram`).
- **3 `videos` API calls**, 1 unit each, no searches: `paris/p01_ids.json`, `paris/p02_books.json`, `paris/p03.json`.
- **2 Codex runs:** [`paris/RESEARCH-codex-books-origin.md`](paris/RESEARCH-codex-books-origin.md) and [`paris/RESEARCH-codex-second-tellings.md`](paris/RESEARCH-codex-second-tellings.md).
- **Overlap checks** in mj-kids' three 2026 sittings (CHD, Osbourne, Zane Lowe): none of the beats below is in them.
- **3 paced pulls** (pull.sh → pace.sh): AW's "BEST Dad" 0:00-0:38 and Steve-O 28:10-29:45 landed; the Josh Peck one is still queued. **2 WhisperX runs** under gpu.lock, plus a pitch check on the Steve-O audio.
- **Claims** are in `../PARIS-CLAIMS.md`.

## The answer in one paragraph

**The new 2024-2026 sittings hold no story that passes the gates.**
- Read in full: Josh Peck (30 Nov 2026), Vogue Beauty Secrets (Jul 2026), Vogue France "In the bag" (Oct 2025), Elle Spain (2025), the ET red carpet (Mar 2026), and four album-tour radio sittings (Aug-Sep 2026).
- What they hold are small dad beats, each with **one** on-camera telling (Codex run 2 found no second): hearing loss, his songs as signs, a saffron scent.
- The radio sittings have no dad word at all.
- mj-kids' three 2026 sittings (CHD, Osbourne, Zane Lowe) already hold the big ones.

**The best Paris-on-dad story I found is older:** books as currency, "seven books, seven toys".
- It is told on camera twice: Steve-O 2022 and Naomi Campbell 2021.
- AW has not told it.
- It had a Shorts wave in May 2026, up to 175,579 views.
- It is **outside the 2024-2026 window**, so it is the hub's call.

## Ranked

| # | Story (title ≤ 5 words) | Sources | Gates | p (cell) | Notes |
|---|---|---|---|---|---|
| **P1** | **Michael Paid Kids In Books** (26 chars) | Steve-O's Wild Ride #123 `rI4AkTc-wOc` (8 Sep 2022, 1:15:55, 617,146 views) 28:19-29:31; No Filter with Naomi `GPhmZWah1b4` (30 Mar 2021, 351,617 views) 10:27-10:43 | **2+ sources: one proven** (Steve-O); Naomi is a second telling but **unproven** as a source; the same speaker twice either way (see the SOP note). **HD/crisp:** Steve-O yes (pull: 1080p, sharp); Naomi is a split-screen video call (1920×1080 file, Paris in a webcam half): **doubtful**. **On camera:** yes in both. **Hook → payoff:** yes ("our dad had us use books as currency… five toys, read five books, and I will quiz you" → "all seven Chronicles of Narnia in a week… I got seven toys"). **AW never told:** no books title in 301 uploads, and AW's "BEST Dad" Short (`b0y6iNlO9tg`, 647,041) is the Joseph story, no books (pulled + ASR). **Not a Paris-run follow-up:** not her health, but the parenting lane fell too (see P1's first note): hub's call. **Window:** **NO** (2021-2022) | **50 %** | See P1 below |
| **P2** | **She Grew Up Inside Studios** (26 chars) | Vogue France × Paris Jackson Instagram reel `DPoaDUVjCm3` (Oct 2025, 3:04, 1080×1920, 62.9K likes) 1:07-1:15; YouTube has only a fan re-upload, pk updates `k_jnAB92PHI` | **2+ sources: NO** (only telling; Codex run 2 found no other). **Crisp:** yes (a credited DOP), but **French subtitles are burned in**. **On camera:** yes, face to lens. **Hook → payoff:** "My dad would put me next to giant subwoofers… because of that I have hearing loss above average for my age": an 8-second fact, a thin payoff. **AW never told:** yes. **Window:** yes | **50 %** | **First note (follow-up risk): its natural headline is a Paris-harm headline ("Her Dad Damaged Her Hearing"), the same shape as "Daughter Was ELECTROCUTED" 34,779 (`aw_uploads_2026-12-09.json`), where the Paris run fell from "Daughter Attempted S\*\*CIDE" 1,539,350. It could be the run's follow-up by shape.** No YouTube copy of the beat at all (search Y16). Needs a second voice that does not exist yet |
| **P3** | **His Songs Still Warn Her** (24 chars) | Josh Peck "Good Guys" `UFk3e5_hI2o` (30 Nov 2026, 45,391 views) 56:44-57:58 | **2+ sources: NO** (only telling). **Crisp / on camera / who says each line:** pull pending. **Hook → payoff:** "if one specific song comes on… that's an affirmation, I need to be careful of this person" → a car blasting one of his songs on the way to an audition, "I ended up getting the part". The Beat It close is the HOST's line. **AW never told:** yes. **Window:** yes | **cell doubtful: hub's call** | **Michael does nothing in this beat**: it is her belief about his songs, so the "MJ first telling" cell may not apply. If it does not, no measured cell fits it |

**Below the line (not candidates):**
- **Saffron scent** (Vogue Beauty Secrets `0zfQHuDKwZs` 8:52-9:03: "reminds me of my dad. We lived in the Middle East… he used a lot of their perfumes"). One telling, 11 s, no payoff.
- **"He had an orangutan"** (Josh Peck 41:17-41:32). A one-line joke.
- **The fan dressed as Michael, "I'm not going to moonwalk"** (Josh Peck 1:00:21-1:01:53). That is mj-kids R3's topic, offered to them below.
- **"Taught us a bit about conspiracies"** (the 1.48M Short `0T6T-yGpQEs`). A 2012 Sonia Lowe interview per 7NEWS, and the Short shows no Paris on camera.
- **"I wanted to be an astronaut, he was like do it"** (GMA `xVjRc-l9Dos` 2020, 3:45-4:13). Old, no payoff.

## P1. Michael Paid Kids In Books (outside the window)

- **First note: the parenting lane also fell.** "BEST Dad" got 647,041 (16 Nov), then "Broke His Father's Cycle" got 33,495 (29 Nov) (`paris/p03.json`). Whether P1 reads as a follow-up of that lane is the hub's call, not a yes.
- **Premise:** Michael let his kids buy toys only with books read, and quizzed them. Paris read all seven Narnia books in a week to get seven toys.
- **Cut** (Steve-O times = the pull's WhisperX words + 1690 s; `paris/asr/books.wav.lines.txt`):
  1. Steve-O **28:55.1-29:03.4**, Paris on camera, the cold open: "So our dad had us use, like, books as currency. So it's like, oh, if we're going to FAO Schwarz and you want five toys, well, you have to read five books, and I will quiz you on it."
  2. Naomi **10:27-10:41** (transcript-panel times; measure at build): "if we wanted five toys from FAO Schwarz or Toys R Us we had to read five books. It's about earning it, not just being entitled".
  3. Steve-O **29:03.9-29:18.5**, on camera, ending on the spoken payoff: "And so I read all seven Chronicles of Narnia in a week… woke up at 6 a.m., read the first book, finished it by bedtime… in seven days I finished the whole… [beep]… I got seven toys."
- **NOT her line:** "My dad said that knowledge is power" (29:27.3-29:29.8) is **Steve-O's voice** about his own father, though the camera is on Paris. Pitch on the pull: median F0 106 Hz there and 110 Hz in the food-drive story that follows, against Paris at 200-232 Hz and Steve-O's question at 121 Hz. Paris's own "knowledge is power is what he used to say" (29:23.4-29:26.4, 200 Hz) runs under a Steve-O cutaway, so the cut ends on "I got seven toys".
- **Picture:** Steve-O is crisp 1080p, 24 fps. Paris holds the frame 28:50-29:18 (frame sheets `paris/asr/books_sheet.jpg`, `books_payoff_sheet.jpg`); Steve-O cutaways sit at ~29:20 and ~29:24.5. **Naomi is unproven:** a webcam half-frame with a show title across the lower third at 10:29; pull it only if the hub opens the window.
- **Swear:** "the whole… shit" at ~29:15 is beeped, never cut. No drug or self-harm words.
- **Minors:** none on camera unless childhood stills are added; if they are, flag Paris and her brothers as minors.
- **Outside proof:** the May 2026 Shorts wave is 4-8 s copies: `TkeQFYUwqEs` 175,579; `_nkcfX5oMAU` 64,394; `WWaySAGOO3o` 52,325; `EecqWKSEvjA` 47,515; `33atUN2bozw` 44,746. All are under the 500K winner bar.
- **Wave start:** it starts with Soy Carmín, 28 Apr 2026, which names no interview. Nicki Swift ties the quote to Steve-O.
- **SOP note:** SOP rule 1 asks for 2-3 distinct spoken perspectives. Both tellings are Paris. No Prince or Bigi telling was found (Codex run 1). A Michael line on reading would be the second voice; none was found in this pass.
- **Told before, not on camera:** the Evening Standard print interview (15 Apr 2021) has the "Toys R Us… five books… I will test you" wording (Codex run 1; a narrator reads it in `657KzI776pg` at 13:36-14:11). Codex also says the 2012 Oprah interview mentions reading Narnia in a week; that is **unproven**, because the clip it cited (`osEz65neO9Q`) is titled "Paris Jackson on Christmas with Her Father".

## Offers to mj-kids (theirs to take, not claimed)

- **R3 (the moonwalk refusal):** Josh Peck `UFk3e5_hI2o` 1:00:21-1:01:53 is a second, 2026 telling. A fan came "dressed like my dad… front row and center", and she told him "I'm not going to moonwalk if that's what you came here for". She says the clip "ended up on YouTube".
- **C8 (Middle East memories, "Sugar Sugar"):** Vogue Beauty Secrets `0zfQHuDKwZs` 8:52-9:03 is a second Middle East memory on camera (the saffron oil, his perfumes). It is a different memory, so it is a second voice only if C8 widens to "the Middle East years".
</content>
