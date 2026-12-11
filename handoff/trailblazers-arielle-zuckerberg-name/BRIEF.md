# trailblazers-arielle-zuckerberg-name: BRIEF

## ▶ STATUS: resume here
- **2026-12-11: Affan's song (megustastu) is on.** Exports `trailblazers-arielle-zuckerberg-name.*.music.mp4` (samples) + `trailblazers-arielle-zuckerberg-name.review-ba.music.mp4`; stems + table in `work/music/`; S7 review email drafted, not sent. Re-run: `kit/song_bed.py projects/_onyx-songs-2026-12-11/plan.json trailblazers-arielle-zuckerberg-name/<look> --apply`, then `bash projects/_onyx-songs-2026-12-11/reviews.sh trailblazers-arielle-zuckerberg-name <look>`.
- **2026-12-10 ~02:30 PST: BUILT, NOT SENT (the email session sends, on Affan's "send").** Instagram look (IG v7, first) + YouTube look (YT v4) + BEFORE/AFTER review, all in `X:\Claude Projects\Exports\` as `trailblazers-arielle-zuckerberg-name.ig.final.mp4`, `.yt.final.mp4`, `.review-ba.mp4` (md5 equal to `outputs/<job>.sample-ig.final.mp4`, `.sample-yt.final.mp4`, `review-ba/<job>.review-ba.mp4`). 42.676 s, 29.97 fps, -12.0 LUFS, true peak -3.3 / -3.5 dBTP, AAC 262 kbps; A/V offset 0.00 ms; `ig_qa` PASS, `qc_ba` ALL PASS; one Opus cold read + one fix round (see the section at the end). Credit note for the upload description is below.
- **Open for Affan (none block the files):** (0) YouTube look: her head is ~1.45x larger when a split panel gives way to a full shot (the look's own switch, as in the MFM benchmark); say so if it should match. (1) runtime 42.7 s vs the approved "about 39.2 s": say "tighten pauses" for ~40 s. (2) 4b's first word: her reply starts in a laugh; kept "No one's ever said it like that head on", some ASR reads hear "Has anyone ever said it". (3) text departures: "yeah," captioned before "luckily"; first "is" of her "is, is" cut; no "that" before "I didn't necessarily choose" (not in the audio).
- **2026-12-09 21:40 BUILD SESSION (Sonnet 5.5, local session): PHASE A DONE (the cut), nothing sent.** HQ pulls done (2 files, log below); `work/cut/spans.json` -> `make_edl.py` -> `transcript/cuts.json` (12 segments, 1279 frames = 42.68 s at 29.97) -> `outputs/trailblazers-arielle-zuckerberg-name.mp4` (1080p HQ picture + the episode's own audio, AMPLIFY_DB -2); caption words = `work/cut/align_words.py` (per-segment wav2vec2 alignment on the final cut) -> `outputs/<job>.transcript.json`; denoised voice `work/audio/final/voice.dn.wav`. NEXT: graphics plan + SFX pull, then the IG look, the YT look, the BEFORE/AFTER review, QC, copies to Exports.
- **Findings that changed the approved text (all measured, see "Build log (cut)" at the end):** Arielle says "yeah," before "luckily" (captioned); she stutters "is, is under my control" (the first "is" is cut so the audio says the approved words); "No one's" is what the CTC fit prefers over the ASR's "Has anyone" (kept); runtime 42.7 s vs the sequence's "about 39.2 s" (edge pads and pauses kept as spoken, +3.4 s).
- **2026-12-09: SEQUENCE APPROVED by Affan, BUILD STARTED.** His words: "end hyperfixated at how you react no need to go extra the rest look good start the build". Nothing is built yet. A fresh build session picks this up cold from this file.
- **Deliverables:**
  - The sample in: BOTH looks, Instagram mentioned first (Reels median 4,355 vs Shorts 670).
  - The BEFORE/AFTER review video (kit `presets/youtube-shorts/onyx-samples/kit/before-after/`): their Short `s-f59MpBZtk` as the BEFORE, ours as the AFTER. That review is what the S7 email links to first.
  - Exports go to `X:\Claude Projects\Exports\` (VE_EXPORT_DIR), never the C drive.
  - Nothing gets sent: the email session sends, on Affan's "send".
- **Open before picture lock (checks still owed from research):**
  - Pull the HQ video for every span below (yt-dlp sections through `projects/_onyx-batch2-2026-10/pace.sh youtube`, one stream, never in parallel; log each file here). The research pulls in `research/onyx-samples-1209/trailblazers/` are AUDIO-ONLY episodes plus 608x1080 Shorts.
  - Lip-check every span on the picture: the voice must come from the same file as the transcript (a `--download-sections` clip can carry the wrong audio).
  - Confirm on the picture every speaker this sequence marks "?" or "pending".

## Approved sequence (word for word from `research/onyx-samples-1209/trailblazers/vNo3P5pDJB8/transcript/words.json`, extracted by `research/onyx-samples-1209/seqtext.py`; times are in the source episode)
### trailblazers / A (main: their Short's exchange + button, with the episode's never-worked-for-Mark story as the hook)
- **1 HOOK (episode)** [ep 20:06.81-20:08.01 + 20:08.25-20:08.49 + 20:08.91-20:09.59 + 20:16.75-20:18.15] (3.2 s)
  ERICA: "Your sister worked for Mark."
  ARIELLE: "Yes."
  ERICA: "But you never did."
  ERICA: "Why did you decide to never work there?"
  _[CUT 1210.09-1216.65 'And I thought that that was interesting ... So why is that?'] Card on 'Mark': ARIELLE ZUCKERBERG / MARK ZUCKERBERG'S LITTLE SISTER ('I'm the younger sister' 20:38; 'the boss's little sister' 21:42). Speakers by pitch: 'Yes.' 177 Hz = Arielle's range, the questions 200-308 Hz = Erica's; picture section queued._
- **2** [ep 21:01.78-21:10.04] (7.9 s)
  ARIELLE: "I'm a Nepo baby, right? Like that is my life. But I think that's a little too much because he was already like a successful big company."
  _Label: ARIELLE ZUCKERBERG, VENTURE CAPITALIST (GP, Long Journey Ventures, episode intro)._
- **3** [ep 21:42.39-21:47.35 + 21:52.71-21:54.15] (6.0 s)
  ARIELLE: "And then I think people would just always see me as like the boss's little sister."
  ARIELLE: "I just didn't want that."
  _[CUT 1307.37-1312.05 'So it just, I didn't even, it didn't even feel like a, an option for me.']_
- **4 THE EXCHANGE (their Short)** [ep 17:37.36-17:43.98 + 17:46.08-17:49.50 + 17:49.52-17:55.05] (15.1 s)
  ERICA: "How does it make you feel when someone says that to you? Like, oh yeah, I know your last name. That's the reason why I want to take this call."
  ARIELLE (laughing): "No one's ever said it like that head on, luckily."
  ERICA: "They're like, if you were Ariel Smith, it's a no. Because you're Ariel Zuckerberg, I will take one call."
  _[CUT 1064.80-1066.06 ERICA 'And maybe people don't articulate it that clearly.'] Speakers from picture (pull4, 480p, cut points match the word timings to the second): Erica on her question 1057-1064, Arielle close-up 1066-1068, Erica 1069-1074, Arielle again at 1075. Arielle's 'No one's ever said it like that head on, luckily' stays: it says the Ariel Smith line is Erica's hypothetical, not something people say to her._
- **5 BUTTON (their Short's own line)** [ep 18:32.70-18:35.52 + 18:36.20-18:38.54 + 18:39.50-18:41.92] (7.1 s)
  ARIELLE: "I got my foot in the door with these things"
  ARIELLE: "in my life that I didn't necessarily choose myself."
  ARIELLE: "And then the way I show up is under my control."
  _[CUT 1115.58-1116.16 'or realities'] (both stranger reads found 'these things or realities' vague). 'these things' = the last name, from the exchange just before._
  = about 39.2 s

The spec in `research/onyx-samples-1209/spec.json` (show `trailblazers`, version `A (main: their Short's exchange + button, with the episode's never-worked-for-Mark story as the hook)`) is the machine-readable source of these spans. Use it; never retype the words.

## Research notes (from `research/onyx-samples-1209/show_notes/trailblazers.md`)
## 2. Trailblazers with Erica Wenger: Arielle Zuckerberg, "come for the name, stay for the energy"
**Permitted Short:** `s-f59MpBZtk`, 0:44, 2,724 views (#1 of their last 42 Shorts; their median is 670, so 4x). 113K subscribers.
**Source episode:** `vNo3P5pDJB8`, 9,510 views.
**Their condition:** credit the show and link their YouTube and Instagram (@thetrailblazerspod, hosted by @erica_wenger).

**Their Short (frames):**
- It is well produced: a sponsor strip on top, bold two-tone captions, and real photos (the family photo with Mark, a childhood photo, the Breakthrough Prize red carpet).
- Its weak point is the open. It starts mid-sentence on "because of my last name" and never says WHO she is: the name only lands at 0:21 ("and I was a Zuckerberg").

**Ours (main = their Short's own exchange and closing line, opened with a story from the episode):**
- Erica: "Your sister worked for Mark." / "Yes." / "But you never did. Why?"
- Arielle: "I'm a Nepo baby, right? ... that's a little too much", then "people would just always see me as like the boss's little sister. I just didn't want that."
- Then their Short's own exchange (the "if you were Ariel Smith, it's a no" line) and its own close: "I got my foot in the door with these things in my life that I didn't necessarily choose myself. And then the way I show up is under my control."
- **Stranger reads:**
  - Their structure alone (with the "I'm a Nepo baby" hook) scored 4/10: "polite, no stakes".
  - The story-only cut (B) scored 6/10.
  - This mix wasn't read separately.
  - Both reads found "these things or realities" vague, so "or realities" is cut.
- **Card source:** "I'm the younger sister" (20:38) and "people would just always see me as like the boss's little sister" (21:42), both in the episode.
- **Facts:** Mark Zuckerberg was TIME Person of the Year 2010, and The Social Network came out in Oct 2010 (variant B only). "VC" means General Partner at Long Journey Ventures (the episode intro).
- **Speakers in A:** the hook's "Yes." sits in Arielle's pitch range (177 Hz) and the questions in Erica's (200-308 Hz). "You also have the last name already ..." (21:37) measures 184 Hz, in between; "Yeah." answers it from the other chair. Picture sections 20:05-20:20 and 21:35-21:55 are queued.
- **Speakers in the exchange (A; picture, 480p sections, camera cuts land on the word timings to the second):** Erica asks (17:37-17:44). Arielle, laughing in her close-up, says "No one's ever said it like that head on, luckily." Erica, back on camera, says "They're like, if you were Ariel Smith, it's a no. Because you're Ariel Zuckerberg, I will take one call." Arielle answers. It's a real back-and-forth, and Arielle's line keeps it honest: nobody actually said it to her.
- **Dropped:** the "Everyone has something ... yeah, what you have, because that's going to get you in the door" ending.
  - The episode transcript heard "Rock with what you have", but a tight re-read and a wav2vec2 fit both hear "yeah, what you have" (CTC loss 133 vs 191 for "rock with").
  - The picture shows it's Erica's line, not Arielle's (17:43-17:51 is on Erica).
- **Audio:** a hot master (decoded peaks reach 0 dBFS); speech -7 to -11 dBFS; the floor in true pauses is about -41 dBFS, with no music bed under the voice.

- **Their Instagram reel of the same moment (likely, by caption):** DgIo8jPgNAr (11-24), 36.4K views against a 4,355 Reels median, so 8x their usual. The topic works there; ours adds the who in the first second.

## Sources
| What | ID / file | Notes |
|---|---|---|
| Their permitted Short | `s-f59MpBZtk` → `research/onyx-samples-1209/trailblazers/s-f59MpBZtk/raw/` | 608x1080; the BEFORE in the review |
| Source episode | `vNo3P5pDJB8` → `research/onyx-samples-1209/trailblazers/vNo3P5pDJB8/raw/` (audio) + `transcript/words.json` | the HQ video sections are still to be pulled |
| Research log | `research/onyx-samples-1209/NOTES.md`, `research/onyx-samples-1209/SEQUENCES-2026-12-09.md`, `research/onyx-samples-1209/IG-PROOF-1209.md`, `research/onyx-samples-1209/beat_proof.json` | |

## Pull log (build session, 2026-12-09)
| File | Source | What | Size |
|---|---|---|---|
| `raw/dl/vNo3P5pDJB8_1048.mkv` | YouTube `vNo3P5pDJB8`, `--download-sections *1048-1126`, H.264 1080p (itag 137/270) + m4a 140 | the exchange (17:37-17:55) and the button (18:32-18:42), with padding | 80.05 s, 18,571,243 B (measured) |
| `raw/dl/vNo3P5pDJB8_1200.mkv` | same call, `*1200-1318` | the hook (20:06-20:18), beats 2 and 3 (21:01-21:54), and the speaker checks at 20:05-20:20 and 21:35-21:55 | 121.89 s, 26,221,620 B (measured) |

One yt-dlp call through `projects/_onyx-batch2-2026-10/pace.sh youtube` (`work/pull_hq.sh`, log `raw/dl/pull.log`). The voice is NOT taken from these: it comes from `research/onyx-samples-1209/trailblazers/vNo3P5pDJB8/raw/vNo3P5pDJB8.mkv` (the transcript's own source, opus 251).

## Build rules (read the owners; this is only the pointer list)
- `presets/youtube-shorts/onyx-samples/PLAYBOOK.md` and `LESSONS.md` § Standing rules. The Instagram look is `presets/youtube-shorts/onyx-samples/README.md`; the YouTube look is `presets/youtube-shorts/onyx-samples-youtube/README.md`.
- Format:
  - native frame rate, no Topaz, no 60 fps;
  - static audio chain (voice-gain.py → -6 dBFS limiter);
  - denoise the hiss with a fixed profile, never afftdn;
  - no music bed (Affan picks the song);
  - one crisp, refined Epidemic SFX per graphic entrance;
  - censor sensitive words.
- Captions: whole ~4-word lines with a subtle rise, just below the lips; only ! ? and quotes as punctuation; captions from frame 1.
- Hook: the claim only (no credit line under 0-3 s).
- Faces:
  - no washed-out faces;
  - the head steady across same-camera cuts;
  - face cam ≤ ~4 s without an overlay;
  - overlay edges land on a V1 cut.
- Gates:
  - A/V sync gate on every version (lips, speech, captions);
  - main checks frames from the EXPORTED final before Affan sees anything.
- Work in silence: no audio playback, ffmpeg measurement only.
- In the BRIEF, write what this sample does better than the last one (every video beats the last), and keep a teardown table: their Short vs ours.
- No CTA and no Onyx branding in the sample.


## Build log (cut), 2026-12-09
- **Raws:** `raw/tb-a.mkv` = section 1048-1126 (RAW_T0 1046.0097), `raw/tb-b.mkv` = section 1200-1318 (RAW_T0 1196.1597): the HQ H.264 picture (stream copy) + the EPISODE's own opus audio cut at T0 (the transcript's source; xcorr corr 0.976-0.999 at three points per section, no drift). The sections' own AAC audio is not used.
- **Lip check** (picture vs voice, visual mouth strips, `work/frames/`): in sync within 1-2 frames (mouth opens 1208.167-1208.20, lip noise 1208.17, loud onset 1208.23). The lip-motion probe is biased +100..+267 ms on this footage (same bias on their own Short), so it was not used as a gate.
- **Speakers confirmed on the picture:** hook = Erica asks (close-up 1206.5-1208.04), "Yes." = Arielle (cut to her at 1208.038), "But you never did." = Erica's voice over Arielle's reaction shot (1208.04-1209.5), "Why did you decide..." = Erica (1216.447+); "You also have the last name already..." (~1297-1301) = Erica, "Yeah." = Arielle after the cut at 1301.899; the exchange 17:37-17:55 as before.
- **Edges:** hand-measured on the 5 ms RMS envelope (LF + >3 kHz, `work/cut/trace2.py`), then every edge read back with faster-whisper per segment ALONE from its raw (`work/asr/segs_*.json`). The read-back caught 4 edge errors the envelope had not: beat 5a started on "you know," (WhisperX's stamp was right, my envelope edge was 0.33 s early), beat 2 ended on a "yeah" backchannel, beat 4b's first words need the frame BEFORE the snapped one, the 3a/3b joint needed 0.28 s of room tone (butted, the plain decoder read "So interesting"; the prompted read is clean). splice.sh runs the audio 15 ms past an out edge (crossfade tail), so every out edge was checked against the next sound's onset. Every pinned frame carries its reason in spans.json.
- **Beat 4b picture:** Arielle's "No one's ever..." starts at 1066.03 on the WIDE two-shot; her close-up comes at 1066.363 (0.31 s of wide). Beat 2's last 3.75 s (1266.296-1270.05) is also the wide. Both looks must show those spans as a real wide (or a tight crop on her), decided in the plan.
- **Audio:** the master is hot (decoded peaks 0 dBFS), `voice-gain.py` measured **0 dB** (kept speech already -17 LUFS pre-limiter); the limiter pinned 0.14 % at 0 dB (156 events) so AMPLIFY_DB **-2** (0.105 %, 153 events: the peaks are the laughs, the override barely helps). Room floor about -40 dBFS in the gaps, so `denoise_voice.py --db 12` ran once (`work/audio/final/verify_denoise.log`: length EXACT, lag 0, speech frames -0.05 dB median, steady floor p20 -36.7 -> -43.3). audio-qa flags 2 joint "clicks" (26.13 s = a laugh-burst onset after silence, ramp widened to 30 ms; 37.94 s = fricative to fricative) and one 8 dB "hole" at 2.74 s (the decay of "Yes." into the room floor): reviewed, not defects.
- **Caption words** (`work/cut/align_words.py`, per-segment alignment on the final cut): 156 words, 0.02-0.04 s words and low scores at laughs; the builders' A/V sync gate re-checks every caption start against the voice.

## Cut re-close (2026-12-09, after the advisor's read), what changed in the inputs both looks inherit
- **Caption words** are now `work/cut/patch_words.py` -> `outputs/<job>.transcript.json` (155 words): CTC per-segment alignment, with 3a "And then I think" and 3b "I just didn't want that." re-set from the splice stamps and the final voice's own 40 ms envelope (CTC had squeezed 3b into 0.6 s; speech runs 17.88-19.36), and 5b's "that" dropped. Tool: `work/cut/word_triangulate.py` (ctc vs stamps vs faster-whisper): CTC and the stamps agree within 20 ms on every other word; faster-whisper's word starts run ~0.15 s early everywhere, so they were not used as a time source.
- **Departures from the approved text (all measured; Affan can overrule any of them):** (1) "yeah," is captioned in 4b ("... head on, yeah, luckily"): it is Arielle's own word, f0 ~195 Hz. (2) "is, is under my control": the first "is" is cut, the audio says "is under my control" (CTC 22.25 vs 62.87). (3) "in my life that I didn't necessarily choose myself": the cut audio has NO "that" (CTC 25.0 without vs 64.6 with it; faster-whisper never writes it), so the caption drops it. (4) Runtime 42.68 s vs the sequence's "about 39.2 s" (past the shared ~2 s tolerance): the pauses are kept as spoken; "tighten pauses" is available as a switch if Affan wants 40 s.
- **Open, for Affan (4b's first word):** Arielle opens her reply laughing, so the first ~0.4 s is a laugh-covered mumble. The approved caption is "No one's ever said it like that head on, yeah, luckily." Three faster-whisper reads of the shipped voice hear "Has anyone ever said it like that head on?" / just "Ever said it ..."; WhisperX on the episode and one CTC window hear "No one's"; a clean CTC window ranks "has anyone" and "no one's" within noise. The sense fits "No one's ... luckily" (the next camera cut to Erica lands on her "They're like"), so the build keeps the approved wording. Their own Short (s-f59MpBZtk) does NOT contain this exchange (it is only the 'because of my last name ... under my control' monologue), so it cannot settle the word.
- **4b in-edge click:** audio-qa flagged a jump at 26.13 s. The source has the same jump (max sample step 1.02 at 1066.049 in the episode audio, hot master clipping at a laugh onset; the final shows it at 0.60 after the -2 dB gain and the limiter), so it is the master, not the splice. Edge 1066.0297 stays.
- **Read-back of what ships** (`work/asr/ship_dn.json`, faster-whisper on `voice.dn.wav`, full + joint slices): every segment reads clean except 4b's first word and 3b in the whole-file plain pass ("So interesting"; the 3b slice reads "I just didn't want that." plain and prompted).

## Catalog pass (CLAUDE.md rule 5, 2026-12-09)
Read `research/effects-catalog/CATALOG.md` (all 8 channel tables headings, the by-beat map, FX-81) and the Onyx kits' own vocabularies; the catalog is long-form documentary craft, so only the moves that survive a 43 s Short are taken:
- **Used:** FX-13 Depth-Sandwich Type (= the IG kit's `behind`: NEPO BABY behind her head, then the payoff), FX-23 Pointer Tag (= `reticle` on the wide two-shot, a real use of a wide), FX-42 Kin Tag (the family hub in the YT hook panel: MARK / her sister worked for him / ARIELLE never did), FX-39 Source Handle Tag (the host's lower-third), FX-27 Red Word Quote and FX-18 Karaoke Leader Quote (the Ariel Smith / Zuckerberg NO vs ONE CALL compare), FX-37 Ghost Dissolve (the IG ghost tag), FX-58 Speaker-Coded Subs (YT captions coloured by speaker).
- **Not used (and why):** the map, paper and archive families (no places, no documents in this story), FX-81 stepped motion (Onyx kits own their motion language).
- **Last videos leaned on:** the gold-window IG look (prithvi v2/v3), split-screen MG panels (tyso v4/v5, capitalism). This one uses the kit's `behind` and `reticle` on a real wide shot, which neither of those did.

## What is better than the last one (every video beats the last, 2026-12-09)
1. **The who-line lands in the first second.** Their Short never says who she is until 0:21; ours puts "Arielle Zuckerberg, Mark Zuckerberg's little sister" on screen on the word "Mark" (1.0 s).
2. **Every cut edge is proved by a read-back** (12 edges, per-segment ASR + 5 ms envelope + CTC), and the caption words come from three-way agreement (CTC, stamps, envelope), not one aligner.
3. **The wide two-shot is used, not hidden:** the real wide (beat 2, 3.7 s) is shown as a framed wide with a pointer tag instead of a soft 2.3x crop of a 100 px face.
4. **SFX by measurement:** a fresh Epidemic pull for this job, each cue levelled against the voice beside it (the lock), chosen by trial, not by file name.

## Credit note for the upload description (their condition: credit the show, link their YouTube and Instagram)
> Source: Trailblazers with Erica Wenger (episode "Arielle Zuckerberg", https://www.youtube.com/watch?v=vNo3P5pDJB8). Subscribe: https://www.youtube.com/@thetrailblazerspod · Instagram: @thetrailblazerspod · host Erica Wenger @erica_wenger (instagram.com/erica_wenger).
(The channel URL is from their Short's own metadata, `research/onyx-samples-1209/trailblazers/s-f59MpBZtk/s-f59MpBZtk.info.json`; the Instagram handles are Affan's task note. Nothing is posted by this session.)

## SFX pull log (build session, 2026-12-09): fresh Epidemic pull, the Onyx SFX lock
Pulled through the Epidemic Sound MCP (SearchSoundEffects + DownloadSoundEffect, WAV), saved in `sfx/_downloads/<id8>_<slug>.wav`; nothing copied from an earlier job. Slices (HP 150 Hz x2, onset -> crest +0.20 s, 0.13 s quarter-sine fade, peak -1 dBFS) are in `sfx/crisp/`, the lock measurement in `sfx/crisp/slices.json` (13 passed / 12 takes), made by `work/sfx_slices.py`. Final mix: `work/final_mix.py` (levels via the tyso `levels.py`: >= 19.5 dB under the voice by the 50 ms measure, phone band >= -20).
| id8 | Epidemic title | size class | bytes |
|---|---|---|---|
| e62847da | Whoosh, Soft, Short 02 | chip | 476,612 |
| a48476fb | Whoosh, Soft, Short 03 | chip | 654,404 |
| 26a581b9 | Cloth, Movement, Fast 02 | chip | 389,998 |
| 4e9f7218 | Cloth, Movement, Fast 04 | chip | 995,188 |
| 7b34345f | Cloth, Handle, Grab, Fast | chip | 237,790 |
| f7461a2e | Fight, Cloth, Arm Whoosh, Clean | chip | 792,160 |
| ec69ae2b | Cloth, Handle, Shorts, Throw | chip | 248,936 |
| 61fa6548 | Swooshes, Swish, Short, Classic, Noise, Filter, Dry | card | 387,252 |
| 9b882c68 | Swooshes, Swish, Short, Curtains | card | 345,762 |
| 58c05c01 | Swooshes, Swish, Short, Bag | card | 691,356 |
| a431e734 | Swooshes, Swish, Short, Swing Branch 01 | card | 172,968 |
| c406a00b | Swooshes, Whoosh, Designed, Generic, Air | card | 314,522 |
| 93505bfe | Swooshes, Swish, Short, Bright, Fast, Flyby | card | 571,786 |
| 6a3cac7d | Swooshes, Swish, Short, Office Style 02 | card | 345,768 |
| 073cf199 | Designed, Whoosh, Soft Airy | scene | 519,420 |
| c52cf22f | Swooshes, Whoosh, Designed, Swoosh, Light | scene | 851,366 |
| 72d49db7 | Swooshes, Whoosh, Designed, Swoosh, Wide | scene | 669,914 |

**Second pull (2026-12-09, same session):** the first 17 files gave only 5 sources that pass the phone floor (full gap <= -19.5 dB AND phone gap >= -20 dB) at this job's entrances; the lock needs >= 1 distinct take per 2 cues. 14 more files, found with SearchSimilarToSoundEffect from the passers, downloaded the same way (all in `sfx/_downloads/`); slicer result after both pulls: 27 slices pass from 23 takes.
| id8 | Epidemic title | size class | bytes |
|---|---|---|---|
| b1fb2fcb | Swooshes, Whoosh, Designed, Generic, Wide | card | 241,970 |
| f48a88f1 | Swooshes, Swish, Stick, Bendy, Whoosh, Air, Fast 03 | chip | 211,752 |
| f50b2cde | Swooshes, Swish, Stick, Bendy, Whoosh, Air, Fast 04 | chip | 228,456 |
| b7c25d77 | Swooshes, Swish, Stick, Bendy, Whoosh, Air, Fast 01 | chip | 154,728 |
| ef05c775 | Swooshes, Swish, Stick, Bamboo, Swoosh, Through Air 01 | chip | 164,404 |
| fa77255b | Swooshes, Swish, Stick, Whip, Swoosh, Air Swipe | chip | 68,312 |
| 3f1dd139 | Swooshes, Swish, Cane, Whoosh Through Air, Whip, Fast | card | 1,303,820 |
| e4d0b779 | Swooshes, Swish, Bamboo Stick, Swing, Whoosh, Air | card | 994,030 |
| 19214cf7 | Swooshes, Swish, Knife, Swing, Swipe Air, Whoosh, Slash | card | 1,577,764 |
| 970df3ed | Swooshes, Swish, Rope, Thin, Swish, Swoosh, Single Whip | card | 1,327,252 |
| 34ccce99 | Swooshes, Swish, Rope, Thick, Swoosh, Single Whip | card | 945,382 |
| afbc5dcb | Cloth, Handle, Foley Set Fabric, Shirt, Grab 01 | chip | 1,214,210 |
| aabad4e3 | Cloth, Handle, Foley Set Fabric, Shirt, Grab 02 | chip | 1,191,182 |
| 37e4d801 | Cloth, Handle, Foley Set Synthetic Jacket, Grab 01 | chip | 2,519,964 |

## Build log (Instagram look), 2026-12-09
- Spec `ig/build_spec.py` -> `ig/spec.json`; build `presets/youtube-shorts/onyx-samples/kit/ig_build.py` through `work/retry_build.sh` (the box is shared: commit headroom dropped to 5-9 GB and numpy / the mix died of MemoryError twice; the wrapper waits and retries). Native 29.97 fps (`output_fps`), no Topaz. Frame = `square` (980x980 at x50, y470), captions `reveal: dim`, one constant caption base at y1000.
- Versions: v1 (restate gate FAIL: the notify and compare cards repeated their captions) -> v2 (cards reworded with new words, PASS) -> v3 (full-size frame review: titlecard moved to the top, notify / compare cards pulled to x=60 off Erica's hair, FOOT IN THE DOOR lifted to 32 % hidden) -> v4 (slots gate: the Erica and the returning Arielle lower-thirds parked in the top bar, top-bar share 7 % -> 18 %; PASS) -> **v5** (NEPO BABY lifted from 41 % to 18 % hidden behind Arielle's head so the word reads; `ig_qa` ALL PASS). Then **v6** (head-lock pump fixed) and **v7** (cold-read fix round) = the shipped IG sample.
- Cards: hook bar; lower3 Arielle (1.34) + again (38.0, top bar); behind NEPO BABY (4.45); reticle THE HOST (8.9); titlecard HER BROTHER / Mark Zuckerberg / TIME Person of the Year 2010 (10.31); lower3 Mark (15.82); chapter THE NAME (19.39); lower3 Erica Wenger / Host / @erica_wenger (20.25, top bar); notify widget "Call request / From a Zuckerberg" (23.59); compare "A stranger turned down" vs "Her a yes" (30.56); behind FOOT IN THE DOOR (35.29); 2 light leaks on the real wide cuts. 3.7 events per 10 s.
- Sound: the Onyx SFX lock, measured. 12 cues (one per card entrance; leaks, stamps, cuts silent) levelled by `work/final_mix.py` from `sfx/crisp/slices.json` (27 slices from 23 fresh Epidemic takes, 9 distinct sources over 12 cues, max reuse 2, no back-to-back repeat, every cue >= 19.5 dB under the voice with phone band >= -20). The custom mix replaces the kit's own `ig/work/mix.wav`; master -12.0 LUFS, true peak -3.3 dBTP. No music bed.
- Departures from the approved sequence (all measured, listed in the report): runtime 42.7 s vs "about 39.2 s"; Arielle's "yeah," is kept before "luckily" (captioned); her stutter "is, is" has the first "is" cut; "No one's" kept where the ASR heard "Has anyone".
- Notes left standing (NOTE, not FAIL): the longest stretch without a designed sound is 5.3 s from 10.55 s (the Mark titlecard to the chapter; a deliberate quiet beat); top-bar share 18 % (target 25 % or empty by choice).

## Teardown: their Short vs ours (measured, `review-ba/analysis/analysis-facts.json`, `ba.json` `their.facts`)
| | Their Short `s-f59MpBZtk` | Ours (both looks) |
|---|---|---|
| Title / views | "What It's Like Being a Zuckerberg in Silicon Valley!" - 2,724 views on 2026-12-09 (info.json), #1 of their last 42 Shorts, page median 670 (4.07x), 113K subs | (same episode, new package) |
| Length | 43.71 s, 608x1080 at 30 fps (AV1) | 42.676 s, 1279 frames at 29.97 (native) |
| Open | Starts mid-sentence ("because of my last name"); her name is first SAID at 21.6 s; no name card in 44 frames | Erica's question ("Your sister worked for Mark. But you never did. Why?"), then "I'm a Nepo baby"; name tag at 1.34 s |
| Voices | Arielle only (and cutaways); the host never appears | Both on camera, the host named at 20.25 s |
| Editing | avg shot 1.62 s, 26 whole-frame cuts, real photo cutaways (group, stage, red carpet, childhood), two-tone captions, sponsor strip across the top | 12 designed cards (3 name tags, titlecard for the brother, chapter, widget, compare, two words behind her head), captions on every word, 2 light leaks |
| End | Speech runs to the last frame (their own close, "and stay for the energy in their way of being.") | Ends on her own button, "and then the way I show up is under my control" (40.57-42.68 s) |
| Their audio (measured) | -7.5 LUFS, true peak +1.0 dBTP | -12.0 LUFS, true peak <= -1 dBTP; fixed-profile denoise; Onyx SFX lock |

## Build log (YouTube look), 2026-12-09/10
- Spec `yt/build_spec.py` -> `yt/spec.json`; build `presets/youtube-shorts/onyx-samples-youtube/kit/yt_build.py` through `work/retry_build.sh` (same shared-box wrapper). Native 29.97 fps. 18 shots: SPLIT (speaker top, opaque MG panel below the seam y1092) where a panel carries the idea, full-height A shots for the close-ups, FIT for the two wides (the Mark card rises on the first). Whip transitions are silent. Captions: Anton ALL-CAPS on the seam, 56 chunks, Erica white -> red wipe, Arielle yellow; wipes only on sentence- or clause-final chunks, never two in a row; every one of the 155 words shown once in order (checked word by word against the canonical transcript). Watermark TRAILBLAZERS under the captions.
- Six panels built with `yt/mg/build_mg.py` (HyperFrames, opaque mp4s at exact frame counts, content kept inside y 200-1620): `mg_hook` (MARK ZUCKERBERG'S LITTLE SISTER chain, her company crossed off), `mg_nepo` (HER OWN WORDS + NEPO BABY stamp), `mg_boss` (THE BOSS + THE BOSS'S LITTLE SISTER), `mg_name` (the someone/ "I know your last name" chat), `mg_call` (the incoming-call card, DECLINE vs ACCEPT, "A stranger turned down" -> a yes), `mg_door` (FOOT IN THE DOOR, a door opening).
- Sound: 13 cues after the fix round, from the same fresh Epidemic pull (9 distinct takes, max reuse 2, none back to back), measured take selection by `work/final_mix.py`; every cue >= 19.5 dB under the voice, phone band >= -20. Master -12.0 LUFS, true peak -3.5 dBTP, AAC 262 kbps. No music.
- Versions: v1 (first full render, frame review) -> v2 (sponsor strip kept out of the last A shot with `z0 1.16`; a free cut moved to f198 so it sits on a caption change; mg_nepo 73 frames) -> v3 (QC pass, see the next bullet) -> **v4** (cold-read fix round, see the end).
- **QC pass finding (both looks): the engine's chained head lock pumped the zoom at the same-camera jump cuts.** Measured by template-matching the window picture against the base: IG zoom k went 0.98 -> 1.10 at 529, 1.20 -> 1.04 at 1137, 1.04 -> 0.89 at 1216 (and the zoomed-out take showed the episode's burned-in sponsor strip at the window bottom); YT y18 head 200 -> 270 px at 1247. The base head is the same size everywhere (face box h 283-297 px): the lock was reading eye spacing, which changes with a head turn. Fix at the source: `head_chain_scale: false` in both specs, then IG v6 and YT v3 rebuilt; k is now 1.04 on every IG frame pair around all five joints, and the YT head stays pinned across 1247. Written to LESSONS.md.
- Standing NOTEs (not defects): YT caption chunks hold through the speaker's pauses (a chunk starts when the previous one ends, so 120-285 ms before its first word is spoken); sfx gap 5.3 s from 10.55 s (IG); top bar 18 % (IG).
- A/V sync gate (both finals, measured): audio vs `voice.dn.wav` cross-correlation offset 0.00 ms, audio and video both 42.676 s, 1279 frames = the base cut's 1279; IG `ig_qa` PASS; the review's `qc_ba` ALL PASS (ours section +0.4 ms, picture frame match offset 0).

## Opus cold read (2026-12-10) and the one fix round
One Opus reviewer, defects only, read the files cold. No blockers; 6 should-fix, 4 nits. Fixed at the source (IG v7, YT v4, review rebuilt):
1. **Name:** the ASR wrote "Ariel" (she is Arielle) in two caption words and two YT call cards. Canonical transcript corrected + `corrections.local.json`.
2. **IG compare card stated Erica's hypothetical as fact** ("A stranger turned down / Her a yes") -> "Say, a stranger: turned down / Say, it's her: a yes".
4+5. **YT face-only 4.9 s and 2.8 graphics per 10 s:** the "SOMEONE" bubble now enters at 19.63 s (was 20.53, an empty panel before it) and her name tag returns on the A shot at 16.2 s (ARIELLE ZUCKERBERG / VENTURE CAPITALIST) with one more cue: 13 entrances, 3.0 per 10 s.
7. YT node change overlap (3-4 frames) -> the new line starts after the old one leaves. 8. IG reticle crosshair across her chin -> `cross: false`. 10. Review tag "SIDE BY SIDE" -> "THE TWO CALLS, COMPARED".
Left as they are, on purpose: 3 (YT head size differs between a split panel and a full shot: that is the look's own layout change, behind a whip; the same-camera joints are pinned), 6 (the IG kit's locked small mono type: 26 px credit, mono role lines, README § finish), 9 (the review kit keeps its credit header over the AFTER half in every review).
- **Final advisor pass (2026-12-10).** Item 3 (YT head larger when a split panel gives way to a full shot of the same speaker: frames 198, 470, 650, 1216, whipped) was checked against the rules ("no punch-in / no whip on the same camera", "head steady across cuts") and the benchmark: the MFM sample Affan called perfect makes the same split-to-full switch on one speaker (its frame 718). No kit line exempts it in words, so it is the FIRST open item in the report; the change if he wants it: zoom the split panels' faces to the full shots' head size, one YT rebuild.
- Checks on the shipped files: camera cuts land on the same frame as the base cut (IG 39, 79, 886; YT 39, 79, 783, 793); 155/155 caption words, no "Ariel"; SFX list has 13 cues (16.20 and 19.68 in, none at the old 20.53); 1 fps sheets and a mouth strip at 40.6 s (`work/qa/`) clean. The aligner's own approved text now spells "Arielle" (`work/cut/align_words.py`), so a re-run cannot bring "Ariel" back.
