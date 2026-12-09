# RUN: tyso-sal-monopoly-puns

## ▶ STATUS: resume here (2026-12-08, build session, Sonnet 5.5)
- **MUSIC PASS fix: SFX LIFT (2026-12-08, coordinator follow-up).** Same takes and placement; only each cue's gain changed (`work/music/sfx_lift.py` -> `sfx_lift.json`,
  `premix_sfxlift.wav`; voice.wav + 16 cues rebuilt, unchanged gains null vs premix.wav at -96 dBFS). Target cue >= bed +6 dB, cap cue <= voice peak -8 dB.
  3 cap hits: 0.03 s hook (+5.5 over bed), 14.51 s pin drop (+4.0), 32.37 s BALTIC (+2.9). Planned min/median over bed +2.9/+6.0; under voice peak min/median 8.0/11.7.
  Re-mastered once: -12.0 LUFS / -1.8 dBTP (mp4 -12.1 / -1.7), floor worst 12.08 / median 13.24 / best 15.44 LU. Video stream md5 525d51e1... equal, lag 0.0 ms. No ASR (voice untouched).
  NEW sample md5 a3d6e7a1880c4a9dfba70fe8ff13dffb; NEW review md5 e0e42e11f449429e7e83f5f5769479f7 (qc_ba 12 PASS + the known frame-150 tie).
  OLD (pre-lift, overwritten in Exports, kept in outputs/*.pre-sfxlift.mp4): sample 10b4b42bbc0b20cbae58ae7d9ae9e099, review f4293f068d7610bb7788fb36791d7855.
- **MUSIC PASS 2026-12-08 (Affan via the Onyx hub; build only, nothing sent): 50 Cent "P.I.M.P. (instrumental)" as a quiet bed under v5.**
  Song: `E:\C shit\Telegram Desktop\50cent --- P.I.M.P. ( instrumental ).mp3` -> `assets/audio/50cent_PIMP_instrumental.mp3` (md5 86e5b667...). In-point
  **3.144 s** (`workflows/music-onset.py --json`: sustained entrance 3.16 s incl. 16 ms pre-roll). Vocal check on the WHOLE song (288 s, GPU lock,
  `work/music/song_scan.py` -> `song_scan.json`): silero VAD 0 regions; faster-whisper medium only a 'Thank you for watching' hallucination at 280-288 s;
  the 3.1-46.3 s stretch used is clean. **Stem proof:** `yt/work/premix.wav` re-mastered with the kit chain = `yt/work/mix.wav` bit-exact (residual -240 dBFS),
  and the v5 file's audio vs `mix.wav` = -63 dBFS residual (AAC noise; `mix.v4c.wav` would be -33): the v5 final = premix/mix of 13:46:27-28. v5's own stems used.
  Recipe: `work/music/music_mix.py` (lebatard's master + carve, goodnight's voice-tracking level; other jobs untouched): carve 1-4 kHz -4.8/-3/-3/-4.8 dB,
  bed 3 s loudness 13 LU under the VOICE's own 3 s loudness (2 s smoothing, gain curve -25.4..-15.7 dB), no ducking, no fade-in, 2 s tail fade, summed with the
  no-bed premix, ONE master (-12 LUFS, limiter), then lowered locally until the worst speech window cleared 12 LU (2 passes). Gate measured on the MASTERED
  WAVs (voice = same-gain no-bed master, bed = music master - that), native 0.1 s grid, 354 speech windows: **voice-to-bed worst 12.08 / median 13.22 / best 15.45 LU**.
  - Sample: `outputs/tyso-sal-monopoly-puns.yt.v5.music.mp4` = `X:\Claude Projects\Exports	yso-sal-monopoly-puns.yt.v5.music.mp4`, md5 10b4b42bbc0b20cbae58ae7d9ae9e099;
    -12.1 LUFS / -1.7 dBTP; video stream md5 525d51e1c19f59d4e49e6110a3312486 = v5's (1294 frames); audio lag vs the no-music file 0.0 ms (xcorr 0.976); AAC 384k requested.
  - Review: `review-ba/tyso-sal-monopoly-puns.review-ba.music.mp4` (+ `outputs/` and `X:\Claude Projects\Exports\` copies), md5 f4293f068d7610bb7788fb36791d7855, 72.17 s,
    built with `build_ba.py review-ba/ba.music.json --no-copy` (ours = the music sample; log `build_ba.music.log`, `qc_ba.music.txt`, `frame-sheet.music.jpg`,
    `ba-report.music.json`). BEFORE half audio bit-identical to the v5 review (0-24.6 s residual -240 dBFS), picture stream md5 7249b608... = v5's; bed only under OUR half.
    qc_ba: 12 PASS + the same 1 FAIL as v4/v5 (their held frame 150 tie, B10: their source, unchanged; the kit has no margin rule), so NOT literally ALL PASS.
  - SFX vs bed (report only, nothing re-levelled; `work/music/sfx_vs_bed.py` -> `sfx_vs_bed.json`): all 16 cues are < 6 dB over the bed on the 50 ms / 400 ms
    RMS read (cue 50 ms vs bed 50 ms: -8.3..+12.6 dB; vs bed 400 ms: -5.0..+7.5 dB; the bed is bass-heavy, cues are crisp highs). Worst: 14.51 s pin drop -8.3,
    32.37 s BALTIC blade -4.0, 38.01 s PARAMOUNT -4.3, 5.66 s SAL tag -3.7. Decide with Affan whether to lift the cues or lower the bed.
  - Untouched: v5 final (771c8864...), v5 review (a2c851a7...), all older files.
- **v5 DONE, NOT SENT: the SOUND LAYER rebuilt after Affan's "sfx are still cheap sounding despite having epidemic sound" (via the
  Onyx hub).** Picture, cut, captions and graphics are v4's, byte for byte (video stream md5 525d51e1c19f59d4e49e6110a3312486 =
  v4.final's, 1294 frames). Sample `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.v5.final.mp4` = `outputs/...sample-yt.v5.final.mp4`
  (md5 771c886456eea293635e8ee73d01c95b, 43.18 s, -12.1 LUFS / -1.7 dBTP / AAC 259 kbps); review
  `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.v5.mp4` (md5 a2c851a7f41ee38bb64bc13bd451984a, 72.17 s; its picture
  stream = v4's review, md5 7249b608...). v4 and v3a untouched.
- Sound v5 = 16 crisp swish cues from 8 fresh Epidemic takes (15 downloaded on Affan's own yes in this session, `sfx/_downloads/`,
  ids `sfx/SOURCES.md`), one cue per graphic entrance, crest on the fastest frame, every cue's 50 ms level <= -19.5 dB under the voice
  beside it (the lock's reference shape). Plan + levels + takes: `work/plan/sound-v5.md`; build log: BUILD LOG v5 below.
- Gates on v5: `yt/qa.py` A/C PASS, D 16 cues none LOUD (-18 line) / WEAK (-20 phone), no source take back to back; tonal 10 slices
  0 FAIL (`work/qa/tonal_v5.txt`); qc_ba v5 = v4's 12 PASS + the same proven tie (B10). Two fresh-eyes Sonnet checks of the cue
  sheet: the first found 5 defects (4 fixed in v5c; 1 kept: the RICK tag at 13.5 dB under the local peak vs the lock's ~15, phone -19.45,
  boxed in by the -19.5 ceiling and the -20 phone line), the delta check found none. The mix's SFX bus measured: 16 bursts, loudest
  -19.5 dB (`work/qa/bus_v5.txt`).
- **Listen points for Affan:** the trousers cloth stroke (SAL tag 5.66 s, G5 colour chips 13.73 s) starts on the take's first stroke's
  tail and may read as a rustle; judgement calls for the hub: the G11 plates on the longer airy size, the G10 deed flip silent.
- **Open for Affan (unchanged from v3a):** Sal's laughing echo "the other day, yeah" (33.99-34.9 s) uncaptioned; "OR WAS THAT" vs
  "OR IS THAT" undecided; YouTube look by default.
- Rebuild the SOUND only (job folder, PYTHONUTF8=1): `python yt/sound.py` -> `python yt/build_spec.py` (cwd yt/) -> `python
  presets/youtube-shorts/onyx-samples-youtube/kit/yt_mix.py projects/tyso-sal-monopoly-puns` (repo root; check `mix.wav` is newer
  than `spec.json`) -> mux onto `outputs/...sample-yt.v4.final.mp4` with `-c:v copy -c:a aac -b:a 384k -ar 48000` (no -shortest) ->
  `python yt/qa.py <file>`. The picture pipeline is v4's (the v4 status below).

### v4 status (2026-12-07, kept for the record)
- **v4 DONE, NOT SENT: the graphics layer rebuilt after Affan's "watered down" note (via the Onyx hub).** Final = v4c:
  `outputs/tyso-sal-monopoly-puns.sample-yt.v4.final.mp4` = `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.v4.final.mp4`
  (md5 d030bec22fb10b7d4343d925bb932a20, 43.18 s); review `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.v4.mp4`
  (md5 015e6b51f7d43e3e079689e3d88eca1f, 72.17 s). v3a stays next to it, untouched (yt.final 783485f9..., review-ba ca4837ab...).
- Style only: the approved lines, order, length, cut, voice and captions are v3a's. Added: 2 full-screen MG scenes (the board, the
  struck $200), 9 overlay props (road sign, street map + pin, CHANCE / COMMUNITY CHEST decks, GO TO JAIL card, BALTIC AVE blade ->
  TITLE DEED, PARAMOUNT + WARNER BROTHERS plates merging), the BOOKING PHOTO VFX on Sal (flash, freeze, height-chart wall keyed in),
  17 new SFX cues (22 in all). Plan: `work/plan/graphics-v4.md`; build log: BUILD LOG v4 below.
- Gates on v4c: `yt/qa.py` all PASS; `work/qa/v4/facecover.py` (no graphic on a face, safe zone, edges) and the exit check clean;
  one Opus cold read (1 major, 4 minor) + one fix round from the source; qc_ba v4 12 PASS + the same proven held-frame tie.
- **Open for Affan (unchanged from v3a):** Sal's laughing echo "the other day, yeah" (33.99-34.9 s) uncaptioned; "OR WAS THAT" vs
  "OR IS THAT" undecided (kept as built, his ear rules); YouTube look by default (his IG reels median 195K vs ~22K Shorts).
- Rebuild from the source (repo root, PYTHONUTF8=1): `python yt/sound.py` -> `python yt/build_spec.py` -> `uv run --offline -q
  yt/mg_v4.py board` + `bill` -> `uv run -q presets/youtube-shorts/onyx-samples-youtube/kit/yt_picture.py projects/tyso-sal-monopoly-puns --stills`
  -> `uv run --offline -q yt/mugshot_v4.py` -> `uv run -q workflows/whip-slide.py yt/work/picture.mp4 yt/work/shots.json
  yt/work/picture.whip.mp4` -> `yt_build.py projects/tyso-sal-monopoly-puns <v> --skip picture` -> the audio mux at 384k (no -shortest)
  -> `python yt/qa.py <file>` + `uv run --offline -q work/qa/v4/facecover.py`. The mugshot runs ONCE per fresh picture.mp4 (it keys in place).

## Rules this run keeps
BUILD-COMMON.md § 2 in full. Main checkout only, absolute paths. GPU/ASR only via `bash projects/_onyx-batch2-2026-10/lock.sh gpu`
(5 runs, A-E, no out-of-memory death). The episode was NOT re-transcribed: only short slices were read
(`work/cut/asr_slices.py`, faster-whisper large-v3, one model load per run).

## Phase A log

### 1. Proxy -> episode time
`work/cut/xcorr_proxy.py`: FFT xcorr of `proxy/-pn-smAzC2A.3448.mp4` audio against `source/` over 3 windows. **Proxy t0 = episode
3447.9995 s** (matches the hub's 0.0005 s check). Proxy: 854x480 AV1, 29.97 fps, 212 s, episode 3448-3660. Scene cuts (episode s):
`work/proxy/scene_cuts.txt`.

### 2. Cut list (episode s, snapped to the 30000/1001 grid with RAW_T0 = 0; each edge has a measured [lo, hi] window in spans.json)
| id | beat | speaker | episode in-out | dur s |
|---|---|---|---|---|
| A1 | 1 | RICK | 3557.9210-3563.5600 | 5.639 |
| A2 | 1 | SAL | 3565.8957-3568.9320 | 3.036 |
| B1 | 2 | SAL (was RICK: fix D1) | 3461.8918-3464.2274 | 2.336 |
| B2 | 2 | SAL (was RICK: fix D1) | 3464.7279-3468.8320 | 4.104 |
| C1 | 3 | RICK | 3479.4426-3482.3122 | 2.870 |
| C2 | 3 | SAL | 3484.5811-3487.9178 | 3.337 |
| D1 | 4 | RICK | 3490.0532-3492.3889 | 2.336 |
| D2 | 4 | SAL / RICK | 3493.7236-3497.5607 | 3.837 |
| E | 5 | SAL | 3509.4726-3514.1106 | 4.638 |
| F | 6 | SAL / RICK | 3629.9597-3638.2012 | 8.242 |
| G | 7 | RICK / SAL | 3641.2376-3644.0738 | 2.836 |

**Runtime 43.210 s** (SEQUENCE: about 42 s; inside ±2 s, under 55 s). Every segment has `no_refine: true`; D1 keeps a 25 ms
joint fade, the rest use splice.sh's 15 ms default.

**SEQUENCE targets vs measured** (gaps = word end to next word start on the Phase-A clock, `work/cut/phaseA_checks.json` `gaps`;
beat lengths from `make_edl.phaseA.log` against SEQUENCE.md's own sums):

| beat | SEQUENCE gap/hold | measured | SEQUENCE beat s | ours s | diff | why |
|---|---|---|---|---|---|---|
| 1 | silent gap -> 0.3 | 0.25 ("city?" -> "I") | 8.41 | 8.675 | +0.27 | "I" is 0.16 s before its stamp, so the real gap was 2.64 not 2.8; out after "way." decays (+0.07) |
| 2 | two holes tightened | hole 2 -> 0.15; hole 1 kept | 5.87 | 6.440 | +0.57 | hole 1 is speech ("is a"), not a hole |
| 3 | 3.2 -> 0.8, laugh kept | 0.84 (laugh) | 6.01 | 6.207 | +0.20 | measured edges and pads |
| 4 | 1.9 -> 0.5 | 0.53 ("jail." -> "I", laugh) | 5.99 | 6.173 | +0.18 | D1 in 0.07 s before the "I" stamp (true onset) |
| 5 | laugh held 1.0 | 0.95 ("contest." -> "You") | 4.59 | 4.638 | +0.05 | |
| 6 | laugh held 0.8 | 0.73 ("merger." -> "Wait,") | 8.31 | 8.242 | -0.07 | nearest laugh valley (see below) |
| 7 | hard out before "I" | out 0.03 s before "I" | 2.82 | 2.836 | +0.02 | |
| total | | | 42.0 | 43.211 | +1.21 | inside about 2 s, under 55 s |

**Where the measured edges differ from SEQUENCE's WhisperX times (all measured: 5/10 ms RMS, ZCR, centroid, f0, LPC formants, slice
ASR, proxy frames):**
- **Beat 1:** the 2.8 s silent gap is their digital-silence edit (3564.80-3566.07); A2 starts on "I" at 3566.08 (stamp 0.16 s late).
  The out sits after "way." decays (3568.93); "All" is at ~3569.65, after another digital silence.
- **Beat 2:** SEQUENCE's first "hole" (57:43.30-43.88) is speech ("is a", drawn out), so it stays. Only the second hole is cut
  (B1|B2, about 0.70 s of their edit removed down to the acoustic gap, click at 3464.67-.71 cut away). Beat 2 runs about 0.5 s
  longer than SEQUENCE planned.
- **Beat 3:** the laugh at 58:04.5-05.3 is kept (C2 starts at 3484.58; "I" at ~3485.28).
- **Beat 4:** D1 starts INSIDE "I" (3490.04-3490.11 window, 3490.053 snapped). "man" runs into "I" with no gap: m murmur 3489.87-.91,
  "man" vowel to ~3490.04, "I" nucleus 3490.04-.157, the f of "feel" 3490.16. Splice tests (C2 + D1): in 3489.886 reads "Man, I feel"
  (a dropped word leaking in); in 3490.040 / .075 / .110 each read "out. I feel like I should send you straight to jail." The 0.52 s
  gap after "jail." holds Sal's laugh on his close-up.
- **Beat 6:** the laugh after "merger" is held 0.70 s (SEQUENCE 0.8), to the nearest valley (3638.17-.205, -21 dB). The laugh pulses
  every ~150 ms; the other valleys are 0.54 s (-43 dB, 20 ms wide) and 1.06 s (-22..-26 dB).
- **Beat 7:** G starts at 3641.24, inside their digital silence (3641.17-3641.30); "Wait" has a hard onset at 3641.31. A 40 ms joint
  fade was tried and dropped: it pulled the next laugh burst into F's tail. Hard out at 3644.074, in the valley before "I" (3644.105).

### 3. Audio (Phase A: from `source/`, `work/cut/splice_audio_phaseA.py`, splice.sh's graph)
- **Static chain:** `workflows/voice-gain.py` on the kept ranges reads -15.0 LUFS (TP -2.9, LRA 7.4), so the gain is -2 dB, clamped
  to +0 (WARN: outside 0..24). The chain is +0 dB into the -6 dBFS limiter. `work/audio/phaseA.mix.wav`: 43.210 s,
  **-15.5 LUFS integrated, TP -5.9 dBFS** (Phase B masters to -12 LUFS / <= -1 dBTP). md5 ab8b00dc8260dca860db3d8783fe3ac2.
- **Floor:** in the pauses where nobody laughs, the p10 of 20 ms RMS is -59.8 to -86.6 dBFS (15 gaps,
  `work/cut/phaseA_checks.log`). The gaps above -50 are laughter or room under a laugh ("really?|I" -25.9, "I|was" -42, "so|did"
  -38.5, after "merger" -25.1), plus "and|figured" (-16.6: no pause, continuous speech). **So no denoise.**
- **Joints:** no sample step at any joint (`work/cut/joint_steps.py`): the max step at each joint is 0.05-0.97x the larger of its
  neighbours' own max step (`work/cut/joint_steps.phaseA.txt`).
- **ASR read-back of the whole splice** (`work/cut/asr_mix_phaseA.v2.txt`, 5 overlapping slices), diffed against the MAIN table:
  every line is present, in order, with no clipped first or last word. "Wait" (beat 7) now reads (p 0.64). The only differences are
  transcript issues (§ 4): "Wow", "or was/is", one "The" for "The, the", and beat 6 under the laugh.
- **Censor:** no drug or self-harm word; no profanity.

### 4. Caption text (`work/plan/captions.chunks.json`)
- 52 chunks, 143 words, mean 2.75 words, <= 19 characters, 19 wiped (36.5 %), only `?` kept. Rick (host) = main (white, wipe to
  red); Sal (guest) = yellow.
- **Speakers checked by lips on the proxy:** `work/proxy/lips_sheet1.jpg`, `lips_sheet2.jpg` (4 frames per line), and
  `sheet_beat6_mid.jpg`. Each matches SEQUENCE. "Yeah, really?" is Rick OFF camera while Sal laughs on his close-up. "my $200" plays
  over Sal drinking.
- **Mishear table** (full evidence in the json):

| where | WhisperX / SEQUENCE | caption | confidence |
|---|---|---|---|
| beat 6 | Bolduc Avenue | BALTIC AVENUE | high (SEQUENCE [ASR]) |
| beat 3, first word | Well | WOW | high: 4/4 source slices + their Short's transcript + formants |
| beat 3 | Is that | OR WAS THAT | medium: an extra syllable measured; their Short's transcript reads "or was that"; re-check in Phase B |
| beat 2 | The, the | THE THE STREETS | medium: kept as SEQUENCE (two voiced syllables measured; slice ASR hears one) |
| beat 6 | "Yeah, really?" at 3633.09 | timing only: 3631.54-.82 | high (stamp patched) |
| beat 6, 3631.84-3632.72 | (nothing) | none (default) | **OPEN, but the words are real:** Sal ECHOES "The other day, yeah" while laughing, after Rick's "Yeah, really?". Slice reads that start before the line (3629.5 x2, 3631.0) all give "the other day. / Yeah, really? / The other day, yeah." in that order, so it is not a patch sitting early. Their Short (xcorr: continuous over episode 3628.43-3638.23, offset 3549.429) keeps it too. Not in the MAIN table; the span is kept whole. Default: no caption (YEAH REALLY? holds); Affan rules. |
| beat 6, 3632.6-3634.4 | "Yeah, really?" (misplaced) | none | laughter: a different phrase on every ASR pass |

- The spoken audio is unchanged everywhere: only caption TEXT follows the ear. Stamp patches live in `make_edl.py` PATCHES; the
  original stays as `transcript/words.whisperx.json` in Phase B.

### 5. Graphics and SFX (`work/plan/graphics-sfx.json`, `work/plan/shots.json`)
- **Hook** 0-3.2 s alone: "A WHOLE CONVERSATION" / "IN MONOPOLY PUNS", with MONOPOLY coloured. **Watermark** "TAKE YOUR SHOES OFF"
  from 3.3 s.
- **Tags:** RICK GLASSMAN (3.4 s -> the 5.494 cut) and SAL VULCANO (5.639 joint -> 8.675 joint), both proven speakers. No label on
  the Sal-drinking reaction shot.
- **Community Chest card** "SECOND PRIZE IN A BEAUTY CONTEST: COLLECT $10": in with the chunk "I WON $10" (~29.05), out on the E|F
  cut (32.132), lower band clear of Sal's face. **The asset is not on disk.**
- **Picture:** 17 camera runs. Whip-slides only at the 16 camera changes, all silent (every shot is a face). Their jump cuts stay hard
  cuts with head_lock (5.639, 8.675, 11.011, 23.657, 40.374). Drift 0.025/s on every A shot; no punch-ins. Split two-ups are cropped
  to one half (one constant caption base).
- **SFX** (5 cues, from never-used files, picked from disk; levels in dB under the voice peak): hook whoosh `mc-whoosh-air` 16, hook
  hit `dc-soft-hit-short` 9, tags `wd-marker-stroke` / `cd-marker-write` 11 (slice one stroke), card `wd-paper-slide` 10. No bed.

### 6. Proxy check render: skipped (optional; the audio, frame sheets and plans cover what it would prove).

### Notes for Phase B
- `make_edl.py --phase B` probes the fps on raw/ and re-snaps every edge inside its measured window. If an edge has no grid point,
  it stops (exit 2) instead of guessing.
- **Gain:** voice-gain asked for -2 dB and the clamp kept +0, so speech enters the limiter at about -15 LUFS and the limiter shaves
  about 3 dB off the peaks. In Phase B run `workflows/audio-qa.py` on both +0 and `AMPLIFY_DB=-2`, and keep whichever shows less
  limiter pressure (the hand override the lock allows).
- **Splice regression:** Phase A used `work/cut/splice_audio_phaseA.py` (splice.sh's graph, rebuilt). In Phase B, confirm that
  `splice.sh` honours `no_refine` and the per-joint `xfade` from the EDL, then xcorr its audio against `work/audio/phaseA.mix.wav`
  (expect lag 0 at every joint).
- **Short shots:** the whip must settle before the next cut on every short run: the last shot (0.31 s), 17.238-17.985 (0.75 s)
  and 20.509-21.321 (0.81 s). If it can't, that change is a hard cut.
- **Read-backs:** on the final mix, check "OR WAS THAT" and beat 6 again.
- **Doc bug:** BUILD-COMMON § 3.3 cites `presets/youtube-shorts/onyx-samples/kit/denoise_voice.py`. The file is at
  `presets/youtube-shorts/onyx-samples-youtube/kit/denoise_voice.py` (not needed here).


## BUILD LOG (Phase B, 2026-12-07)

### B1. Sync
- Pull: `work/raw-orig/-pn-smAzC2A.3456.mkv`, AV1 3840x2160 at 30000/1001, opus, 200 s. Normalised to `raw/tyso-sal-monopoly-puns.mkv` (video
  copied, audio `aresample=async=1:first_pts=0` to FLAC). The video stream starts at pts 5.097 s (a section download); `splice.sh`'s
  `video_offset()` handles it (frame = round((t - vo) x fps)); residual picture offset about -8 ms (0.24 frame).
- **RAW_T0 = 3450.020** (raw audio xcorr against `source/` at 6 windows, ncc 1.000). The raw's scene cuts land on the proxy's at a constant
  +0.011 s (`work/sync/raw_scenes.log`): picture in sync. dav1d decodes the 4K fast enough, so no H.264 intermediate.
- `make_edl.py --phase B --raw-t0 3450.020`: 11 segments, **43.176 s, 1294 frames** (E lost one frame on the grid, 4.605 s). Log:
  `work/cut/make_edl.phaseB.log`.

### B2. Splice and audio
- `splice.sh` with **AMPLIFY_DB=-2**: the measured gain (0 dB) gave audio-qa "LIMITER PRESSURE high"; -2 dB is transparent (151 samples
  pinned) and matches the -17 LUFS target (voice-gain read the kept speech at -15.0 LUFS). The amp-0 base is kept in the scratchpad only.
- audio-qa: timeline exact, 10 joints clean. Its "AMBIENCE HOLES" at 8.68 / 15.12 / 27.49 s are false positives: the dips bottom at
  -51 to -64 dBFS, inside the measured pause floor (-59.8 to -86.6 dBFS); this podcast's audio is very clean or gated. No denoise needed (floor < -50).
- Splice regression: every segment's mid-window lands at its episode time, lag 0.00-0.02 ms, ncc 1.000 (`work/cut/splice_regression.phaseB.txt`).

### B3. Picture
- Camera runs read off the base's scene cuts (`work/cut/base_scenes.txt`): 17 shots, all A (their own camera runs, cut where they cut).
  Same-camera joints get head_lock [169, 260, 330, 709, 1209]; whips alternate at the 15 camera changes; the last shot (s17, 9 frames) is a
  hard cut so the video ends sharp.
- Faces: `yt_faces.py` found none for s05 (Rick in profile on the second wide). `yt/wide_face.py` re-detects him at full 4K (YuNet 0.35 on
  x 2240-3840): 64/64 frames, key `rick_w2`. It must run AFTER yt_faces.py (which rewrites faces.json).
- Framing (`yt/build_spec.py` frame_it): z0 and fy per shot so the lowest mouth over the shot sits at y 950 (drift 0.025/s and the clamped crop included).
- **Caption line, measured on the rendered picture** (`yt/lipline.py`, the most confident YuNet face, whip frames skipped): the lowest lower
  lip in the video is y 1016 (s02 f254); every shot's p90 is <= 999. **captions.y = 1072, fixed** (Anton caps 1029-1115: 13 px under the
  lowest lip). The kit's ig_capy model disagreed (it does not model head_track or drift), so it was not used. v1's first lipline pass took
  the BIGGEST box and caught a sweater / hand (s01, s15): fixed to the most confident face.

### B4. Graphics and SFX (from SEQUENCE.md and the hub)
- Hook card A WHOLE CONVERSATION / IN MONOPOLY PUNS, MONOPOLY in gold (0-3.2 s). Name tags RICK GLASSMAN / HOST (3.40-5.44 s) and SAL VULCANO /
  IMPRACTICAL JOKERS (5.64-8.62 s): custom `overlay_extra` lower thirds (Anton 66 / 48 px), because the kit's tag device has a 26 px small line.
  Watermark TAKE YOUR SHOES OFF from 3.3 s.
- **Card rebuilt as type (capture lock), wording = classic US Community Chest card**: COMMUNITY CHEST (48 px, tracked) / YOU HAVE WON SECOND
  PRIZE / IN A BEAUTY CONTEST (54 px) / COLLECT $10 (86 px, $10 in red #E70A24), on a paper card 820 px wide, rotated -3 deg, no logo, chest or
  Hasbro art. In 29.035 s (lands 29.335 on "I won"), out by 32.049 s, before the cut at 32.099. Below Sal's face on the wide (chin max y 1041;
  card y 1216-1590).
- SFX (`yt/sound.py`, Epidemic files sliced into `yt/sfx/`): hook whoosh + soft hit, a marker stroke per name tag, a paper slide on the card.

### B5. Builds
- **v1**: all steps, 1294 frames. Gates failed: the hook's small line at 45.6 px (the kit's line-ratio rule shrinks it with the width-capped
  big line); tag-rick cue LOUD (-7.7 dB against the voice beside it); card cue quiet (-23 dB full band); AAC 254.6 kbps.
- **v2** (`--skip picture`): hook caps [52, 76] -> 51.5 / 75.3 px; whoosh crest 0.30 s before the hit (the slice starts 0.06 s later so
  t stays >= 0); tag-rick 13 dB under the voice peak, card-paper 5 dB under.
- **v2a** = v2's video stream + `yt/work/mix.wav` re-encoded at AAC 384k (measured 257,977 bps): the kit's composite asks 320k and the native
  encoder delivers 254.8 kbps on this near-mono mix (320k / 384k / 448k measured 254.8 / 258.0 / 258.4 kbps).

### B6. Gates on v2a (`yt/qa.py`, `work/qa/qa_v2a.txt`)
- Frames 1294 = spec; duration 43.176 s.
- Audio xcorr against the base: 0.00 ms (corr 0.998).
- Frame-lock: jump joints f260, f709, f1209 and the final hard cut f1285 spike on the base's frame (lag 0). f169 and f330 sit 4-5 frames
  after a whipped camera change, so the whip dominates the window (base -4 at f169 too): not a lag. Per-shot motion lag with a face-region
  base crop: s11 0, s10 0, s15 +1 at corr 0.93 against 0.91 at 0 (flat peak); the picture renders frame n from base frame n by construction.
- Loudness -12.2 LUFS, true peak -1.7 dBTP, AAC 258.0 kbps.
- Cues: hook-whoosh -18.9 / -17.9 dB (full band / 300 Hz-6 kHz, against the voice beside it), hook-hit -9.5 / -19.0, tag-rick -9.7 / -11.4,
  tag-sal -12.0 / -11.7, card-paper -18.0 / -14.0. None LOUD (> -8) or WEAK (< -20 on a phone). Crests at least 0.30 s apart; no file repeats.
- Overlay exits: both name tags and the card are gone 2 frames before their cuts (f165, f260, f962), with no flash frame (`work/qa/v2_exits.jpg`).
- Type: hook 51.5 / 75.3 px, captions 100 px, name tags 66 / 48 px, card 48-86 px, watermark 47 px (the kit's own watermark size).
- Safe zone: every graphic sits between y 1029 and 1590 and at least 120 px from the sides.

### B7. ASR read-back of the final mix (`work/qa/asr_final*.txt`, faster-whisper large-v3, under the GPU lock)
- Every MAIN-table line is present, in order; no joint word clipped; the hard out lands 0.24 s after the read's end of "monopoly".
- **"OR WAS THAT A" vs "OR IS THAT A": UNDECIDED, caption kept as built.** "or" is heard on 7 of 7 slices. "was" vs "is" splits 5-4
  for "is" across nine reads (p 0.49-0.84 either way; episode large-v3 "is" 0.55, their Short's transcript "or was" 0.92): a coin flip.
  A formant track (`work/qa/formants_is_was.py` -> `.txt`) does not decide it: the /S/ of "intentional" sits at 3480.89-3480.96, so the
  back vowel at 3481.05-3481.19 is "or" itself (first read as evidence for "w'z"; corrected at the advisor check). Affan's ear rules.
  Evidence: `work/plan/captions.chunks.json` → mishears → phaseB.
- **"I WON $10" kept.** The final's reads skip the mumbled "I won" (episode 3511.16-3511.72, p 0.00 / 0.38; their Short's transcript
  has "I won" too); "$10 in a beauty contest" is heard on 3 of 3 slices.
- "WOW" kept (the joint read hears "Wow."). "I was just" is heard on 3 of 3 slices; captions keep the canonical timing.

### B8. Opus cold read (one round, defects only; `work/qa/opus_cold_read.md`, frames in `work/qa/opus/`)
- 0 blockers, 1 major, 3 minor in the sample; 0 defects in the review.
  - **D1 (major): beat 2 was captioned as Rick; the speaker is SAL.** Verified before fixing: Rick's close-up inside the beat (shot 5,
    out 11.05-12.55) shows his lips closed in a smile through "MONOPOLY" and "THE THE STREETS" (12 frames, `work/qa/rickcu_beat2.jpg`),
    while Sal's close-up talks through the rest. An MFCC speaker model (6 certain lines, leave-one-out only 4/6, so support only) puts
    B1 / B2 at 7 % / 17 % Rick frames against 91 % for C1's "Wow, do you think..." (`work/qa/spk_id.py` -> `spk_id.txt`). SEQUENCE.md's speaker column and the Phase A 480p
    lips check were wrong. **Fixed at the source:** chunks 9-15 main -> yellow (`captions.chunks.json` → `speaker_fix`), shots.json
    notes, the cut-list rows above, and a SEQUENCE.md erratum (the approved table itself is unchanged).
  - **D2 (minor): OR WAS / IS.** Not settled by any measurement (B7); kept as built, open for Affan's ear.
  - **D3 (minor): Sal's laughing echo "the other day, yeah" (33.99-34.9 s) is uncaptioned** under Rick's white YEAH REALLY? Not in
    the MAIN table and the reads disagree on the words, so left OPEN for Affan, as Phase A recorded (caption it in yellow, or leave
    it as laughter).
  - **D4 (minor): the show line TAKE YOUR SHOES OFF was 47 px** (the kit's `#wm`). **Fixed:** job CSS `#wm { font-size:48px
    !important; }` in `yt/build_spec.py` (the kit is not edited; same fix as gypsytales).
- The one qc_ba FAIL was confirmed as a tie on a held frame in their source (frames 149-151), not a defect.

### B9. Fix round = v3 (`work/build_v3.log`, `--skip picture`) + v3a (video copied, `yt/work/mix.wav` at AAC 384k)
- Gates on v3a (`work/qa/qa_v3a.txt`): 1294 frames PASS; audio xcorr 0.00 ms (corr 0.998); 4/6 joints frame-locked, the B section
  identical to v2a apart from s05 (0.16 -> 0.15: beat 2's caption colour); -12.2 LUFS / -1.7 dBTP / 257,977 bps PASS; 5 cues, none
  LOUD or WEAK, crests >= 0.25 s apart.
- Looked at: beat 2 captions yellow (`work/qa/v3a_beat2.jpg`); proof sheet `outputs/tyso-sal-monopoly-puns.sample-yt.proof-sheet.jpg`.
- Overlay exits re-checked on the delivered v3a (the overlay was re-rendered): RICK tag gone at f163 (whip f165), SAL tag gone at f258
  (joint f260), card gone at f960 (whip f962); no flash frame (`work/qa/v3a_exits.jpg`).
- v3a promoted to `outputs/tyso-sal-monopoly-puns.sample-yt.final.mp4` (md5 783485f9a3e73cfb470b3591d78e583f).

### B10. BEFORE/AFTER review rebuilt on the final, and delivery
- `review-ba/ba.json` unchanged (its ours-facts timings still hold on v3a); `build_ba.py --no-copy` -> 72.17 s, 2163 frames.
- `review-ba/qc_ba.txt`: 12 PASS, 1 FAIL. **The FAIL is a proven tie, not a defect:** the frame match at their checkpoint 150 lands on a
  held frame in their Short (source frames 147-152 differ by MSE 0.07-0.64 at qc_ba's scale, against 27.65-109.75 at the moving
  checkpoints 40 and 300). Measured on THIS review build: lags -1 / 0 / +1 score 54.72 / 54.73 / 54.87 at 150, so -1 "wins" by 0.01;
  checkpoints 148, 152 and 170 are best at 0 (margins 0.02 / 0.48 / 0.47); audio offsets 0.0 / -0.4 ms. Evidence:
  `work/qa/tie150.py` -> `review-ba/qc_ba_tie150.txt`. Kit weakness logged in LESSONS.md (needs a margin).
- Looked at `review-ba/frame-sheet.jpg`: header, callouts, tags and end card read right; beat 2 shows yellow (Sal) in ours.
- Exports (md5 equal to the job copies):
  - `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.final.mp4` 783485f9a3e73cfb470b3591d78e583f (43.18 s, 1080x1920, 29.97)
  - `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.mp4` ca4837abc05a28954c8893f9a64e406e (72.17 s)
- Cost: $29.56 = 1.34 % of the week (`workflows/session-cost.py`, session 031b6c92, Phase A + Phase B).

## BUILD LOG v4 (2026-12-07, the "watered down" rebuild)

### V1. The ask
Affan on all 5 samples of the batch, relayed by the Onyx hub: "so watered down ... no cool overlays or motion graphics or creative visual
effects, how we do it for Scott Clary ... looks like the first draft." The hub: fix only the STYLE (the approved sequence stays), raise it
to the Scott Clary level with an FX catalog pass and SFX on every overlay, rebuild the graphics layer, re-run the gates and the cold read,
export a NEW version next to the old one. No network: everything is typeset or drawn in code (no stills needed).

### V2. Plan (`work/plan/graphics-v4.md`, revised after the advisor check)
G3 road sign, G4 MG board (full screen over Rick's listening shot s03), G5 street map + pin, G6 / G7 CHANCE and COMMUNITY CHEST decks,
G8 GO TO JAIL card, the BOOKING PHOTO VFX on s10, G9 MG $200 struck (full screen over Sal drinking, s12), G10 BALTIC AVE blade -> TITLE
DEED, G11 PARAMOUNT + WARNER BROTHERS plates merging. Both MG scenes sit on existing camera changes with the kit's own whips (no new cut
points); the longest bare face stretch is Rick's laugh 34.84-38.15 (3.3 s, clean on purpose).

### V3. Build
- `yt/mg_v4.py`: PIL frames -> H.264 B-roll (`yt/assets/broll/mg-board.mp4` 52 frames, `mg-200.mp4` 38 frames), exact frame counts asserted.
- `yt/mugshot_v4.py`: the height-chart wall keyed in place on `yt/work/picture.mp4` frames 700-734, BEFORE the whips.
- `yt/build_spec.py`: the overlay block (HTML/CSS/GSAP in overlay_extra), the two B shots, the s10 freeze (kit fx), `HEAD_LOCK [169, 260,
  709, 1209]`, 22 spec cues with the crest-spacing assert. `yt/sound.py`: 17 new cues, each printed with its tonal and phone-band measure.
- Backups of the v3a sources: `yt/*.v3a`, `yt/work/picture.whip.v3a.mp4`; of the pre-fix v4 sources: `yt/*.v4a`, `yt/sound.py.v4b`.

### V4. Builds and the strip checks (`work/qa/v4/strips.py`, one row per graphic)
- Build 1: the TITLE DEED never appeared (GSAP: autoAlpha only in the from-vars of a fromTo is never animated), the merged plates sat left
  of centre, and the booking-photo shutter was silent (this job runs auto_sfx off, so the kit's fx cue never fires). Fixed at the source:
  autoAlpha in the to-vars, both plates on x 540 with xPercent -50, a spec cue "shutter".
- Build 2 = v4 (`work/build_v4b.log`, `--skip picture`) -> v4a (video copied + `yt/work/mix.wav` at AAC 384k). The first mux used -shortest
  and lost 2 frames (1292): every mux since runs without it.

### V5. Gates on v4a
- `yt/qa.py`: frames, xcorr, loudness PASS; joints and per-shot motion = v3a's apart from the two new B shots (s03, s12: the base's motion
  no longer applies). Cue gate D: 5 FAIL. map-pin and jail-thud LOUD on the full band, plate-hit / plate-a / chance-card WEAK on a phone.
  The bass-led hits had a full-band-to-phone spread over 12 dB, so no level passes both: a 2 x 2-pole high-pass (map-pin 200 Hz, jail-thud
  160 Hz, plate-hit 250 Hz) lets the peak normalisation lift their 300 Hz-6 kHz body; plate-a 13 -> 11 dB under; chance-card swapped twice
  (spi-s-card1 -22.3 dB on a phone; bl-card-turn03, a 20 ms snap, -25.7 dB on the 50 ms envelope) -> spi-s-cards, a riffle. Remixed with
  `--skip picture,overlay`: 22 cues, none LOUD or WEAK.
- `work/qa/v4/facecover.py`: no graphic on a face (the caption band's chin overlap is the kit's captions, by design); outside the safe zone
  only entrance motion and the 1-frame flash. Found: the COMMUNITY CHEST deck settled 58 px off the right edge (rule 60).
- Exit check (overlay alpha in the graphics band per frame): every graphic gone 2 frames before its cut, no 1-frame flash. Found: the
  CHANCE deck started sliding in 3 frames before the 17.250 cut.

### V6. Opus cold read (one round, defects only; `work/qa/v4/opus_cold_read_v4.md`, evidence `work/qa/v4/opus/`)
1 major, 4 minor, all verified on the frames before fixing: (1) MAJOR blocky curtain residue on the wall (a black pole top-left, dark fold
smudges right of the face); (2) a lavender fringe on Sal's cheek; (3) the G4 board top corner at y 173 (in the 200 px band); (4) the $200
stack 43 px off the right edge; (5) a 10 % ghost of the plates on f1208, the frame before the jump joint. Note: the CHANCE card arrives
face up (the plan said a flip): the plan now says face up.

### V7. Fix round = v4b (build) + v4c (mux), from the source
- Wall: a garbage matte from the person matte (wall SOLID away from Sal; the hue key decides only a 24 px band round him), matte-certain
  background walled inside that band too, thick dark-neutral shapes below y 900 protected (the microphone), B <= G + 2 in a +-9 px band
  round his outline (the fringe), the fringe eat widened to 3 px, and a frame that decodes identical to the one before reuses its matte (the freeze). picture.mp4 rebuilt by yt_picture first
  (the key runs in place, so it must never run twice). Stills checked: `work/qa/v4/mugshot_fix3.png`, `mugshot_fix4.jpg`.
- G4 board centre y 625, edge 740 px (top 230); G9 bill scale 0.47, x -15 (stack 79-1000 px); G6 enters on the cut f517; G7 at left 570
  (68 px off the edge); G11 gone by f1207 (exit lands on the joint f1209).
- Gates on v4c: `yt/qa.py` 1294 frames PASS, xcorr 0.00 ms (corr 0.995), 4/5 joints locked (f169 as v3a: the whip window), -12.0 LUFS /
  -1.7 dBTP / AAC 283,510 b/s PASS, 22 cues none LOUD or WEAK, crests >= 0.25 s apart, no neighbours sharing a file
  (`work/qa/qa_v4c.txt`). facecover: no graphic on a face; outside the zone only entrance motion and the flash. Exits: every graphic gone
  2 frames before its cut, no 1-frame run. Looked at: `work/qa/v4/strips_v4c.jpg`, `v4c_fixcheck.jpg`.

### V8. Review v4 and delivery
- `review-ba/ba.v4.json` (ours = the v4 final; header A PROP ON EVERY PUN; 10 tags; the tag CHANCE VS COMMUNITY CHEST was too wide for the
  safe area -> CHANCE VS THE CHEST). `build_ba.py --no-copy` -> 72.17 s, 2163 frames; `sheet_ba.py` -> `review-ba/frame-sheet.jpg`.
  `review-ba/qc_ba.v4.txt`: 12 PASS + the same proven tie at their held frame 150 (B10). The v3a review, report, sheet and qc are kept as
  `review-ba/*.v3a.*`.
- Exports (md5 equal to the job copies; v3a's md5s re-checked unchanged):
  - `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.v4.final.mp4` d030bec22fb10b7d4343d925bb932a20 (43.18 s, 1080x1920, 29.97)
  - `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.v4.mp4` 015e6b51f7d43e3e079689e3d88eca1f (72.17 s)
- Cost of v4: $17.56 = 0.80 % of the week (session 031b6c92 at $47.12 in all, minus Phase A + B's $29.56).

### V9. Pre-done checks (advisor)
- Catalog pass written into `BRIEF.md` and `work/plan/graphics-v4.md` (after the build, said plainly there): all 137 catalog stills
  looked at (`work/qa/v4/catalog_sheet_1..3.jpg`); it confirms v4 and changes nothing.
- Type in the MG clips at rest (rendered px): JAIL ~49.0, GO ~56, ATLANTIC CITY ~62, the bill's corner 200 ~48.9 (104 x 0.47),
  the $200 ~188. All >= 48.
- Wall sweep on v4c, all 35 booking-photo frames: clean. Graphics density: overlays through the whole Short, the longest bare face
  stretch 3.3 s.
- Kept on purpose, named for Affan: the 0.3 s freeze plus a 0.26 s camera flash (white 0.88 -> 0) over Sal's first words, and the
  CHANCE card arriving face up.

## BUILD LOG v5 (2026-12-08, "sfx are still cheap sounding": the sound layer only)
- S1. Backups of the v4 sound state: `yt/sound.v4c.py`, `yt/build_spec.v4c.py`, `yt/spec.v4c.json`, `yt/work/mix.v4c.wav`,
  `yt/work/premix.v4c.wav`, `yt/sfx/slices.v4c.json`, `yt/sfx.v4c/` (22 wavs), `yt/qa.v4c.py`; review `review-ba/*.v4.*`.
- S2. Cue sheet from the lock (BUILD-COMMON § Sound, `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` lines 64-90): 22 v4 cues -> one
  per graphic entrance; foley, hits, the shutter, fills, strikes, the freeze + flash, whips and exits silent (`work/plan/sound-v5.md`).
- S3. Epidemic: search, then HOLD for Affan's own yes ("Yes, download them", this session); 15 takes (~12.8 MB) into `sfx/_downloads/`.
  Measured (sfx3_measure.py): 8 passed whole, 7 failed whole; the trousers cloth take passes cut to its second stroke.
- S4. `yt/sound.py`: 10 crisp slices (HP 150 x2, onset to crest + 0.20, quarter-sine tail, peak -1 dBFS) -> `sfx/crisp/`.
- S5. `yt/levels.py` (new) + `yt/build_spec.py` EV (16 cues). Three level passes:
  - v5a levelled on a mono fold: a dual-mono voice reads 3 dB hot, every cue ~3 dB low. Fixed: stereo reads.
  - v5b: qa.py D found 3 cues WEAK on a phone (-20.7 to -21.4) -> a phone floor (lift to -19); 3 wind whooshes at 0.145-0.150 s attack
    -> a forced 0.13 s pre-crest. A remix with a wrong job path left the OLD mix.wav and the next mux shipped it; caught, re-muxed.
  - v5c, after the fresh-eyes check: the lock's "19 LU" is the 50 ms measure (the reference reels' loudest cue -19.6 dB under the
    voice beside it); v5b read it on 3 s, so 4 cues sat 14.0-17.4 dB under. Now a -19.5 dB full-band ceiling per cue, the phone lift
    capped by it; qa.py D's LOUD line -8 -> -18, neighbours by SOURCE take.
- S6. Fresh-eyes Sonnet check 1 (listen-free, read-only): 5 defects -> 4 fixed in v5c, 1 kept: SAL tag not cloth (-> the trousers stroke), G9 a
  frame late (-> cut 786 + half a frame, shipped picture), G5 colour chips uncued (-> cue at 411->412, map-region motion), the RICK
  phone_short flag (passes D: -19.45, kept), stale docs (graphics-v4.md SFX column and the shutter comment marked superseded).
  The hook moved to the swipe take (the woodpole hook could not hold the ceiling and the phone line together).
  Delta check: no objective defects; the trousers slice flagged as a taste risk (above).
- S7. Mux v5c onto v4.final (`-c:v copy`): video md5 525d51e1... = v4's, 1294 frames. `yt/qa.py` -> `work/qa/qa_v5.txt` all PASS.
- S8. Review: `review-ba/ba.v5.json` (ours = the v5 final) -> `build_ba.py --no-copy`, `sheet_ba.py`, `qc_ba.py` -> `qc_ba.v5.txt`
  (12 PASS + the proven tie at their held frame 150). The review's own sounds are its kit palette (the lock's scope: the sample only).
- S9. Exports (cp -n, nothing overwritten): `tyso-sal-monopoly-puns.yt.v5.final.mp4` 771c886456eea293635e8ee73d01c95b,
  `tyso-sal-monopoly-puns.review-ba.v5.mp4` a2c851a7f41ee38bb64bc13bd451984a. Lessons: onyx-samples `LESSONS.md` (2026-12-08 block).

