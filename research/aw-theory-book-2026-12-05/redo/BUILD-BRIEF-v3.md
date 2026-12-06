# BUILD-BRIEF: Speed and Michael can't go shopping (AW Short, working name): the RAW CUT (STOP 1) in Affan's open Premiere project, 6 Dec 2026

Written by the research session aw-theory-book on 6 Dec 2026, about 11:08 PKT. **Your first act:** create
`projects/speed-mj-cant-go-shopping/` and copy this file into it as `BUILD-BRIEF.md`. From then on you write only there.

## Affan's words
On 5 Dec, about 23:45 PKT, after he saw an earlier six-beat order of the same idea:

> "This is good now this is good it definitely has potential The only problem I see here is that the Michael bit
> stretches too much so the short can be made like the premise of the short can be made that I show speed is the Michael
> Jackson off today like the frame level right so we start with you just can do regular stuff and then we go into Michael
> Jackson and then we go back to speed then we go back to Michael Jackson basically show people like the similarities and
> the difficulties they have because there's this much famous ... I want to keep it like 5050"

On 6 Dec, about 10:58 PKT, after he read the 50/50 sequence in chat:

> "start the raw build in premiere but start a new session now on sonnet"

## Read first, in this order
1. `research/aw-theory-book-2026-12-05/redo/SEQUENCE-v3-5050.md`: **the only source for the words and the in and out
   times.** Seven beats: Speed, Michael, Speed, Michael, Speed, Michael, Speed. Do not re-order, add or drop a line.
2. `research/aw-theory-book-2026-12-05/redo/PITCH-REDO-2026-12-05.md`, **line 120 and lines 180 to 189 only**: the
   picture notes for the closed-mall line (it is "beat 3" there; it is **beat 6** here). The rest of that file is the old
   six-beat order and is replaced by the v3 file.
3. `presets/youtube-shorts/abundance-wisdom/SESSION-START.md` and PLAYBOOK § 0 (the sequencing tools).
4. `lanes/premiere/lab-notes.md` (the shared-Premiere rules, the quiet gate, the kits).
5. The kit to copy: `projects/speed-bought-mom-a-house/` (BUILD-BRIEF.md, RUN.md, `premiere/`). It is the same kind of
   job: an Aspire section in VP9, a mezzanine, a clone of his 60 fps template, a read-back. Read its RUN.md lines 100
   to 135 ("Decided without Affan" and the lab-notes candidates) before you plan a single edge.
6. `projects/katherine-never-got-over-him/RUN.md` line 114: how a window of the Michael film was made into a mezzanine.

## What this sequence is, honestly
- It is **not** a max-effort pitch and nobody may write that it is. Affan read the open items and sent it to a build.
- Not done on it: no line has been heard; the last trims (beat 4's out, beat 5's in, both halves of beat 7) were set
  from word lists and never checked; the advisor has not read this order; the AW hub has not gated it.
- The research session's prediction is unchanged: about 100K, no pick at the 500K bar. Do not restate it as better.
- So the build is where the lines get tested. **A line that does not hold is reported, never bent to fit.**

## Sources: all on disk, NO downloads
| Key | File | What |
|---|---|---|
| P4 | `research/aw-speed-2026-12-04/yt/P4_2030-2225.mkv` | Speed on the Aspire interview (3 Dec 2026). VP9 3840x2160 at 23.976 fps, AAC 44.1 kHz, 115.0 s. Words: `yt/P4.wav.words.json` (first reading; a dict, look at its shape before parsing), second reading `research/aw-speed-2026-12-04/asr/aspire_speed.wav.lines.txt` in whole-episode time (episode time = P4 time + 1236.59 s) |
| PHM | `E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4` | The 2003 film. H.264 1440x1080 at 25 fps, square pixels, 4:3, 4666.5 s. Words: `projects/katherine-never-got-over-him/win/asr_PHM.json` (first reading), second reading `research/aw-theory-book-2026-12-05/redo/asr/phm_1270_1506.med.txt` and `.med.words.json` (both in whole-film seconds) |

- **Every time in the v3 table is file time**: P4 times are the MKV section's own time (not episode time); PHM times are
  whole-film seconds.
- **P4 needs a mezzanine.** Do not test a live import of the MKV (a refused import raises a modal that freezes the
  shared bridge). Make `projects/speed-mj-cant-go-shopping/seq_src/smj_p4_v1.mov`: decode the WHOLE file from t=0 (never
  `-ss` before `-i`), native 23.976 fps, the 4K frame, x264 CRF 12 to 14 or ProRes 422, PCM audio.
- **PHM needs a window mezzanine**, as in the Katherine job: one window that holds beats 2, 4 and 6 and the beat 4 cover,
  for example whole-film 1290 to 1380, native 25 fps, 1440x1080, PCM. Name it `smj_phm_w1290_v1.mov`.
- **Prove both time bases** by cross-correlating each mezzanine's audio against the WAV the words were read from:
  `research/aw-speed-2026-12-04/yt/P4.wav` and `projects/katherine-never-got-over-him/win/PHM_0_4666.wav`. Do not expect
  lag 0: on the last Speed job the section WAVs had dropped the audio lead-in and the mezzanines sat +20.94 and +8.00 ms
  late. **Measure the lag and carry it as a constant** (mezzanine time = word time + lag, less the window start for PHM).
- Never overwrite a mezzanine once Premiere has imported it. A re-make gets a new name (`_v2`).

## What you build
ONE new sequence **"Speed MJ Can't Go Shopping - raw cut"** in his open Premiere project (the AW project is ABW11:
read the live project name first and use the one that is open), in a new bin "Speed MJ Can't Go Shopping".
- A clone of his 1080x1920 60 fps AW template, with no setSettings (the method is in the Speed kit's `create_seq.jsx`).
- V1/A1 spans, one marker per beat, plus the slot markers listed below.
- A1 review levels at about -17 LUFS per beat, peaks at or under -1.8 dBFS.
- Read-back = PASS.
- **STOP 1 = the raw cut only.** No captions, labels, cards, grade, zoom, transitions, SFX, CTA, music, Topaz or head
  lock. Slots are markers only.
- **No save, no export.**

## Beat by beat (words and times: the v3 table; these are the build points)
Edge test, used below: an edge is **clean** when (a) the 25 ms RMS level at the cut is within 3 dB of the nearest real
pause in that file, and (b) a small.en word-level re-read of the placed span returns the beat's words with no piece of
the neighbour word. Plan every tight edge on SOURCE frames and check the in and out Premiere actually took: a 23.976 or
25 fps in-point in a 60 fps sequence is floored twice and moved edges by up to 45 ms on the last job.

1. **Beat 1, the hook (Speed, P4).** In and out sit in pauses (0.62 s before "You"; 0.14 s after "myself."). The second
   reading has a "Like" at about 13.86 to 14.06 that the first drops: re-read it. If it is there and stands between two
   pauses, cut it with the pause; if it runs into the next word, keep it and report.
2. **Beat 2 (Michael, PHM).** Michael in the red seat, lips in sync (`redo/proof/mall_PHM_1296_1308.jpg`,
   `redo/proof/mall_full_PHM_1302.0.jpg`). In: the readings differ by 0.54 s on where "it's" starts (there is a real
   pause before it, from 1299.08): measure the true start and cut just before it. Out: "basket" runs straight into
   "because" at 1305.94: test it. There is no longer line to fall back to, so if "because" bleeds, cut at the lowest
   point between the two words and report the bleed in ms. "supermarket market" in the first reading is one word in the
   second: report what the re-read hears.
3. **Beat 3 (Speed, P4).** The source changes camera inside the line: close on him to about P4 31, then a wide shot of
   him and the host from about 32 to 35 where he cups his hands and shouts his own name
   (`redo/proof/v3/P4_27_42_1fps.jpg`). Find the camera change (scdet), razor there, and give each half its own FIXED
   framing; the wide half is framed on Speed, the host out if the crop allows (report if not). The second reading
   mishears "Yo, is that Speed?" and "Oh my God": report what the re-read hears. **Do not tighten inside the runs of
   repeated words** ("Boom" x5, "Speed" x5): their rhythm is the bit.
4. **Beat 4 (Michael, PHM).** Both edges touch a neighbour word ("it" before, "and" after). Test both.
   - Out not clean: fall back to 1314.64 (adds "and they want to sign things and take pictures"; that edge touches
     "that's", so test it too).
   - In not clean: fall back to 1308.42 (adds "when I try to do it" in front).
   - **Picture.** The film does NOT show Michael here: it shows a crowd of fans at a railing
     (`redo/proof/phm_1305_1333_seat.jpg`). They look like teenagers and young women; ages cannot be told, and his rule is
     that other children are flagged. Build both and leave the choice one click away: **V1 = the film's own crowd shot;
     V2 = a picture-only cover of Michael, ENABLED.** Candidate cover: PHM 1369.6 to 1372.3 (in the store, putting on his
     cap, then facing the camera with his mouth closed; `redo/proof/beat4_cover_1369.2_1372.8_5fps.jpg`,
     `redo/proof/check_PHM_1369.60.jpg`, `redo/proof/check_PHM_1372.28.jpg`). Confirm at 5 fps that it covers the whole
     beat, that his mouth stays closed and that nobody else is inside the 9:16 crop. Marker: "BEAT 4 PICTURE: cover ON
     (Michael in the store). Disable V2 to show the film's crowd of young fans. AFFAN DECIDES". Note in DELIVERY.md that
     the cover shows the store one beat before he tells the mall story.
5. **Beat 5 (Speed, P4).** In: "like," ends 0.16 s before "I" at 38.60: test it. Not clean: fall back to 36.96 (adds
   "this is what I asked for, but it's just like," in front). "generally" or "genuinely": report what the re-read hears;
   the words stay as he said them either way.
6. **Beat 6, the closed mall (Michael, PHM).**
   - **Start.** The old note "sound starts 0.12 s before the picture" is dead: it would put Michael's voice on Speed's
     face. Picture and sound cut together at the first frame clear of the fan collage, with "So" whole. The collage runs
     to about 1333.34; the six frames from 1333.36 are clean (`redo/proof/beat3_cut_1333.36_25fps.jpg`); "So" starts at
     about 1333.38. Confirm on your mezzanine frame by frame. Never a collage frame, never a half-dissolved one.
   - **Crop.** The film's burned-in "2003" sits at the bottom centre from about 1334.0 to 1337.5: crop it out, never
     cover it. Use the top 896 of the 1080 lines for the whole shot (a fixed 1.2x punch-in, no change inside the shot),
     centred on Michael.
   - **The man at 1339.4 to 1341.0** (white top, dark trousers, far end, inside a window centred on Michael;
     `redo/proof/beat3_walker_1339.4_1341.0_5fps.jpg`): use a tighter fixed crop for the whole shot if it still frames
     Michael well; if not, cover that stretch. Prove at 5 fps that nobody else is inside the crop from the start to the
     film's own cut at about 1342.5.
   - Razor at the film's cut (about 1342.5); from about 1343 Michael is in the red seat, lips in sync, own framing.
   - **Out.** 1348.88 is 0.06 s before "so": test it. Not clean: fall back to 1351.22 (adds "so it felt like it was a
     real environment.").
7. **Beat 7, the end (Speed, P4).** Two pieces, 95.38 to 99.80 and 105.47 to 107.36. The second starts 0.06 s after
   "sometimes." (ends 105.41): test it; no piece of "sometimes" may be heard. The join is a jump cut on one camera: put
   a marker "HEAD LOCK at STOP 2" on it. End 2 or 3 frames after "else." with a hard cut (he trimmed the end hold off the
   last Speed raw cut himself).

**If any fallback is used, report the new length and the new Speed to Michael split.** The target is 50/50; the table
gives 51 to 49 as recorded.

Look at the first and last frame of EVERY placed span (promo frames, the Aspire show's own B-roll, the host, a fan's
face). Anyone under 18 other than the film's own subject is flagged and kept out of frame.

## Pauses
**Default: tight, by the house tool** (`beats.json` with `"tighten"` on, PLAYBOOK § 0 step 2), because he cut the inner
pauses out of the last Speed raw cut himself after delivery (`projects/speed-bought-mom-a-house/RUN.md`, "Changed after
delivery"). The pauses of 0.4 s or more, by the first reading: beat 1 has 0.58, 0.58, 0.94 and 1.06 s; beat 3 has 0.46
and 0.42 s; beat 6 has 0.40, 0.80 and 0.90 s; beat 7 has 0.72 s.
- Never cut inside a word or a breath that belongs to a word. Never inside beat 3's repeated-word runs.
- Every inner trim is a jump cut on one camera: add a marker "PAUSE CUT x.xx s (HEAD LOCK at STOP 2)" on each, with the
  seconds removed, so he can put any of them back.
- Report both runtimes (as recorded about 49.3 s; tight about 44 s) and the split for the cut you delivered.

## Sound
- **Work in silence.** "By ear" in this job means: a small.en word-level re-read on CPU plus level measurement. No playback.
- Beat 4's sound has never been measured: run the tone and hum checks on it. The scripts are in
  `research/aw-theory-book-2026-12-05/redo/proof/spec/tone/` (read its README; copy the scripts into your job folder to
  run them, never edit them there).
- Known: beat 2 (the seat) is clean. Beat 6 has one faint 0.7 s tone at 987 Hz at about PHM 1341.3 and a narrow line at
  48.8 Hz in both halves. Leave both alone at STOP 1 and say so in DELIVERY.md.
- **No Demucs and no model download.** v3 dropped the two old beats that had music and a hum. If beat 4 measures dirty,
  report it; do not treat it.
- Joints: cut at the measured points; note the room-tone floor of each file so STOP 2 knows what a music bed must cover.

## Markers (slots only; nothing is built)
- One marker per beat, and END.
- "HOOK TEXT SLOT (0 to about 3 s): 'Speed has Michael Jackson's problem.' (the cold readers' pick) OR 'Speed is today's
  Michael Jackson.' (Affan's wording). AFFAN DECIDES".
- On every cut between the two men: "LABEL SLOT (low, small): IShowSpeed, 2026" or "LABEL SLOT (low, small): Michael
  Jackson, 2003".
- The beat 4 picture marker, the pause-cut markers and the beat 7 head-lock marker, as above.

## Hard rules (Affan's and the hub's; any one broken = redo)
- **Premiere is shared and is HIS open project.**
  - Take `projects/_onyx-batch2-2026-10/.locks/premiere.lock` (mkdir, 15 s retry loop, your name and the time in
    `owner`) for EVERY Premiere window, and remove it when the window ends. Other builds may be waiting on it.
  - Read `lanes/premiere/quietgate.py status` inside the lock and obey it.
  - Never move his playhead. Restore his active sequence after every window.
  - Never overwrite a file Premiere has imported. `lanes/premiere/dialog-watch.py` closes import-failure modals: do not
    run your own closer.
  - After you hand over, write NOTHING more to the sequence without his go. If he edits it, the live sequence is the truth.
- **Never save the project. Never export.** Never `app.open`. Never close or restart Premiere or After Effects.
- **Work in silence:** no audio playback at all. ASR, `ffmpeg -f null`, astats and spectra only. Close any media tab you open.
- **ASR:** small.en on CPU, one job at a time under `projects/_onyx-batch9-2026-11/reactions/.asr-lock`, with free RAM
  at 2.5 GB or more. No large-v3, no GPU, no parallel jobs.
- **No downloads of any kind:** no yt-dlp, no YouTube API, no Instagram, no model files, no paid credits.
- **No exports or copies to C:.** Never kill a process you did not start.
- **Model: Sonnet.** Report the weekly usage meter at the start and at the end.
- **Censor:** flag any drug or self-harm word you hear. None is expected.
- **Write rules:**
  - Write only under `projects/speed-mj-cant-go-shopping/`.
  - Never edit `research/aw-theory-book-2026-12-05/`, `research/aw-speed-2026-12-04/`, the two older Speed job folders,
    `projects/katherine-never-got-over-him/`, HUB.md, LESSONS.md, RESULTS.md, memory or lab-notes. Report findings instead.
  - Commit nothing. No push, stash, reset or branch switch.
- Start every message to Affan with "Affan". Plain everyday words.
- Build on these defaults and put questions in the report. Do not stop to ask, unless a hard rule would break.

## Deliverables and STOP
1. `projects/speed-mj-cant-go-shopping/RUN.md` with a "▶ STATUS: resume here" block, rewritten at every milestone. It
   carries the heard words per beat, the edge-test table (each tight edge: clean, or which fallback), a "Decided without
   Affan" list, and everything skipped with its reason.
2. The sequence placed and read back = PASS (`premiere/READBACK.md`), on the state you delivered.
3. Proof under `proof/`:
   - the first and last frame of every span;
   - the beat 4 cover and the beat 6 crop at 5 fps;
   - both lag measurements;
   - the loudness table and beat 4's sound check;
   - the silent re-read of the assembled cut, rebuilt from the read-back in and out points.
4. `DELIVERY.md`: the runtime (as recorded and as delivered), the Speed to Michael split, any line heard differently
   from the table, any fallback used, what you decided without him, and his open calls for STOP 2: the hook wording, the
   beat 4 picture, the title ("Why Speed Can't Go Shopping" or "Speed Has Michael Jackson's Problem"), any pause he wants back.
5. Your final report: the result and the paths in the first two lines, then "watch it in Premiere, then Ctrl+S". It
   reaches the session that started you (aw-theory-book), which checks READBACK.md and tells the AW hub. Message the hub
   (`local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`) yourself only if you are blocked on a shared lock or a hub-owned file.

**STOP at STOP 1.**
