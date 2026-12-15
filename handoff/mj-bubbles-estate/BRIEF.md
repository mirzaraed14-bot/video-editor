# BRIEF: "Michael's Estate Still Feeds Bubbles" (AW Short, S2), from Affan's Tella direction

## ▶ STATUS: resume here (15 Dec 2026 ~13:55 PKT: his direction is read and resolved below; the full edit is being set up, nothing built yet)
- **His go (typed in this chat, 15 Dec ~13:36 PKT, after the raw cut):** "https://www.tella.com/video/video-editing-review-and-notes-btj176bs
  start the edit base stylle + creative". The Tella itself ends: "Start the build again. Base style plus creative style, that's your goal."
- Tella `video-editing-review-and-notes-btj176bs`, 2:45 (164.8 s). Read silently: `tella/guide.mp4` (stream copy, never played),
  `tella/guide.words.json` + `tella/guide.txt` (Tella's own word list, from the page; the page holds TWO overlapping runs, merged and
  de-duplicated), `tella/fr/` (82 frames, one per 2 s), `tella/tc_sheet_*.png` (his timeline timecode at every frame), sheets A-E.
  The screen audio was NOT muted: my raw cut plays under his voice. I split the two by content and by the playhead.
  A large-v3 re-read of the guide waits behind `gpu.lock` (`tella/run_asr.sh`, CPU int8) as a cross-check: any word that differs wins over this file.
- **He re-cut my sequence himself: 29.633 s now (I delivered 33.967 s). It is his live, active sequence; ABW12 stays READ-ONLY.**
  His state, read back 13:38 (read-only, his playhead untouched): `premiere/readback.tsv`; mine as delivered: `premiere/readback.mine-15dec-0752.tsv`.
  True spans (the readback out-point over-reads ~0.233 s: true out = in + (end - start)): `analysis/his_cut_15dec.json`.
- Nothing in Premiere was written. Nothing generated, nothing downloaded (`youtube.BLOCKED` is real: written 13:27 by Toy Stores).

## His words, in order (Tella time), and where each one lands (timeline s in HIS cut; the V2 clips are his slots)
| Tella | His words | Playhead / slot | What he wants |
|---|---|---|---|
| 0:10-0:19 | "So for this shot, we will use Prince instead of this guy in [the] exact same interview. Just make it look like he's listening." | 0.5 s, V2 0 (0.00-1.17) | the radio host's picture is replaced by **Prince listening, from the same KIIS interview** |
| 0:21-0:23 | "This part, we will use him as his..." (cut off by the playback) | 2.0 s = the rest of the host's question (V1 0, 1.17-2.50) | my reading: the same Prince-listening picture carries to 2.50 s, where Prince answers on his own picture. **Ear/eye check: ask him if he meant only the V2 span 0-1.17.** |
| 0:36-0:41 | "Here you will place Bubbles, actual footage or picture." | 5.07 s, V2 1 (4.40-5.77), over "...Florida. My father's estate" | Bubbles today |
| 0:50-1:04 | (Google Images, "bubbles monkey", the Center for Great Apes photos) "It is available. It's crazy, crazy to see he's still alive. But yeah, you can use this, or even better if you can find a video, that's better." | same slot | a present-day Bubbles **video preferred, a picture accepted**; he was pointing at the Center for Great Apes photos |
| 1:12-1:20 | "Okay, so this footage can be a lot more enhanced, and you know, [you] can find a better 4K version because right now this is too pixelated." | 10.7 s: the film row (8.37-10.73) | enhance, or a 4K source of the film scene |
| 1:21-1:27 | "And put this in the letterbox format, not in full screen." | 9.77 s: the film row | **AW letterbox** (README § 13 / style-spec § 4B), not 9:16 full-bleed |
| 1:45-1:50 | "I think his first- so here we can definitely use the movie overlay where he's talking to his rat." | 17.0 s, V2 2 (16.95-18.63), over "...first pets were two rats" | the **film scene of Michael talking to his rat** |
| 2:02-2:04 | "Just cover this whole part." | 18.5 s, end of V2 2 | the overlay covers the whole V2 2 span |
| 2:20-2:27 | "Just cut the 'you know' part, directly go into this." | 23.4-23.7 s: end of row 3 -> row 4 | no "you know" between "...more animals," and "I am told he likes it in a backpack" |
| 2:35-2:42 | "Yep, that's about it. [..] fade to black at the end. Start the build again. Base style plus creative style, that's your goal." | the end | **fade to black at the end**; base style (Abundance Wisdom house kit) + creative on top |

## His cut, true spans (seconds in the mezzanines; `analysis/his_cut_15dec.json`)
- Row 1 (KIIS 3.983-12.350, audio continuous): V2 0 host picture 0-1.17 (slot), V1 0 1.17-2.50, V1 1 2.50-4.40, V2 1 4.40-5.77 (slot, V1 empty), V1 2 5.77-8.37.
- Film row: V1 3 + V1 4 = film 83.383-85.750 (2.367 s): **my lead-in hug shot (Fa) is gone**; the line "I want you to meet my new friend, Bubbles." starts about 0.1 s in.
- Row 2 (hot_a 4.367-12.27): V1 5-8 (10.73-16.95), pause 0.2 s cut at 14.83, V2 2 slot 16.95-18.63. Row 3 (hot_b): three pieces, 0.83 s and 0.33 s of pause cut. Row 4: KIIS 12.95-18.92.
- V2 2 runs 0.2 s past the audio of row 2 (18.43) into the first 0.2 s of row 3: his drag, kept as his slot span unless it shows a stray frame.
- V2 3 (0.0001 s sliver) = deleted; no stray frame may come from it.
- Total 29.633 s. Every word of the delivered cut that is still in his cut is kept; his deletions are decisions.

## Sources: what is on disk, what is blocked (SOP rule 3: every spoken line from an HD video of the speaker; stills never carry a line)
| Need | Status |
|---|---|
| Prince listening, same KIIS interview | **on disk**: `E:\Bullshit Folder\Henry\Prince Jackson Opens Up_ ... .mp4`; find a clean mouth-closed span |
| Bubbles today, video | **not on disk.** `youtube.BLOCKED` (real). Until it clears or he hands a file, the slot keeps the base picture and is swappable |
| Bubbles today, picture | Google Images shows Center for Great Apes photos; a still conflicts with SOP rule 3 (cutaway stills are not covered): **flag, check at full size, his call** |
| Film scene in 4K | none of the three copies has it: best is 1920x1080 at about 1.45 Mbit/s (`logs/formats_*.txt`); Topaz on this soft copy only after a watermark test frame and a full-size A/B |
| Film scene of Michael and his rat | not found yet: scan the three film files on disk first; otherwise blocked like the Bubbles video |

## Findings from the first pass (15 Dec ~14:05)
- **Prince listening is already inside my KIIS mezzanine:** `scan/k_sheet.png` (frames 628-655 s of the full KIIS file). On Prince's camera at KIIS 650.0-651.8 he looks at the host with his mouth closed (651 = a closed smile); at 652.0 he starts to talk/laugh, so nothing past 651.8. That is mezz 0.0-1.8 of `seq_src/kiis_v1.mov`: enough for his V2 0 slot (1.167 s) in one take; the longer reading (cover to 2.50 s) needs 0.7 s more from another listening moment (KIIS 636.7-637.4 smile) or a cut: his call, decided after the cross-check read of "we will use him as his...".
- **V2 2's extra 0.2 s is a cover I placed** (`c2`: it hides the Hotboxin source cut to the wide shot at the start of row 3). Keep it however the rat overlay ends: the overlay must run to 18.633, or the base cover stays under it.
- **His "you know" cut is already in his cut:** row 3 ends at hot_b 9.650 (mine ran to 10.150); the V2 sliver that carried the old `c3` cover is gone. Check "animals" is whole on his cut (word pass).
- **Rat scene: not in the Michael clips on disk** (checked: the Bubbles scene's word file, and the two clips on E: `Jackson 5 Childhood Scene` and `Michael Fires His Father`, 61 frames of the first by eye). **Bubbles today: Wikipedia has no present-day photo** (`Aerial-NeverlandZoo.jpg`, `Man of the woods.JPG`, two 1980s Michael photos). Research candidate once YouTube opens: Kimmel `vYPDIJUF42M` (R5-bubbles). Both slots stay on the base picture for now.

## Creative layer (his "creative style"), the hub gate item 5
- Adopted on 5 Dec, not yet passed on a delivered Short: Colour Isolate, Hidden Answer, Photo Depth (on a still card), AW Gold on new graphics. Memory Lens is NOT used ("cheap AF", 7 Dec). Cap of 3 new layers per Short.
- Asked of the hub: which of these he has already seen move at real speed on a delivered Short. **A pending slot stays the base picture, named on the first line of the hand-off.**

## Catalog pass (CLAUDE.md learning loop 5), written 15 Dec 2026 before any render
Read all of `research/effects-catalog/CATALOG.md` (FX-01 to FX-81) and looked at the 4 contact sheets `_catalog_sheet_1..4.jpg` at full size (the 137 reference shots).
Times are his live cut (29.633 s, read 15 Dec 13:38). No per-beat menu came back from the style session for this Short, so this is my own read; every layer is one he has already seen move.

**Spine is his:** speaker-priority full-bleed 9:16 crops, his V2 slots (Prince listening, Bubbles today, the film row in the AW letterbox, the rat scene), "you know" gone, fade to black.
Rules in force: cap of 3 new layers (README § 14), approved moves only (HUB gate 5), nothing in the 0-3 s hook, never a flash or a wash on a face, entrances mid-shot, exits on a V1 cut or inside a transition.
The story is a son talking about his father's chimp: warm, funny, quiet. No loud type, no big moves.

**A. Built (each one traced to a catalog entry or his own note)**
1. **Prince LISTENING over the host question, 0-2.5 s** = **FX-40 Slow-Burn Portrait** (a tight close-up of the subject pensive, no text, the frame creeping in): two of Prince's own closed-mouth takes from the same KIIS interview (source 62.8-64.2 s and 1041.9-1043.1 s), joined on the same camera with the head lock; face width 346 vs 335 px at 1920, so no size jump. His note, not a new layer.
2. **The AW letterbox on the film row** (his note) with the film copy sharpened (his note).
3. **Name label PRINCE JACKSON / MICHAEL'S SON**: the house lower third (FX-42 Kin Tag idea, already an approved name label), low band, after the hook.
4. **Two Subscribe pills** (README § 12) at 10.9 s and 20.0 s.
5. **Fade to black**, 0.6 s, voice finishes first (his words; README § 11).
6. **E17b light leak, no bands, white capped at 0.40** (his 7 Dec pick, seen moving on Speed) at the film row -> Hotboxin cut, 10.733 s, replacing the purple dip: the bridge from the film to the real podcast. The white-out stays on the outgoing film only; the incoming leak stays at the frame edges, off the face.
That is 1 new layer (E17b). Cap is 3.

**B. Fits a beat, NOT built (he has not seen it move on this kind of cut, or the beat has no need)**
- **E07 photo turns into footage** (his pick): the Bubbles slot is real footage, not a still, so there is nothing to turn. Only if the slot ends as a still (see line 1 of the report).
- **E05 eye-line match cut:** both Hotboxin voices look frame-left; no pair with opposite gaze. A plain cut.
- **FX-37 Ghost Dissolve / FX-29 Float Frame / FX-39 Source Handle Tag:** the V1 cuts already carry the house transitions; the credit goes in the description.

**C. Not used on purpose**
- **Memory Lens:** he called it "cheap AF" (7 Dec); no line points off-screen.
- **Colour Isolate / Photo Depth / Hidden Answer / E03b / E09 / E10a:** not seen on a delivered Short or no list, photo, message or paparazzi beat here. Inventing text for a move is a fail.
- **FX-27 / FX-71 / FX-13 (big type) / FX-58 speaker-coded subs:** the locked captions already carry the words; the host lines stay italic.

**D. At least 5 % better than the last AW Short of this kind (Marlon 15 Dec, Dorka 15 Dec)**
- The 2.5 s of listening is built from a measured search of the interview (a scout ranked every closed-mouth run in its first 1,600 s), joined by head size, not a held frame.
- Captions are timed by wav2vec2 forced alignment and replaced by the large-v3 word times where the aligner dropped soft words (twelve words moved more than 30 ms, the worst about 250 ms), then checked against the dialogue energy envelope.
- The cut is built from the ORIGINALS (kiis, Hotboxin a and b, film) with a measured static gain each, never the mezzanines whose audio has gain and a limiter baked in.
- The film row is kept inside the AW letterbox with a watermark note: it stays in frame and is listed, never patched.

## Cost quote (numbers from `memory/reference-usage-costs.md`)
An ABW Short built fully in code is about 4-6 % of the week (Katherine); the hub quoted the same for the sibling Marlon build. Staying inside it: one fresh lean session, no subagents, the RDJ v2 engine forked no-clobber (as Marlon did), review copy to `X:\Claude Projects\Exports\` only, ABW12 read-only, no save, no export.
