# RUN: abw13-seq01-short (@affanwizu captions, ABW13 Sequence 01)

## ▶ STATUS: resume here
**2026-12-21: DELIVERED. caption_qa PASS (no warnings), .srt sent.**
- File: `abw13-seq01-short.srt`, 135 cues, 0 → **117.100 s**. Style: NORMAL yellow single-line (he said "caps abw13").
- Baseline: **y1205** (median chin y1090 + 115; lowest chin y1237 at 76.8 s).
- Captions: read only.
- **PICTURES (he asked, 2026-12-21): 17 stills placed on V2 of Sequence 01**, bin "Seq 01 pictures", files in `assets/pics/`. V1/A1 (62 clips each) and playhead unchanged. Project NOT saved by us. Six real frames rendered (`work/grabs/`) match the mocks. Sheet: `work/pictures-contact-sheet.png`.

## Sequence
- ABW13.prproj · Sequence 01: 62 V1 clips of `X:\Recordings\PBU\C1567.MP4`, 60 fps, no gaps.
  - Speed 1.15x, except five 0.8x slow-mo clips: 8.45, 13.90, 50.65, 61.60 and 87.30 s.
  - Position 0.5,0.5, Scale 100.
- A1 matches V1 (voice only). Nothing on V2+ or A2+. GATE A OK (audio 117.100 = cut).

## Content
- Avengers Doomsday spoilers: fun as entertainment, but the ending-explained videos are technically right.
  - Tony Stark brought back.
  - No epic fight sequences (black smoke).
  - Wanda captured off-hand; Loki killed off screen.
  - A rumoured 3-hour director's cut.
- The movie is Doctor Doom aura farming: Thor sees Stark's face and goes slack.
- Go for fun if you're not a Marvel fan. The ending was great: Battleworld, Sue Storm as Malice, Reed Richards a priest who glazes Doom.

## Steps
1. `sequence_reference.py "Sequence 01"` (ABW13.prproj) into scratch (abw13s01), copied here.
2. `chin-line.py` (cached env python) → y1090 → y1205.
3. `work/asr_once.py`: 73 segments, 12 windows (~11 s each, ~2.5-3.3 min per window), codeswitch and alignment → 529 words, last ending at 117.04. About 56 min end to end.
4. transcript_check: 3 DROPs (30.50, 33.90, 36.33). All were English stretches ("makes sense / fight sequences / which is very true / quote unquote epic sequence") that every window read.
5. Probes:
   - `work/probe.txt`: 4.6-6.0, 7.2-8.6, 22.1-25.0, 44.8-48.4, 50.3-52.1, 53.5-56.0, 75.0-76.9, 84.8-87.4, 89.0-93.9.
   - `work/probe-2.txt`: 52.0-55.0, 53.65-54.45, 91.7-93.5.
6. `captions.txt` → `build.py --style yellow --y 1205 --srt --dur 117.100` (cached build env) → caption_qa **PASS**.

## Flags for his ear
- 53.70 **"matlab bhaate ni yar"** (= it doesn't sit right).
  - First pass: ur "تھاتے/کھاتے نا یار", hi "खाते ना यार", en "they didn't eat".
  - Second pass: ur "پھاتے / بھاتیں نہیں", hi "भाते नहीं".
  - Every decoder has "-aate na(hi)". If it was "pata ni yar" or "ghatiya", change that word.
- 44.92 **"agar doom ne movie mai bola"**: hi (both passes) and the ur window read "doom ne"; the ur probe and the first pass read "tum ne". Kept "doom ne" because he says "aap", not "tum", to Marvel in the same sentence.
- 84.86 **"wo stark ka face dekhta hai"**: every decoder wrote "star". Read as Stark (Doom wears RDJ's face; Tony Stark is "ٹونی سٹار" at 17.0 s too).
- 92.76 **"ki movies ni dekha"**: decoders heard "kaha / kha / likha" (en "haven't seen"). Read as a clipped "dekha".
- 76.00 **"aap mujhse summary pucho"**: the first pass had "mujh se"; the ur windows "ise / hum ise", hi "मुश्चा". en "if you ask me the summary".
- 22.54 **"wapas lia hai"**: ur and hi (window and probe) both; the codeswitch heard "wapas le aaye".
- 5.30 **"dekh kar aya hun"**: ur heard "aaye hun"; written as standard "aya".
- 46.80 **"collect kare heroes waghera to"**: word order as ur and hi heard it; hi also has a "you know" before "collect".
- 13.30-15.64 quoted as his inner realization: “yar ye log to technically” / “sahi keh rhe hain”.
- Swears: "holy shit" plain (his past captions keep "shit"); "f*cking" starred (as ABW10 Seq 40).

## Pictures (V2)
| time | picture | source |
|---|---|---|
| 0.00-2.88 | 01b-doomsday | CROP to film Doom + logo of thedirect.com avengers-doomsday-best-look-doctor-doom-third-costume (header art) |
| 8.98-12.47 | 02-ending-explained | YouTube search results, ComicVerse video (3.8M views on the day) |
| 16.58-20.55 | 03-tony-stark | thedirect.com ending-explained (Endgame still) |
| 24.97-26.23 | 04-superior-iron-man | marvel.com Superior Iron Man (2014) #1 cover |
| 26.23-28.18 | 05-gladiator-cap | marvel.com Planet Hulk (2015) #1 cover, crop |
| 28.18-29.98 | 06-rune-king-thor | Looper via Yahoo, panel captioned "Rune King Thor surrounded by blue magical energy" |
| 40.72-42.23 | 07-endgame | thedirect.com avengers-endgame-portals-scene (header art) |
| 45.10-49.50 | 08-doom-collection | thedirect.com Every MCU Hero In Doctor Doom's Collection (header art) |
| 49.50-54.02 | 09-wanda | thedirect.com same article, VisionQuest still |
| 58.93-63.42 | 10b-loki | thedirect.com tom-hiddleston-avengers-doomsday-loki (Loki series still) |
| 67.02-73.23 | 11-cut-30-minutes | comicbook.com headline, 18 Dec 2026 |
| 76.83-79.88 | 12-doctor-doom | ew.com who-dies-avengers-doomsday (official still) |
| 83.37-84.97 | 13-odin-force-thor | ew.com same article, Thor in Doomsday |
| 102.37-106.93 | 14-battleworld | thedirect.com ending-explained (comic: Thor Corps kneeling to God Emperor Doom) |
| 106.93-108.88 | 15-malice | thedirect.com sue-storm-invisible-woman-suit (comic Malice) |
| 108.88-111.77 | 16b-reed-richards | thedirect.com Doom-collection article, official Doomsday still (Reed confronting Doom) |
| 114.48-117.10 | 17b-white-suit | thedirect.com merch-doctor-doom-third-costume (comic God Emperor Doom, crop) |

No picture for: "black dhuen wala" fights (38.4), "stark ka face" (84.9, a flagged caption). White-suit film frames exist only as leaks, so the comic version is used.

Round 2 (same day, before delivery): 01, 10, 16, 17 swapped (toy render, over-processed header, concept art, "COMICS" sticker); 05 back to 100 %. Old crops stay unused in the bin. Real frames checked in total: 02, 04, 11, 12 (round 1), 01, 05, 10, 16, 17 (round 2).
