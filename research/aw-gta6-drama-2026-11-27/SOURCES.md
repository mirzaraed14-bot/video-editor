# SOURCES: every clip on disk (27 Nov 2026)

All in `research/aw-gta6-drama-2026-11-27/src/`, pulled through `pace.sh youtube` (sections ≤ 2 min, one at a time, no cookies; log `dl.log`).
No block, 403 or 429. Views from the YouTube Data API on 27 Nov. Transcripts: `asr/<name>.txt` (WhisperX large-v3). Loudness: ebur128 on the
used span (no playback). Frames looked at: `proof/*.jpg` (contact sheets per file + `proof/beats_sheet.jpg` at the used spans).
Note: `--force-keyframes-at-cuts` re-encodes each section once (libx264 default); the build may re-pull without it for a lossless span.

## Used in the A2 sequence
| Beat | File | Source URL | In-out in source | Views | Video / audio | Used span in file | LUFS (span) | Frame check |
|---|---|---|---|---|---|---|---|---|
| 1 | `pipework_mandy_4k_mezz_gyGEkYIcpYY.mov` (mezzanine: AV1 4K native → H.264 crf 12 + PCM; native kept as `_native_av1_pipework.mkv.keep`) | https://www.youtube.com/watch?v=gyGEkYIcpYY (GTA Series Videos, "GTA 6 Mission #7 - Pipework", PS5 4K, no commentary) | 2:26-3:12 | 1.30M | 3840x2160 30 fps; PCM | ~6.0-9.2 (Mandy at her door) | -23.0 | `proof/sheet_mandy_4k_crop916.jpg`: a centred 1215x2160 crop holds Mandy; channel logo top-right falls outside the crop; in-game subtitles bottom (keep or crop above) |
| 2 | `lexie_reveal_own_JSJwQthWrZs.mp4` | https://www.youtube.com/watch?v=JSJwQthWrZs (her own Short "Hi I'm Mandy!") | full 13.5 s | 196K | 1080x1920 29.97; opus | 3.3-11.0 | -18.4 (0-11.1) | `proof/sheet_lexie_reveal.jpg` + `proof/face_crops_1to1.jpg`: native 9:16, sharp face; HER OWN burned-in text "Surprise! I'm in GTA 6" at the top all through, and a Mandy picture inset ~7-10 s (crop or cover in the build); audio Opus: PCM copy `lexie_reveal_own_JSJwQthWrZs.pcm.mov` |
| 3 | `hasan_vod_clean_88TNr9C8oEE.mp4` | https://www.youtube.com/watch?v=88TNr9C8oEE (HasanAbi, "MANDY FROM GTA 6 IS WOKE", VOD) | 0:00-2:00 | 355K | 1920x1080 60; aac | ~89.5-96.0 | -17.6 | `proof/beats_sheet.jpg` r1 c1-2: both faces sharp, no burned captions; his own handle bar at the bottom (his branding) |
| 4 | `asmon_mandy_b_j2TinDauTEI.mp4` | https://www.youtube.com/watch?v=j2TinDauTEI (Asmongold Clips, "Rockstar is f*cked..") | 2:00-3:37 | 4.04M | 1920x1080 60; aac | 20.3-29.7 | -15.5 | `beats_sheet` r1 c3, r2 c1-2: her video sits on an Instagram post page (~420 px wide in 1920 = SOFT at 9:16, needs zoom-out on blurred fill or a box); **must blur**: her handle + commenters' names on the page, and Asmongold's chat column. Asmongold cam top-left is clean |
| 5 | same | same | same | | | 54.3-57.3 | -15.9 | Asmongold cam; chat to blur |
| 6-8 | `hasan_ai_answer_Ze1zg4zjHIc.mp4` | https://www.youtube.com/watch?v=Ze1zg4zjHIc (Hasanabi Productions, "Asmongold Has A MELTDOWN After Hasan Had On Mandy From GTA 6": a self-described FAN channel, 351K subs, NOT Hasan's own; first-party = his 24 Nov Twitch VOD, not pulled) | 4:30-6:30 | 308K | 1920x1080 60; aac | 35.8-52.6 (Asmongold); 63.1-77.1 (Hasan) | -22.0 / -18.0 | `beats_sheet` r2 c3, r3: Asmongold's stream window (~1000x900 px usable) with Hasan's cam inset bottom-right; Hasan's cam large later. **Blur** the chat columns and chat banner; crop off the Instagram tiles at the left of Hasan's frame (they show her posts and handle) |

## Pulled, not in A2 (backup, proof, or other variants)
| File | Source | In-out | Views | Video | What it holds |
|---|---|---|---|---|---|
| `hasan_lexie_stream_MidvNswUJ5A.mp4` | https://www.youtube.com/watch?v=MidvNswUJ5A (HasanAbi Short, "Mandy from GTA 6 is a fan of Hasan") | full 1:59 | 1.02M | 1080x1920 30 | "super woke" at 24-28 with BURNED-IN captions (backup for beat 3) |
| `asmon_mandy_a_j2TinDauTEI.mp4` | `j2TinDauTEI` | 0:00-2:00 | 4.04M | 1920x1080 60 | her reveal as aired; Hasan clip; the dated TikTok compilation (contains off-limits items: see FACTS § D) |
| `asmon_writer_a/_b_6MpLA3N8a6Q.mp4` | https://www.youtube.com/watch?v=6MpLA3N8a6Q (Asmongold Clips, "This explains everything about GTA 6..") | 0:00-2:00, 2:00-3:37 | 2.45M | 1920x1080 60 | Asmongold reads the writer claim (D13), the join (D14), Hasan "That is a work of fiction" (D15): variants B / C |
| `xqc_mandy_a/_b_mR3d7Z74HcM.mp4` | https://www.youtube.com/watch?v=mR3d7Z74HcM (xQc Clips) | 0:00-1:55, 1:55-3:09 | 189K | 1920x1080 60 | xQc watching Asmongold's Kick clip; Asmongold's "tone it down to play Mandy" (D6); xQc says little of his own |
| `locator_hasan_pushback_gXxoV8CzQ1Y.mp4` | https://www.youtube.com/watch?v=gXxoV8CzQ1Y (BothSidesClips, third-party re-cut, burned captions) | full | 2.3K | 1080x1920 30 | LOCATOR only: Hasan's "truly psychotic" / "just enjoy the game"; never used as footage |
| `hasan_ai_answer_pre_Ze1zg4zjHIc.mp4` | `Ze1zg4zjHIc` | 2:30-4:30 | 308K | 1920x1080 60 | Hasan "why does this kind of stuff trigger this man"; Asmongold "she's right for the wrong reason" (context for beat 6) |
| `pipework_a/_b_gyGEkYIcpYY.mp4` | `gyGEkYIcpYY` | 0:00-2:00, 2:00-4:00 | 1.30M | 1920x1080 30 (avc1 max) | the drive to Mandy's; the sink; 1080p (beat 1 uses the 4K mezzanine) |

## Not pulled (named for the build)
- **Writer variant B graphics:** rebuild the post title and lines verbatim as cards (FACTS B5). Never show the blog's name/URL or her photo;
  show the X posts (Cheetos 707K, Culture Vex 2.1M) with handles of the posters only (public news/drama accounts), her name in text only.
- **"Tone it down to play Mandy" (D6):** first-party = Asmongold's Kick VOD / ReckedClips' X clip (post id not captured). Pull from X (one at a
  time, no cookies) only if the build wants that line; otherwise it stays out.
- **Hasan "truly psychotic":** first-party spot not found in `Ze1zg4zjHIc` 2:30-6:30; candidates: `Ze1zg4zjHIc` 6:30-12:28 (a comment cites
  11:42 on the AI point) or `ZJEt3Ytz6a4` ~8:50.
- Her old clips themselves (her TikTok / Instagram posts): read-only per the brief; footage comes only as aired by Asmongold.
- `E:\Bullshit Folder` searched first: no matching file (only an unrelated `gta-6-mandy-scene.webp` still).

## Full-size checks (1:1, `proof/face_crops_1to1.jpg`)
Her reveal and Hasan's VOD: sharp. Mandy (4K crop): clean, dim interior. Asmongold and Hasan in the fan upload: usable, mild softness on
Asmongold (a stream inside a stream). Her old clip (beat 4): her face is ~250 px tall at 1:1 inside the Instagram page = SOFT; her handle and
commenters' names sit right beside it (blur). Speaker check: `proof/who_speaks.jpg` (Asmongold at 45.9, Hasan's cam from 46.4 and at 59.5-64).

## Quality gate summary
- Sharp: beats 1, 2, 3, 6-8 (1080p+ native faces; 4K game).
- **Soft: beat 4** (her video ~420 px wide inside Asmongold's 1080p screen). It needs the anchor test against the Prince ABC panel (PITCH-CHECKLIST
  § 2) in the build; fallback = a box on blurred fill, not full-frame.
- No promo frames at the used spans (mid-stream picks, edges checked on the sheets); no minors on frame; plays from Pakistan (all fetched here).
- Audio: speech -15.5 to -23 LUFS, no music under the voice at the used spans except low game audio in beat 1.

## Writer pass (27 Nov, after Affan picked the writer video): files for PITCH-writer.md W2
| Beat | File | Source | Views | Video | Used span | Notes |
|---|---|---|---|---|---|---|
| 1-3 | `asmon_writer_a_6MpLA3N8a6Q.mp4` | https://www.youtube.com/watch?v=6MpLA3N8a6Q (Asmongold Clips: "official… owned by Asmongold", 1.9M subs) | 2.52M | 1920x1080 60 | 0.49-2.19 + 4.81-12.54; 17.24-19.10; 30.91-38.09 | his cam bottom-left ~560x410 px (box, not full-frame); her PHOTO and a personal-account screenshot are on screen beside him: cover them; chat right: blur |
| 4-6 | `lucia_intro_4k_mezz_67bMQXpy0As.mov` (AV1 4K native → H.264 crf 12 + PCM; native `_native_av1_intro_67bMQXpy0As.mkv`) | https://www.youtube.com/watch?v=67bMQXpy0As (GTA Series Videos, "Opening Intro & Theme Song", PS5 4K) | 1.20M | 3840x2160 | Lucia's arrest scene ~60-120 s | a channel logo top-right (outside a centred 9:16 crop); in-game subtitles bottom; opening-credit names appear over some shots: pick shots without them |
| cards | `archive_raw/dos-and-donts_20151204.html` + `.txt` | http://web.archive.org/web/20151204033417id_/… (raw Wayback copy, saved 27 Nov) | | | | every card line typed from the .txt; never show the blog name or URL |
| backup | `x_reckedclips_writer_2125748448624599468.mp4` (1920x1080, 195 s), `x_chumbucket_writer_2125690294268309624.mp4` (1320x740) | X re-cuts of Asmongold's writer segment | 145K / 274K on X | | | same lines as the official upload + "So that explains it"; third-party, not used |
| never used | `arako_writer_a/_b_dhjdoBxH1g8.mp4` | ARAKO TV (faceless VO, 525K) | | | | slurs; competitor VO |
| credit check | `intro_credits_4_00-5_58_67bMQXpy0As.mp4` | `67bMQXpy0As` 4:00-5:58 (1080p) | | | | opening credits; the 2:00-4:00 pull hit the YouTube bot check |
