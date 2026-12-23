# @affanwizu: lessons

Format: *lesson → change made → file*. Newest first. A lesson that repeats becomes a rule in
`deep-talks-style.md` / `roman-urdu.md` / `PLAYBOOK.md`.

## 2026-12-19: I wrote "yaar"; he types "yar" (ABW12 Sequence 06 → 05)
- **Lesson:** count his spelling before writing a common word, because my default slips in. "yar" appears 69 times in delivered captions and "yaar" 3 times, all 3 mine on Seq 06. Likewise pese (20) vs paise (2), and kese (12) vs kaise (1).
- **Change:** `caption_qa.py` SPELLING now warns on yaar → yar, paise → pese and kaise → kese. Seq 06 was fixed, rebuilt and re-sent.
- **File:** `presets/instagram/affanwizu/caption_qa.py`; `projects/abw12-seq05-short/RUN.md`.

## 2026-12-18: `uv run` broke mid-session (ABW12 Sequence 06)
- **What happened:** every `uv run` failed with "too many temporary files exist at path …\AppData\Local\uv\cache", even though the cache held only 7 `.tmp*` folders. That broke `chin-line.py` and `build.py`.
- **Change:** run the script with its cached environment's python. For example, `C:/Users/affan/AppData/Local/uv/cache/environments-v2/chin-line-*/Scripts/python.exe workflows/chin-line.py <cut>`, and the same for `build-*` with `build.py`. `caption_qa.py` and `transcript_check.py` have no dependencies, so plain `python` runs them. The uv cache was not touched, because other sessions share it.
- **Also:** when you copy `asr_once.py` and `probe.py` to a new job, set `W =` in asr_once.py ONLY. A sed over both files rewrote probe.py's `W = [...sys.argv...]` line, and the probe re-read the full windows.
- **File:** `projects/abw12-seq06-short/RUN.md`.

## 2026-12-16: second echo request ("clean the audio up also its echoing a bit", ABW12 Sequence 03 C1553)
- **Lesson:** his "clean the audio up" on a caption job means the echo. On a tight cut, the hum, rumble and hiss checks came up empty, and with no real gaps the denoiser had nothing to profile. The Seq 31 settings (taps 30, delay 2, `SUP=1 GMIN=-9`) again gave about 42 % faster decay with no warble. Stronger suppression (`GMIN=-12 T60=0.45`) bought 9 % more decay for measurable warble.
- **Change:** these settings are now the @affanwizu default for an echo request.
  - Run: `SUP=1 GMIN=-9 <whisperx-venv python> -I dereverb_voice.py <A1 rebuild> <out> 30 2`.
  - First re-read the sequence, so the A1 rebuild is current.
  - Deliver the WAV and offer A3 + mute A1. Placement is still unanswered (Seq 31, and now this one).
- **File:** `projects/abw12-c1553-short/RUN.md`.

## 2026-12-15: the PC ran out of commit mid-job (ABW12 Sequence 04)
- **What happened:** 82 of 91 GB commit was held by other sessions' renders, ~80 Chrome processes, 41 Claude sessions and three idle earshot MCP servers (~2 GB each). Every separate large-v3 load died on `mkl_malloc`: 16 loads in an hour, then a decode died mid-run, then a child ffmpeg could not even start (0xC0000142) and the finished decode was lost because it lived only in memory. The PowerShell memory check also failed to start.
- **Change:** `projects/abw12-seq04-short/work/asr_once.py`:
  - ONE process loads the model ONCE and runs transcribe → windows → codeswitch (the preset script with the model handed in), then alignment.
  - Memory is read in-process (`GlobalMemoryStatusEx`); the load retries whenever ≥ 3.5 GB commit is free.
  - Each decode step retries with the model still loaded. `segments.json` is written the moment the decode ends. Child processes retry.
  - The lost decode was recovered from the log's `[fw]` lines. Copy this script for the next job on a busy PC.
- **Also:** a single word in a slowed clip (0.8x "execution", 1.2 s) passed caption_qa once the cue started at the word's real onset (the level profile). `qa-allow.json` was not needed.
- **File:** `projects/abw12-seq04-short/RUN.md`.

## 2026-12-15: "retime them": he slowed clips after the captions shipped (ABW12 Sequence 03)
- **What changed:** two clips went to 0.7x and 0.8x, and 0.15 s came off the head. Every cue after a slowed clip slides by its stretch (+0.33 s, then +0.67 s).
- **Change:** don't re-transcribe. Re-read the sequence into scratch, diff the clip source ranges against the old `sequence.json`, then map each cue old cut → source → new cut.
  - Source start = `i0 * sp`. Map back with `s + (src - a) / sp`.
  - Map the `start` and `end` times in `words.json` and `codeswitch.json` the same way so caption_qa checks against the new cut.
  - Keep the old files in `v1/`.
- **File:** `projects/abw12-seq03-short/RUN.md`.

## 2026-12-11: a live phone call in the reel, part of it sped up 4x (ABW12 Sequence 01)
- **New project:** ABW12 holds the reels from here on (Sequence 01 first). Same caption route.
- **A phone held to the mic is speech too.** transcript_check flagged DROP 66-77 s, and caption_qa failed a blank cue there (UNCAPTIONED 1.64 s).
  - The band-limited phone voice decodes to nothing inside the cut, because the snippet is 2 s long and quiet.
  - Decoded from the RAW around the clip's in point (+14 dB, 250-3600 Hz band), it was the PTA caller-tune message, "social media ka zimmadarana istemal ...".
- **Change:** for phone or speaker audio in a cut, decode the raw with 10 s of context before calling it ring tone, then map it back.
  - A clip with `sp` other than 1 in `sequence.json` stores `i0` in SPED time: raw second = `i0 * sp` (97.338 at 4x = 389.35).
  - The 4x stretch has no readable words, so it gets a blank cue.
- **Names:** "dhoonde" = Doomsday (the Avengers film), "chhabri bana" = chhapri pana, "baldu mai" = world mai. Venue names get one web check (Raiha CineGold Plex, Bahria Town Karachi).
- **File:** `projects/abw12-seq01-short/RUN.md`.

## 2026-12-10: a session ended mid-transcription (ABW11 Sequence 39)
- **Lesson:** the session ended while `run_all.sh` was running.
  - Three windows failed on `mkl_malloc` under memory pressure.
  - The dead redecode left the shared `.asr-lock` directory behind (made at 00:35). Every later decoder would have waited on it forever.
  - The words and 3 of 5 windows were already on disk.
- **Change:** on resume, first list the processes for whisper / redecode / transcribe / codeswitch / probe.
  - If none is running, `rmdir` the lock and re-run `run_all.sh`. It skips finished work: words.json exists, and windows already in redecode.txt are skipped.
  - Never clear the lock while a decoder is alive: it may be another session's.
- **Also:** codeswitch dropped 19.4-34.8 entirely, so those lines were timed from the windows. Two codeswitch-only ENGLISH warnings were dismissed:
  - "you know" at 36.0: no window heard it.
  - "even you ne universities": a mis-split of "universities".
- **File:** `projects/abw11-seq39-short/RUN.md`.

## 2026-12-08 (2): "Sequence 38" again, a different cut (ABW11)
- **Lesson:** a second "caps" on the same tab, hours after delivery, was a NEW cut: 18 clips of C1526 (38.55 s). The version delivered earlier had 15 clips of C1527. This is the second time a tab name hid another reel (MJ, 11-08).
- **Change:** promoted to a PLAYBOOK § 1 rule. Read every sequence into a scratch folder and diff it against the job. If it differs, open a new job named after the source. The delivered `abw11-seq38-short` stays as it shipped.
- **Also:** `codeswitch.json` hallucinated "tamkashan tariqe" over 9.6-30 s, and its prompt-led pass is not reliable on long English-heavy spans. Those 20 s were timed from the four ur/hi/en windows. HANGING on "underprivileged environment mai" came from long words, not missing ones, and splitting it 2+2 passed.
- **File:** `projects/abw11-c1526-short/RUN.md`.

## 2026-12-08: a timeline gap read as "speech level" (ABW11 Sequence 38)
- **Lesson:** `transcript_check.py` flagged SILENCE 30.50-38.32. A per-second check with `astats=reset=16000` printed about -31 dB there, which looked like dropped speech. But astats `reset` counts audio FRAMES, not samples, so those numbers were wrong. The GATE B command (`volumedetect` on 1 s spans) read **-91 dB**, which is digital silence. `sequence.json` confirmed it: no clip on any track from 30.53 to 38.32. It is a hole in his timeline, and the A2 music bed also ends at 30.53.
- **Change:** measure gaps only with the PLAYBOOK GATE B `volumedetect` command. A span that is empty on every track gets a blank cue (`@30.53 |`). The hand-off names the hole in case he means to fill it.
- **File:** `projects/abw11-seq38-short/RUN.md`.

## 2026-12-04: a censor word in a caption-only lane; a repeated emphatic word (ABW11 Sequence 34)
- **"suicide" in his own talk (the poisoned-apple example):** the standing rule censors drug / self-harm / suicide words in audio AND captions, but this lane never touches his audio. → captioned `s*icide` (the AW asterisk form, word still readable), audio left alone, and the bleep asked once in the hand-off. His answer sets this lane's rule.
- **"allegedly allegedly" spoken slowly (1.65 s) FAILED HANGING as one cue.** Second time a drawn-out delivery tripped the gate (11-24 was a list). → a repeated emphatic word gets one cue per repeat (0.8 s each passes); no words were missing.
- File: `projects/abw11-seq34-short/RUN.md`.

## 2026-12-01: "remove the echo from my mic" (ABW11 Sequence 31)
- **Lesson:** an echo request on a caption job is a voice clean-up of HIS cut, and the in-Premiere route (DeReverb on every A1 clip, as on the GTA 41 job) needs QE, which works only on the ACTIVE sequence. His active sequence was another job's ("GTA 48 - PC Didn't Wait"), and we never switch it. Then the bridge stopped answering mid-job (heartbeat fresh, ping timeouts), so the file could not be placed either.
- **Change:** `dereverb_voice.py` (WPE + gentle late-echo suppression, level-matched) runs offline on the lossless A1 rebuild that `sequence_reference.py` leaves in `%TMP%/seqref_<job>/audio.wav`; the WAV is sample-aligned to the sequence, so placement is A3 at 00:00 + mute A1. Judged by measurement, never by listening: room floor in quiet frames, fastest decay rate, quiet-frame bin jumps (warble). Seq 31: floor -6 dB, decays ~40 % faster, no warble.
- **File:** `presets/instagram/affanwizu/dereverb_voice.py`; job `projects/abw11-seq31-short/RUN.md`. Open: whether he wants it placed for him, and whether the strength is right by ear.

## 2026-11-26: voices on A2-A4 are not in the rebuild (ABW11 Sequence 26)
- **`sequence_reference.py` rebuilds V1/A1 only.** Seq 26 (a two-character skit) had 12 of his recorded voice clips on A2-A4 (Premiere "Captured Audio"), which the A1-only cut would have left uncaptioned. Read `transcript/sequence.json` for `a` clips with `t >= 1` before transcribing; mix them in at their `s`/`i0` (ffmpeg atrim + adelay + amix normalize=0) and keep only the mixed cut in `raw/` (build.py and caption_qa refuse two files there).
- **A skit that is all character dialogue gets no quotes** (quotes mark speech inside narration); said in the hand-off so he can overrule.
- His Roman spellings `caption_qa --fix` applies: hogya, kardo, karhe (kar rahe).

## 2026-11-24: a whole English sentence can vanish from every Urdu-side pass (ABW11 Sequence 23)
- **49.4-53.9 s was English** ("if you have these kinds of opinions, you're going to be treated like this, so it's better not to have them"). The ur pass TRANSLATED it into Urdu (اعتقادیں, لہذا), WhisperX garbled it, and the English listener (codeswitch) returned NOTHING for those 4.5 s; only the en window and the hi transliteration ("if you hai this kind") kept it. When the codeswitch words have a hole inside continuous speech, read the en window there before writing.
- **A slowly drawn-out list fails HANGING** ("movies games shows", 0.72 s/word): check the envelope; if nothing is missing, merge the words into the neighbouring lines instead of probing.

## 2026-11-18: digits fail the HANGING check (ABW11 Sequence 13, Urdu mix)
- **"8.1 million views" FAILED caption_qa as HANGING** (2.4 s under 3 words): the digits pack "eight point one" into one word, so the check counts too few. Joined it with the next words ("8.1 million views 30 days") instead of hunting for dropped speech; the English listener had all of it.
- **The v2 two-layer geometry (Urdu 48 @ y1346, caps @ y1420) fits a two-framing reel** (Scale 100 + a punch-in) without change; re-measure the Urdu max descent per job (28 px on both Seq 10 and 13).

## 2026-11-17: the Urdu mix (two-layer) style is NOT for funny videos (ABW11 Sequence 11)
- **His call on Seq 11 (an airport comedy bit): "caps but it normal style this is a funny video so it wont suit".** The two-layer Urdu mix look (small Urdu over ALL CAPS Roman, glow) is for the talks; a comedy reel keeps the single-line yellow .srt. When he doesn't say which, ask nothing: a comedy bit = normal style, a talk = whatever he named last. → `presets/instagram/affanwizu/bilingual/README.md` (scope line).
- **Probes run with the whisperx venv python** (`~/.cache/video-editor/whisperx-venv/Scripts/python.exe -I work/probe.py ...`); the system Python has no faster_whisper and would only die at import once it gets the lock.

## 2026-11-16: two-layer captions in Premiere: the glow looked 3x stronger than the preview; his look notes (ABW11 Sequence 10 v2)
- **"too glowy, I want a subtle glow like how that guy had", on the layer he placed:** the glow was the reference fit, but Premiere composites partial alpha in LINEAR light (`compositeLinearColor`, gamma 2.4, `lanes/premiere/lab-notes.md`) and a browser/ffmpeg preview blends in sRGB. Over his black shirt that tripled the halo. His screenshot matched a linear simulation, not my preview, so the preview cannot be the proof for a Premiere layer. → `presets/instagram/affanwizu/bilingual/linfix.py` (per-pixel alpha remap over the measured background, exact for the black shadow) runs between `render_cues.mjs` and `assemble.py --alpha`; the burned preview is built from the UNfixed cues.
- **His look notes, same evening:** add the drop shadow (the yellow style's own, `3.75px 4.25px 1px #000`, drawn above the glow), Urdu SMALL (72 → 48 px: it now reads narrower than the Roman line), the Roman line in ALL CAPS (`roCase: uppercase`). → `bilingual/README.md` params; the single-line .srt stays lowercase.
- **Fix the gap from measured ink, not by eye:** render each line alone (`hide`), take the Urdu's max descent across all cues (28 px at 48) and the caps height (34), then place the Urdu baseline for a 12 px minimum gap.

## 2026-11-16: Urdu captions with his Premiere open: one large-v3 process at 2 threads, queued on `.asr-lock` (ABW11 Sequence 09)
- **The 11-14 lab-notes rule ("no large-v3 while he is in Premiere; medium.en") cannot apply to Urdu**: medium.en hears no Urdu. What it protects against is several 8 GB decoders paging his Premiere out. So: ONE unbatched faster-whisper large-v3 int8 process at `cpu_threads=2` (~2.3 GB working set), taking the machine-wide `.asr-lock` (`projects/_onyx-batch9-2026-11/reactions/.asr-lock`, `os.mkdir`) with a memory guard (phys ≥ 3 GB, commit ≥ 4.5 GB), then the ur wav2vec2 alignment. → `projects/abw11-seq09-short/work/transcribe_fw.py`. Ran at 5.3 GB physical / 6.1 GB commit free with Premiere + Media Encoder + Photoshop open; nothing hung.
- **Queue the rest behind the same lock** (`redecode.py`, `codeswitch_pass.py` wrapped in `until mkdir lock`, `probe.py`), all launched at once: they ran strictly one after the other, ~25 min for a 69 s reel.
- **WhisperX dropped a whole "theek hai"** after "public figure" (5.68-5.94); the hi window and the English listener both had it, two probes confirmed it. Read the hi line and codeswitch.json even where words.json has no gap.

## 2026-11-14: "remake the captions, I've removed some bits" = remap, don't re-transcribe (ABW11 Sequence 06 v2)
- **Read the live sequences first:** the project had moved on (Sequences 03 and 05 now hold other videos, the active one was a new Sequence 07); only Sequence 06 was shorter in its V1/A1 (150.567 -> 141.783 s; its 158.9 s end was an adjustment layer on V2).
- **Remap by source time.** Save v1 (`v1/`), re-run `sequence_reference.py`, map every v1 caption start and word through v1 clip -> source -> v2 clip (`projects/abw11-seq06-short/work/remap_v2.py` + `make_v2.py`): cues fully inside a removed span drop, the rest shift exactly. Then re-decode ONLY a window around each join on the v2 cut (`work/probe_v2.py`) to settle the lines that straddle a cut: 3 of his 5 cuts were pauses, 2 took words ('wo' before 'organic hain'; 'yar' + a 6.7 s stretch). Whole job ~15 min instead of a 40 min re-transcription.
- **His punch-ins move the chin:** median y1058 -> y1069 with 16 framings up to 180 %; kept the v1 baseline (+11 px is noise) so his track style holds.

## 2026-11-14: a 150 s reel on a busy machine: 2 threads, one window per process (ABW11 Sequence 06)
- **mkl_malloc is about MKL threads, not only free RAM.** The window re-decode died at model load / encode / generate with 6-7 GB physical and 12+ GB commit free; the same window decoded first try with `WhisperModel(..., cpu_threads=2)`. Long reels: one process per window at 2 threads, a runner that skips finished windows and never starts a second decoder. → `projects/abw11-seq06-short/work/redecode_one.py` + `run_rest.sh` are the recipe. `codeswitch_pass.py` has no thread flag: run it with `OMP_NUM_THREADS=2 MKL_NUM_THREADS=2`.
- **TaskStop does not kill a bash script's loop on Windows, and the kill pattern must match `bash.exe" run_rest.sh`** (not `bash run_rest.sh`): three runners ended up decoding at once. Kill by `Name='bash.exe' -and CommandLine -match 'run_rest\.sh'` plus the python children, then count zero before restarting.
- **HANGING on a slowly said phrase is not always missing words.** Measure the envelope first: "lifestyle based" had pauses between syllables (life / style / based); split it into two cues instead of hunting for words.
- **Read a brand from the source, not from Whisper:** لونو / لونہ / لونا = LUNA Coffee (Karachi), checked on the web; the ur/hi windows also wrote "luna" in Latin letters.

## 2026-11-14: no `?` in yellow captions; one decoder at a time (ABW11 Sequence 05, ABW10 Sequence 52)
- **I shipped two `?` on Seq 52** ("bhi rakhna hai?", "pata mai kia karta?"), against `roman-urdu.md` § Hard rules (no commas, full stops or `?`, read off his 211 reference lines). His Oct 7 rule for "all videos" (memory feedback-caption-punctuation) keeps `?`, so the two conflict: ASKED him 2026-11-14; until he answers, no `?` in yellow. `caption_qa.py` does not check punctuation, so it passed. Rebuilt without them; before every build, grep the TEXT of the `@` lines for `[?,]` and for a full stop that is not a decimal.
- **Numbers: digits plus his word, no thousands comma.** His references write `10 15 hazar`, `3 million`, `50 hazar ki`, `100 out of 100`; Seq 06 shipped `33,000` / `86,000` and was rebuilt as `33000` / `86000` (decimals like `1.2 million`, `1.5 lac` stay). Older jobs (Seq 09, 11, 20, 22, 32, 39) shipped comma numbers and were not reopened.
- **Two large-v3 decoders at once = mkl_malloc at 8 GB free:** `codeswitch_pass.py` and `work/redecode.py` side by side killed the re-decode. Run them one after the other.
- **A hook that WhisperX loops ("apni apni …" ×10) is re-decoded on its own** in short windows (0-3, 0-6, 2.4-8.4 s); stop as soon as two languages agree. → `projects/abw11-seq05-short/work/redecode2.py`.

## 2026-11-11: names are tested with a prompt, not chosen by one (ABW10 Sequence 52)
- **For an unclear name, decode it twice, with and without a prompt listing the candidates.** A name the prompt cannot pull in is not the name: "Aroob/Jatoi" in the prompt left "Ekra" and جسٹرالیوی untouched, so the captions read "mrs iqra" and "sistrology" (the en pass's "sister of astrology"). → `projects/abw10-seq52-short/work/redecode2.py` is the recipe.
- **The en window's sense beats the ur/hi letters on a short word:** ur + hi heard باہر / बाहर ("baahar"), the en pass "every vlog" → "har vlog mai".

## 2026-11-10: a DROP flag can sit AFTER the real gap (ABW11 Sequence 03)
- **WhisperX skipped 9.6-12.7 and slid the NEXT sentence 3.2 s early to fill it**, so `transcript_check.py` flagged the hole at 12.55-17.40, where the slid words had come from. On a DROP, re-time the whole run from the gap's last good word to the first word after it from the ur + hi windows, not just the flagged span. → job `projects/abw11-seq03-short/` (0-17.2 s timed from `work/redecode.txt`).
- **A repeated phrase collapses into one stretched word** ("aise haath daalte the" said twice → one 0.86 s "تھے" at p0.33): the long-span warning in transcribe.log is the tell.
- **New project:** ABW11 holds the reels from here on (Sequence 03 first). Same caption route.

## 2026-11-08: a reel inside a sequence named for another job (ABW10 "MJ Showed His Mother - raw cut v2")
- **The tab name is not the job: read the sequence first.** He reused an AW Short's sequence (MJ, already built and delivered) for a new Urdu reel (31 clips of C1437.MP4); only the read-back showed it. A "caps" on a sequence carrying another job's name = read V1/A1 before choosing the caption style or touching that job's files. → job `projects/abw10-c1437-short/` (named after the source, the sequence name would mislead).
- **The codeswitch prompt echoes "video script" into mid-sentence spans** (21.0, 26.0 here): the en window heard "They also pay the most tax". An ENGLISH warn on a prompt word = check the en window, then dismiss.

## 2026-11-07: an 8 s drop on a 1x rant, and a HANGING word that had moved (ABW10 Seq 46)
- **WhisperX can lose 8 s mid-sentence on a plain 1x take** (8.65-16.95) and write a confident wrong run across a cut (31.85-40.4). `transcript_check.py` DROP caught the first; only reading the windows caught the second, so read them even where words.json looks full. → PLAYBOOK § 2.
- **HANGING on one word = check the word's own edges before hunting for missing words.** "continuously" was 41.80-42.40, not WhisperX's 42.03-43.09; the rest of that span was the next word. A loudness envelope + a 6 s and a 10 s window settled it. → work/redecode2.py is the recipe.
- **Same-shape Urdu letters hide the real word:** سر = "sur" (tune) not "sar" (head); گلوانا = "bulwana"; کسی = "kesa". Read the sentence, then flag it.

## 2026-11-05: WhisperX out of memory → the unbatched fallback (ABW10 Seq 43)
- **WhisperX out of memory on CPU (mkl_malloc / segfault, four runs, ~3-5 GB free with Adobe apps open) → unbatched fallback.** faster-whisper large-v3 int8 with `chunk_length=10`, `condition_on_previous_text=False`, `vad_filter=False`; `del` the model; then `whisperx.align` with the ur wav2vec2 model; write the same words.json. Change → `projects/abw10-seq43-short/work/transcribe_fw.py` is the recipe. It worked first try; it's weaker on fast openings (lost 3 words), so the 10 s windows stay mandatory.
- **A second چاہیے can be "chahe" (whether):** "karni chahye / chahe wo wrestling ho". Spelling kept apart.
- **His English endings decode as Urdu nonsense:** "boxing kick boxing / whatever it doesn’t matter" came back as کے باکسنگ وہی تھا ڈازن میٹر. Sound it out before trusting the letters.
- **A connector said right before a silent still belongs to the line before it** ("usne slip kar dia or" | still | "usne wahin se"): the aligner had moved "or" across the still; caption_qa UNCAPTIONED caught it, silencedetect set the edge.

## 2026-11-02: re-decode in 10 s windows, never the whole cut (ABW10 Seq 37)

- **A single faster-whisper pass over a 45 s cut (vad off) hallucinated after ~30 s** (hi turned into nonsense from 19 s, ur jumped
  from 33.5 to 44.7 s). → re-decode in overlapping ~10 s windows (`projects/abw10-seq37-short/work/redecode.py`). Note: the venv
  python with `-I` ignores PYTHONUTF8, so the script must `sys.stdout.reconfigure(encoding="utf-8")`.
- **A deliberate list repeated for the joke trips LOOP** ("football chal rha hota hai" ×2, "hockey chal rha hota hai" ×2):
  real when every decoder hears the same count; keep it, one line per repeat, and say so in the hand-off.
- **اجتماعی "ijtimai" is heard as استعمائی / इस्तेमाई "istemaai"** by every decoder (even prompted toward English). Flag it.

## 2026-10-31: a dropped reply hides inside a STRETCHED word (ABW10 Seq 35, jealous-uncle skit)

- **WhisperX dropped a whole 1 s reply ("haan yar sahi hai yar") and stretched the next word ("beta", 0.86 s) over the hole**,
  so `words.json` had no gap and `transcript_check.py` printed "OK: transcript complete". Only the English listener
  (`codeswitch.json`) heard it; ur + hi + en wide re-decodes confirmed it. → habit: read `codeswitch.json` line by line
  against the draft every job, and treat any single WhisperX word longer than ~0.6 s as a suspect gap. Line starts at a
  disputed boundary come from the speech envelope (20 ms RMS), not from faster-whisper's word times (0.1-0.3 s early here).
- **Whisper's ونڈا / بھنڈا / بندہ at a clause start was "warna"** (wide ur window + en "Otherwise" twice).
- **A reel that is ALL one character's dialogue quotes every line** (skit rule), the quoted thing inside it ("ke mai videos
  banata hun") included, one pair per line.

## 2026-10-28: a sung chant is not missing words (ABW10 Seq 33)

- **A sung or drawn-out phrase fails HANGING with nothing missing** ("good morning teacher / assalam o alaikum", 2.1–2.4 s for
  3 words, sung once: ur + hi + en re-decodes agree). → `caption_qa.py` reads `<job>/qa-allow.json`
  (`{"hanging": [{"t": <cue start>, "reason": "..."}]}`) and prints those cues as ALLOWED with the reason. Use it only after a
  three-language re-decode proves the words are all there; splitting the line is still right when it matches the delivery
  (Seq 22's slow list, Seq 24's "banger").
- **His spelling of baithe is "bethe"** (roman-urdu.md), also when Whisper hears a fast "bethe bethe" as پیٹے پیٹے.

## 2026-10-27: the gate must know clip speed too (ABW10 Seq 30)

- **A slowed clip stretches every word** (his comic beats are 0.8x: `reference-humor-style`): "minus 9,675" held 4.5 s of
  speech for 7 spoken words, so caption_qa FAILed HANGING although all three decoders heard every word. → the hanging check
  scales the speech under a cue by the A1 clip speed from `transcript/sequence.json` (slowed clips only; sped-up clips are
  not tightened). Seq 12 re-checked: still PASS.
- **Skits: every line of spoken dialogue gets its own quotes, narration none** ("dusra aye ga na / ur ke aye ga achanak" is
  narration; “wo 678 tha” is a line).

## 2026-10-23: names come from his screenshots (ABW10 Seq 22)

- **When the reel shows screenshots, read them before writing a single name.** Seq 22's V5 carried 13 of them: the photo
  at 0–5 s settled "arslan ash" (Whisper: ارشلین ایش / "Arsalan Ash"), the event poster "IMMAF" (the English listener:
  "IMMF"), the fundraiser card "gohelpme.pk" and "7 lakh PKR". → PLAYBOOK habit: export the V2+ stills and read them first.
- **A slow spoken list is one item per line** ("registration / tickets / nutrition"): on one line, 2.3 s for 3 words reads
  as missing words to the gate, and it is also how the list is said.
- **Known false warning:** the English listener sometimes echoes its own prompt sentence ("video script nahi ki")
  mid-segment, which `echoes_prompt()` misses (Seq 20 + 22) → caption_qa warns "heard script". Warning only; fix the filter
  if it ever produces a FAIL.

## 2026-10-23: a reel that READS OUT comments (ABW10 Seq 20)

- **Read-out comments and imitated pitches are quoted speech:** every line gets its own pair of quotes (BELIEVE's
  `“aby yar mukao ya isko”` / `“jaldi jaldi karo”` / `“ghar chalo yar”`), not one pair spanning the lines. → applied; the rule
  is already in `roman-urdu.md` § quotes.
- **`caption_qa.py` counted a web address as one spoken word** ("AyanGFX.com" = 1.52 s of speech → FAIL HANGING). It is said
  "ayan G F X dot com". → `spoken_words()` counts an address by its parts (caps run = letters, each dot = "dot" + tld).
- **WhisperX on a 3-minute monologue dropped three stretches and looped once**; one batched hi + en re-decode of every gate
  flag (15 windows) resolved them all before a line was written. On CPU it took ~13 min while another job shared the CPU:
  for long reels, batch the windows once rather than re-decoding spot by spot.

## 2026-10-20: "bruv what are these shitty captions" (ABW10 Seq 12) — speed-changed clips + a late first cue

- **Every A1 clip was at 1.1x or 0.8x, and Premiere reports a speed-changed clip's `inPoint` DIVIDED by the speed**
  (the 0.8x clip read 250.04 s on a 215.7 s file; the real in point is 250.04 × 0.8 = 200.03 s). The rebuild pulled the wrong
  stretch of the take for all 15 clips: 9.4 s of speech instead of 33.6 s, so the reel got 10 captions of the wrong words.
  → `sequence_reference.py` reads `getSpeed()`, cuts at in × speed, plays the audio through `atempo` at the clip's speed, and
  ABORTS when a clip returns less audio than its timeline length. Same quirk logged in `lanes/premiere/lab-notes.md`.
- **Premiere lays an .srt's FIRST CUE at the drop point, not at 00:00.** v1 started with an empty `@0.00 |`, its first cue sat
  at 4.13 s, and every caption landed 4.13 s early. → the first line always starts at `@0.00` (their own rule: the first
  line shows from frame 0); `build.py` prints a ⚠ when the first cue is later than 0.
- **The picture rebuild gave each still ONE frame**, shifting every later frame (chin read y1330, true y1270).
  → stills are looped for their timeline length (`sequence_reference.py`).
- A gate that only checks LENGTH (GATE A) can't see a wrong in point: the audio was exactly 40.583 s and mostly the wrong
  words. What caught it was the creator's waveform vs my "9 s of speech". → when speech is under ~half the cut on a talking
  reel, treat the rebuild as suspect before captioning (now also enforced by the short-clip abort).

## 2026-10-11: a "captions" sequence on his own camera take can be ENGLISH (Seq 44)

I assumed Urdu (every earlier caption job on his C-/CAM- takes was an @affanwizu reel) and started the `--lang ur` pass;
he stopped it: *"its an english video"*. → PLAYBOOK § 1 already says to confirm the language: do it FIRST (listen to a
few seconds or let Whisper detect it) before any Urdu pass, and ask the style when the language is English. His pick
for that English vertical: the plain **white** style as an .srt track (`projects/seq44-short/RUN.md`).

## 2026-10-19: first ABW10 job (Sequence 09) — a loop at the very START, and the loop window

The Urdu pass looped the opening ("dekhne ke liye bhi difference hota hai, meri shuru mai" ×3, 0–7 s) and the 15-word loop
window missed it (a 7-word phrase repeated 3 times spans 14 words). → window 17 words in `transcript_check.py` and
`caption_qa.py`: catches it, the Seq 26 loop and the middle loop here, and stays quiet on Seq 42–51 and the four reference
reels (rhetorical repeats like "phir mene… phir mene…" sit further apart). The English listener had the real opening.
Also: a new project number holds other channels' work (ABW10 = Onyx reactions too) → check frame, tracks and language
before forcing `--lang ur`, and prefix the job with the project (`abw10-seq09-short`).

## 2026-10-13: the ending dropped a 4th time (Seq 51) → `transcript_check.py`

Seq 17, 20, 29 and now 51: WhisperX stops before the cut ends and squeezes the last sentence early (Seq 51: words end at
163.1 s, 4.7 s of speech after, "sunglasses mene promote kardi… mai khud pehnta hun" lost). The checks that caught it lived
in session scratch scripts. → `transcript_check.py` (preset) runs Gate B + the ending rule + loops + true silences in one
command and prints what the English listener heard in each bad window (on Seq 51 it printed the missing ending verbatim).
Also from Seq 51: two TIMELINE GAPS = two silences (27.05–35.88, 42.85–49.15) get explicit `@<sec> |` lines so no caption
hangs over a gap; "easy mode" (آسان موڈ) and "something in return" (heard "in it") restored.

## 2026-10-11: tool bug — the rebuilt cut had NO picture (Seq 47)

`sequence_reference.py` joined the V1 clips with the concat demuxer straight off the camera file. This camera's
`CAM_*_D.MP4` (4K HEVC 29.97) also carries a 1280×720 MJPEG thumbnail as a second video stream, and through the demuxer
the picture came out EMPTY: the reference was audio-only, so `chin-line.py` crashed (IndexError) and build.py would have
had no frame grid. → the picture is now built per clip from the main stream only (`-map 0:v:0`), each clip with its
own Scale/Position, then joined; the tool now refuses to finish if the result has no video stream. Regression check:
Seq 42 measures chin y991 vs y998 before (keyframe-exact framing now).

## 2026-10-11: "2 words per layer" (Seq 45) — one request so far, not yet a rule

The creator asked for Sequence 45 at 2 words per layer. Splitting each 5-word line on its own left 50 one-word scraps and 44
layers under 0.25 s (unreadable). What worked: time every word, then pair BY HAND on natural units across the old line
breaks; allow 3 words only for a verb chain said too fast to split ("kar rha hun" = 0.18 s) or to keep a negation with its
verb ("ni ayen ge"); never leave a layer under 0.2 s. Result: 153 layers, 98 × 2 / 35 × 3 / 20 × 1, median 0.45 s on screen.
If they ask for it again, it becomes a `--max-words 2` mode for this channel (with that pairing logic) and a PLAYBOOK rule.

## 2026-10-10: tool bug — captions snapped to a 0.1 s grid (Seq 31, 32, 41, 42)

`build.py` snaps every caption switch to the reference cut's frame rate. The long-sequence rebuild (Seq 31's
`rebuild2`, then `sequence_reference.py`) wrote its picture at 10 fps (it only fed `chin-line.py`), so every switch
landed on a 0.1 s grid: up to 50 ms off, 21 ms on average (the creator's own switches sit ~34 ms from the word).
→ `sequence_reference.py` now reads the sequence's own frame rate (`seq.timebase`) and writes the picture at it.
Seq 41 and 42 were rebuilt and re-sent; Seq 31 and 32 shipped on the 0.1 s grid (their captions.txt has since been
edited outside this job, so they were not regenerated without asking).

## 2026-10-06: the ending drop, third time (ABW8 · Sequence 29)

`words.json` stopped 6.6 s before the cut (25.9 vs 32.5 s) with 6.3 s of speech in the gap; "jo professional hai wo"
was pulled 6.7 s early and the seven seconds before it were gone. Three of the last six caption jobs (Seq 17, 20, 29)
had this exact failure; the § 2 rule (re-decode the last 6–10 s whenever the last word ends > 1 s early) fixed it
in one pass, and `caption_qa.py` would have failed the raw version. If it keeps repeating, automate the tail
re-decode inside `codeswitch_pass.py` instead of doing it by hand.

## 2026-10-04: Seq 25 + Seq 26 — the stand-in list grows, and a loop precedes a drop

- **Seq 25:** "especially pakistan mai" came back as خاص طور پر; the CONNECTOR warning found it on the first try.
- **Seq 26:** the Urdu pass LOOPED ("edit karta tha iske liye" ×3) and then dropped 5.6 s of speech; four English
  phrases were translated: "the reason … is because" → اس کی وجہ ہے کہ, "but" → لیکن, "no offense to editors, it's
  just that" → ایڈیٹروں کو کوئی فرق نہیں …, "and that's a fact" → اور یہ ایک حقیقت ہے.
  → `caption_qa.py` now warns on a LOOP (same three words 3+ times within 15 words: zero hits on the four reference
  reels) and knows وجہ / فرق نہیں / حقیقت as stand-ins. Loops came before missing speech on Seq 11 and Seq 26:
  whenever one fires, re-decode the loop plus the next few seconds wide.

## 2026-10-02: the misplaced ending repeated (ABW8 · Sequence 20)

Second reel in a row (after Seq 17) where WhisperX dropped the second-last sentence and placed the last one 3.5 s
early: `words.json` ended at 30.9 s, the cut at 34.8 s, and the tail measured −23.4 dB (speech). Caught by Gate B;
`caption_qa.py` would also have failed it (UNCAPTIONED after the last caption). A repeat → now a PLAYBOOK rule
(§ 2 Gate B: when the last word ends > 1 s before the sequence end, re-decode the final 6–10 s and time the
closing lines from it).

## 2026-10-01: learning pass on four finished reels (Khayal, balcony, BELIEVE, UNi; 211 lines)

The creator's brief: *"you translate the English bit into Urdu"*, *"learn how I do captions"*, *"some caption
layer is extended too long while the next speaking bit has started"*. All 211 of their lines are now ground truth
with frame-exact timing in [`reference/`](reference/README.md), pulled from the exports by `extract_captions.py`.

1. **The timing rule was never the problem.** On Khayal (= my Seq 15) they kept the switch time of all 52 lines
   they didn't reword, every one within a frame. On their own reels the switches sit within ±0.1 s of WhisperX's
   first-word start. → rule confirmed, nothing changed → `deep-talks-style.md` § Timing.
2. **"Hanging" captions are dropped speech.** Whisper drops a stretch, so the line before it holds over words it
   doesn't show: Seq 15 `aye age ni` held 5.1 s over four lines. Their own lines never carry more than 0.78 s of
   speech per word. → `caption_qa.py` measures speech with Silero (independent of Whisper) and FAILS a line over
   0.45 s × words + 0.6 s, and any speech with no caption (in a gap, before the first line, after the last).
   Zero false alarms on their 211 lines. On my shipped work it found Seq 15 `aye age ni`; Seq 11 "founder explains
   the science of perfumes in an entertaining way" (missing); Seq 17 "2 million followers", "she is the
   attraction, right? she is the marketing" and **the whole closing sentence**, which I had placed 3.7 s early.
3. **English: Whisper keeps his nouns (spelled phonetically) but TRANSLATES or DROPS his connector phrases.**
   doesn't mean → ایسا, it's just that → ایسی طرح (translated); most likely, but, as such (dropped). Quoted lines
   ("aby yar mukao ya isko") dropped whole; six `bohat` collapsed to three.
   → `codeswitch_pass.py`: a second listener with a code-switched prompt on every ≤10 s chunk. Measured: 19/34
   English test phrases kept in English vs 3/34 without a prompt. It also hallucinates (it pasted the prompt into
   BELIEVE and UNi and skipped 8 s of Khayal), so it is never the transcript, only a check: `caption_qa.py` warns
   on every English word it heard that the caption on screen doesn't show (leaked fragments filtered by p < 0.2 or
   impossible durations). It flags my Seq 15 "it's just that" / "choose", stays quiet on their reels.
4. **Their spelling, counted on their own typing** (→ the 🔒 table in `roman-urdu.md`, `caption_qa.py --fix`):
   joined `aapko aapke aapne isme jisme iska usne` (split forms: 0), `or` never `aur`, `kia` for what/did, `lye`,
   `chahye`, `hazar`, `lac`, digits for every number, curly apostrophes in English contractions, quotes around
   quoted speech (one pair per line) and around a weighted English word (`aap “destined” hain`).
5. **Phrasing:** median 4 words (BELIEVE 3), max 6, a line on screen a median 0.9 s. They break at the breath even
   when it strands `aap` at a line end.
6. **Builder bug fixed:** a last line keyed by `@<sec>` past the transcript's end got an end time BEFORE its start
   (Seq 17 v2). It now holds to the end of the cut, as all four reference reels do → `build.py`.

**Seq 17 re-delivered as v2** with all of the above (176 cues; v1 kept as `seq17-short.v1.srt`).

## 2026-09-30: WhisperX drops speech silently (ABW8 · Sequence 17, 169 lines)

Two lessons, both now hard gates in `PLAYBOOK.md` § 2:

1. **A concat rebuild closes the sequence's gaps.** Seq 17's 74 clips sum to 181.65 s but the sequence
   runs 184.92 s — one 3.27 s gap at 175.4 s. The first rebuild concatenated the clips and came out
   181.65 s, which would have pulled every caption after 175 s three seconds early. Fix: insert
   `color=black` + `anullsrc` per gap, then check the rebuild's duration against the sequence end.
   → GATE A.
2. **A "pause" in `words.json` can be dropped dialogue — measure it, don't trust it.** Two gaps
   (8.5→15.0 s and 48.9→53.2 s, 11 s total) read −27 dB mean, the same as the take's speech; real
   silence in the same file reads −55 dB. WhisperX had simply dropped them, with no warning. The
   recovered lines carried the reel's core statistic ("follower count hai 350,000 … jo views hain,
   in mai difference bohat zyada hai") and its pivot ("she already has two million followers — for
   the last eight reels ni aye"). A caption pass that trusted the first transcript would have shipped
   a reel missing its argument. → GATE B.
   - **Re-decode WIDE spans.** A 3.4 s slice of 45.6–49.0 invented "2 million followers ke liye aakhri
     aath reel"; the 42.0–58.5 slice around it read the same audio correctly. Short windows hallucinate.
   - The main pass had also **mis-placed** words: "aap agar yahan reels pe jayen…" sat at 45.8 s in the
     first transcript and at 50.0 s in the clean re-decode. When a span is re-decoded, replace the whole
     window, never just the empty part.

**ASR fixes this job** (context repair, per `roman-urdu.md`): `pachpan se` → **bachpan se**,
`پیچھ` → **page**, `سٹرونگس` → **strongest**, `ایسیل ایسٹھیٹکس لینک` → **SL Aesthetics Clinic**,
`شاہستہ لوڈی` → **Shaista Lodhi**, `وچیز نوٹ بینگ یوٹلائز` → **which is not being utilized**,
`دیکھ رہو نا` → **dekh rahe ho na**, and a restored `se` in "sab se strongest point".

## 2026-09-29: the creator's caption corrections (ABW8 · Sequence 15, 68 lines)

**52 of 68 lines (76 %) shipped verbatim.** Every edit found was one of three kinds:

1. **A NEGATION MUST NEVER BE SPLIT FROM ITS VERB.** I wrote `aye age ni` / `barh pa rahe`; they made the
   second line `nai barh pa rahe`. A caption that ends on `ni`/`nai` and continues the verb on the next line
   reads as two broken halves. → keep `ni + verb` in ONE line, even at the cost of a 6-word line → `roman-urdu.md`.
2. **They restore the connective I trimmed at a line head**: `aap under perform` → `islye aap under perform`;
   `to aap excel` → `usme to aap excel`. When a line starts mid-clause, keep the connective that ties it back.
3. **Real words beat ASR guesses**: `ragre yar` → `ragre jarhe ho`, `fail hua tha` → `fail hojata tha`,
   `aap is ke liye` → `aap us ke liye`, `aap apni` → `aap apne lye`, `aap destined hain` → `destined`.

**Spellings confirmed by their own typing:** `islye`, `lye`, `jarhe` (ja rahe), `hojata`, `usme`, and `nai`
alongside `ni` — they did NOT change any of my `ni` spellings, so both stay valid; `ni` remains the default.

**Reading a learning pass out of the project file (method note):** Premiere stores caption text in a binary
Source Text blob; ExtendScript `getValue()` returns nothing usable and a live read of >~40 clips truncates.
The route that works: gunzip the .prproj, attribute every `AE.ADBE Text` layer to its clip `<Start>` (objects
are serialised flat, so an `ObjectRef` belongs to the nearest preceding `ObjectID`), then match by TIME against
the delivered lines. **Caveat: sequences in the same project share timeline positions, so a match must also
beat a text-similarity check** — 6 lines stayed unresolved because Sequence 10/11 captions sit at the same seconds.

## 2026-09-19: learning pass on the SHIPPED reel (Sequence 18 → `ameer.mov`)

The creator's goal: raw file in, finished reel out, nothing touched by hand. Everything they did by hand this time
is now written down in [`reel-recipe.md`](reel-recipe.md), so it can be automated next time:
- **Cut:** a median −169 ms on every tail and +69 ms on heads. Take choices all stood. → `POLISH_TAIL_MS=20 POLISH_LEAD_MS=15`
  (new env overrides in `polish-boundaries.py`) → `PLAYBOOK.md` § 0.
- **Frame stack Claude didn't build:** V2 Black Video (36 %, fade to 100 % over the last ~1 s), V3 Adjustment Layer
  with Crop Top 17 / Bottom 16 (the letterbox), V1 Position x 0.578 (face ~50 px right of centre, not centred). → recipe.
- **3 punch-ins** (Scale 157 / 170 / 155) on the insult, a one-word payoff and the closing punchline. → recipe.
- **Captions:** 21/23 lines verbatim; 2 fixes ("logon **ko**", "haan"→"**kaam**"); upright, not italic; no caption
  over the one-word punch-in. → `roman-urdu.md`, `deep-talks-style.md`.
- **Title:** an ironic quote of the target (`“Aap apni khushi se deden”`), Ubuntu Light 48 gold. → recipe.
- **Music:** a song's instrumental under the whole reel, ~6.6 dB under the voice; mix −16.7 LUFS. → recipe.
- **Process:** the mechanical re-ASR said "ko" was inaudible and the creator put it back. **ASR is not the authority on
  short particles (ko/ke/ka/na).** Restore them when the Urdu grammar needs them, and flag them. → `roman-urdu.md`.

## 2026-09-19: first FULL edit (ABW6 · Sequence 18 → dowry-beggars)

- **The creator's trim pass (27.4 → 24.4 s) = the cut should be TIGHTER.** They took 0.1–0.3 s off almost every
  head and tail. Their edges land ON the word (0–35 ms from the sound, one tail 110 ms early), where the house
  polish leaves decay + 70 ms. They also dropped the opening "agar" (the reel now opens on "aap jahez
  maangte hain") and the drawn-out "aur" at the head of "…dusre ki di hui cheez". → one job so far, so it stays a
  lesson. If the next trim repeats it, it becomes a preset number (tail pad ~0, drop a leading connective) → `PLAYBOOK.md` § 0.
- **After a creator trim, rebuild captions from the TIMELINE, never the old EDL:** read V1/A1 source ranges,
  re-map the raw words, re-check each clip's kept audio by slice ASR (it found an "are" the first pass
  missed), and verify every line against its words (an index drift of 1 showed up and was fixed).

- **The creator's pick for their reels is the YELLOW deep-talks style** (they overrode the white choice on
  Sequence 16). → default `--style yellow` for this channel unless told → `PLAYBOOK.md`.
- **Whisper's Urdu mode TRANSLATES English speech into Urdu** ("especially around women etc" came out as
  "khaas taur pe … esi tarah"). The creator mixes ~10 % English into every reel. → every unclear or
  suspiciously formal Urdu line gets an `en` re-decode before captions are written → `PLAYBOOK.md` § 4.
- **The creator wants ≤ 15 min per reel.** The foundation (styles, tooling) cost the first two jobs; the
  full-edit path is now scripted end to end (`PLAYBOOK.md` § 0, `cut_reference.py`).
- **Premiere's scripted import stays broken across restarts** on this machine (see `lanes/premiere/lab-notes.md`
  2026-09-18); replay (no import: the raw is already a project item) works, the caption layer is dragged in by hand.
- **Urdu files on Windows:** `polish-boundaries.py` opened words.json as cp1252 and crashed → fixed to UTF-8.

## 2026-09-18: first real reel (ABW6 · Sequence 16) + the white style

- **The creator edits in PREMIERE, and the project is the source of truth for a style.** Pixel-fitting
  the white font took ~30 min and landed on the wrong family; ABW6's text layers named it (Tahoma 48)
  in one grep. → read the `.prproj` (gzip XML, `AE.ADBE Text` components: InstanceName = the caption,
  the Source Text blob names the font) BEFORE measuring renders → `README.md`, `white-style.md`.
- **The caption height is per reel**, not a constant (y1072 → y1398 across 11 reels); a median
  chin + 115 px predicts it (5 of 11 within 12 px). → `build.py --y`, measured with `chin-line.py` → `white-style.md` § Placement.
- **Deliverable on this lane = a transparent ProRes layer on the top empty video track** of the
  creator's own sequence (native text needs a .mogrt, which the scripting API can't make). → `README.md`.
- **Whisper's Urdu pass drops code-switched English**: "aurton ke baare mai" vanished, "opinions achay lage"
  became garbage. A second pass over just the unclear snippets with `language=en` recovered them. → `PLAYBOOK.md` § 4.
- **A gap in the creator's cut gets no caption** (Sequence 16: 35.7 → 39.2 s is empty): an empty
  `@<sec> |` line ends the previous caption there → `build.py`.
- **With After Effects/Premiere/Topaz open, the 8 GB GPU is full and WhisperX crawls** (20+ min for 41 s);
  `WHISPERX_DEVICE=cpu` did it in ~90 s. → `PLAYBOOK.md` § 2.

## 2026-09-18: preset built from `balcony.mov` (no creator review yet)

- **The italic is FAKE:** the creator's editor slants Ubuntu **Light** about 10°. It is not the true
  Ubuntu Italic font, whose glyphs are wider ("kaha" is 6 px wider). → `FONT_FILE = Ubuntu-Light.ttf`,
  `SHEAR = 0.18`; glyph overlap vs the reference went from 0.42 to 0.81 → `build.py`.
- **Kerning matters at this size:** PIL's basic layout ignores Ubuntu's GPOS kerning (k-a, k-e, l-a).
  → glyphs are placed by hand from fontTools kerning (+0.02 IoU, and fixes visible drift in long lines) → `build.py`.
- **Whisper drops speech in long Urdu chunks:** at the default 30 s window, 10.7 s of a 44 s reel
  vanished (one 29 s VAD chunk, decoding stopped at 18.7 s). → `--lang ur` uses 10 s chunks, and every
  word landed → `transcribe.sh`.
- **Timing rule is "switch on the first word":** the creator's 43 switches sit a median 0.034 s from
  the start of the phrase's first word (p90 0.12 s). → no lead/lag offsets → `build.py`.
- **The creator's Roman Urdu is inconsistent** (`ni`/`nahi`/`nai`, `mujy`/`mujhy`). → majority spelling
  is the default, and the review sheet is where they correct it → `roman-urdu.md`.
- **Whisper Urdu mishears:** teacher→ٹیٹر, bezti→ویسٹی/بیشتی, balcony→بیلگنی, mentally→پینتیلی, and it
  heard "agar" where the creator captioned "magar". → context repair when writing captions.txt, with
  unsure words flagged to the creator → `PLAYBOOK.md` § 4.

- **He wants pictures of what he says under the captions (2026-12-21, ABW13 Seq 01):** first set of 17 placed on V2.
  → placement numbers, sources and scripts → `pictures/README.md`. Read what he moves or deletes before the next set.

- **Spare clips parked down the timeline cost 10 minutes (2026-12-23, ABW13 Seq 05):** the short ended at 55.65 s, but three
  spares sat at 450-583 s, so the rebuild encoded 9.7 min of picture. → `sequence_reference.py` now stops at the first hole
  over 30 s on V1 + A1 (it prints what it left out; `--until SEC` overrides), encodes four clips at once, and keeps holes on
  V1 as black (before, every later picture slid early).
- **Extra CPU threads don't speed up large-v3 here** (4 → 10 threads: still ~35 s per 11 s decode). The time is in the number
  of decodes, so drop windows, not threads.
- **Half-second cuts: listen to the RAW TAKES too (ABW13 Seq 05).** On 62 cuts of ~0.7 s the finished cut gave "I agree / Mr."
  and "okay but"; the same moments in the raw takes were "aakhri miss tha" and "chambered". 14 stretches took ~3.5 min.
  → `projects/abw13-seq05-short/work/asr_once2.py` step 2b (copy this asr_once from now on), `probe_take.py`, `probe_cut.py`.
- **Gunshots read as speech:** Silero flags bangs as uncaptioned speech. Decode each stretch alone, then list it in
  `qa-allow.json` under "uncaptioned" with a reason → `caption_qa.py` shows it as ALLOWED.
- **iska or uska: Urdu script can't tell you (2026-12-24, ABW13 C1556).** Both are written the same, so the listeners never settle it.
  Score both readings in Hindi script against the audio: 8 spots took 2.5 min. → copy `projects/abw13-c1556-short/work/score.py`,
  edit `T` (keep the alternatives the same length: extra words always score lower).
- **He reuses a sequence for the next short** (range day out, C1556 in, same name and id). → always re-read the sequence on "caps";
  never assume the same name means the same video. Name the job after the camera file.
