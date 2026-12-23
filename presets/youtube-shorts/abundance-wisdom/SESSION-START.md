# Abundance Wisdom shorts — fresh-session start (read THIS, not the whole PLAYBOOK)

Written 2026-10-18 when the long working session was retired. One page so a new session starts cheap.

## The SOP (Affan, 9 Dec 2026): [SOP.md](SOP.md), read it first
Seven mandatory rules. For a build:
- **Rule 1:** at least 2 people speak on camera, and no single source is 80 % or more of the dialogue. Measure it with
  `source_share.py <readback.tsv>`.
- **Rule 3:** every spoken line comes from an HD video of that speaker on camera (cutaways over it are fine). No still photo
  overlays, no print quote cards, no audio-only sources.
- **Rule 6:** open cold inside the spoken hook and end on the spoken payoff. No face-cam outro, no text gimmick on the hook.
- **Rule 4:** every title-and-tags file gets a `## Description` of 1-2 sentences written for that Short, plus 3-5 hashtags.
  Never use the Fair Use text.

## Which tool builds what (Affan, 20 Dec 2026)
- **Raw cut:** placed in Premiere, framing only.
- **Full edit:** built in code only, with no Premiere and no After Effects at any stage. The file in Exports is the deliverable.
  His words: "all of these will be built natively in claude i dont wanna see some BS where you're making it in premiere".
  Use Premiere or AE for a full edit only when he asks for it on that job.

## Ground rules (Affan is on paid usage credits)
- **Quote the cost before each job and stay inside it.** Batch steps into few tool calls; no advisor calls, no subagents
  and no full-size image reads on routine passes; read only the PLAYBOOK section you need.
- **Never save his projects** (ABW8/ABW10 .prproj, ABW9.aep): he saves. **Never export**: he exports himself.
- **Premiere is shared between sessions (2026-11-02): take the lock for every Premiere window** (create, import, place,
  fix, readback, save): `mkdir` `projects/_onyx-batch2-2026-10/.locks/premiere.lock` with a 15 s retry loop, write your
  name + time into `owner`, remove the dir when the window ends. Never overwrite a file Premiere has already imported (a
  re-render gets a new name). `lanes/premiere/dialog-watch.py` closes import-failure modals: don't run your own closer.
  Details: `lanes/premiere/lab-notes.md` 2026-11-02.
- **Every AW Short carries the subscribe CTA (Affan 2026-11-03):** two subtle mid prompts in a ~40 s Short, from
  `cta/cta.py` / `E:\Shorts\Abudance Wisdom Shorts Exports\CTA\`. Placement + levels: README § 12. **The end screen is OFF
  (rejected 2026-11-04 as "horrendous and cheap"):** end the Short as its brief says.
- **Never `app.open` in AE** and never close/restart AE or Premiere. AE scripts run in his open ABW9:
  `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\ABW9.aep`.
- Captions: max 3 words per layer, about 1 in 3 coloured (`<red>`, `<yellow>`, `<blue>`), no commas or full stops (? ! ok,
  inside the colour tag), interviewer lines italic (`i: `), stacked second line `+`, the f-word censored `F*CK`.
- Creator's edits are decisions. YouTube blocks this PC on and off: never bypass it (no cookies, proxies, client switching). When Affan says "download them yourself", try plain yt-dlp through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...` (180 s FIFO; not lock.sh, whose 20 s cool-down predates the 14 Nov rule). On a bot check, stop pulling and write the flag (2026-11-06; route fixed 10 Dec).
- **A block stops downloads only (Affan, 22 Dec 2026).** Carry on with the rest of the job: YouTube Data API for numbers, vidIQ or
  Velio for transcripts, frames per `memory/reference-4k-frame-grab-browser.md`, footage on disk (`E:\Bullshit Folder`). The Windows task
  "YouTube block check" re-checks by itself about every 2 hours. List the pulls still needed and run
  `bash /x/ClaudeData/maintenance/youtube-wait.sh` as a background command: it ends when the flag is down.
- **The raw cut is a raw build, not an edit (Affan, 15 Dec 2026).** No head tracking, follow or pan keys on a raw cut:
  framing only. His words (Speed teacher Tella, ~190 s): "don't head track stuff when I've not given you the full build
  prompt". Tracking, zooms and the rest start only on his full-edit go. A picture problem in an approved row (watermark,
  soft copy) is a note in the raw-cut report, never a stop: "You're supposed to give me the raw build" (Bubbles, 15 Dec).

## How to run things
- **AE script:** write the .jsx with Python `.replace()` from a template (never sed; in heredocs build backslashes with
  `chr(92)`), copy it to a `.js` and `node --check` it, then
  `powershell -NoProfile -Command "$p = Get-Process AfterFX | ? MainWindowTitle -like '*After Effects*'; Start-Process $p.Path -ArgumentList @('-r','<jsx path>')"`
  (escape `$` as `\$` from bash) and poll for the script's own output file.
- **Premiere (read-only queries):** `node lanes/premiere/premiere-bridge.mjs execute_extendscript "$(python -c "import json;print(json.dumps({'script':open(F).read()}))")"`
  → keep the line starting with `"` and `json.loads` it.
- GPU python: `$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe`. Others: `uv run -q --with numpy --with pillow ...`.

## House style (Affan 2026-11-12, reference updated 20 Dec 2026)
**Every full edit is a fork of `projects/hp-literally-the-trio/build/`** (`chain.sh`), the kit behind the shipped
`E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Hermione Final YT.mov`. That file is the look to match: Topaz, head lock,
zoom table, transitions, grade, letterbox with white edge lines, B&W keys, captions under the lips, low labels, CTA, SFX on
every graphic. **Read `research/aw-ten-2026-12-19/REVISION-BRIEF.md` § How to rebuild before you build**: it has the base style
item by item, the creative layer, the gates and the proofs. Never build on a lean compositor: eight edits made that way were rejected on
20 Dec ("This is literally not my style").

The look started as `projects/mj-son-step-outside/` (his AE grade, `grade_mode 'ae'`). Its parameters and file:line references, and how Bolt
Motivation differs (those differences are his call, not defaults), are in `research/bolt-style-2026-11-12/findings.md`.
Adopted from Bolt on 12 Nov: **stacked splits on comparison beats and reaction cutaways** (README § 13), at sequencing.

**Base style + creative layer (Affan, 18 Dec 2026):** every full edit adds a creative layer on top of the house style above:
creative transitions, VFX, motion graphics, an SFX on every graphic. A full edit with only the base style is not finished.
**Banned transitions (Affan, 23 Dec 2026, Tucker v8):** no ghost dissolve (`ghost`, a see-through fade over a frozen frame) and no morph (`e05`,
tape morph). Use a fade to black with both sides moving.
His reason: the goal is 1M subscribers by the end of 2027, and only a high-effort channel that stands out gives viewers a
reason to subscribe. His Tella notes come first; raw cuts stay framing only. Memory: `memory/feedback-aw-shorts-base-plus-creative.md`.

## Review before you hand it over (Affan, 22 Dec 2026)
His words: "sometimes it just forgets my base style and it just cooks up something else". Before you report any version:
1. **His notes:** list every instruction from his Tella notes, the BRIEF and his messages for this Short in `proof/NOTES_CHECK.md`, each with
   the timestamp where the finished file shows it, or "not done" and why.
2. **Base style (full edits):** check each item in § House style against `Hermione Final YT.mov`, with full-size stills side by side.
3. **Watch it as frames:** a contact sheet of every half-second of the whole Short, and the busiest 4 s frame by frame.
4. **Fix what fails and check again.** Name anything still open on the first line of the report. Don't stop to ask about it.

A raw cut gets step 1 and a contact sheet; its picture problems stay notes, never a stop.

## Recipes for hand-finished Premiere / AE jobs (Oct 2026; only when he asks for one, never for a code-built full edit)
Newest working example = `projects/abw10-comp04/`, see its RUN.md.
| Job | Steps | Templates |
|---|---|---|
| **BlurMoCurves zoom** (~$0.6) | dump the comp → `presets/youtube-shorts/abundance-wisdom/zoom_pass.py <srcmap.tsv> "<comp>" <dir>` (uv: opencv-contrib-python-headless numpy pillow scipy) → run `<dir>/zoom.jsx` → after-dump | `projects/abw10-comp04/zoom/dump04.jsx` (swap comp name + OUT); yellow (2) = pull out |
| **Transitions** (~$0.3) | `python presets/youtube-shorts/abundance-wisdom/transition_pass.py "<comp>" <out.jsx>` → node check → run; log = `<out>.txt` | labels: 10 Purple −90 dip · 16 Dark Green +30 · 4 Pink white flash · 6 Peach exposure blur · 14 Cyan gaussian · 3 Aqua none · others none · last block ignored |
| **Caption export** (~$1–1.5) | read the sequence's **A1 clips** (`projects/abw10-comp04/seqref/a_clips.js`), rebuild A1 audio, transcribe (`.claude/skills/rough-cut/scripts/transcribe.sh <job>`, raw/*.mov) → read words against the audio for mishears → `captions.txt` → flat copy (strip leading `+`) + `flat/transcript/words.json` (fix mishears there) → `presets/youtube-shorts/abundance-wisdom/make_plan.py <flat> --hang 1.0` → `render_caps.py sheet` then `render <out.mov> <audio>` | `projects/abw10-comp04/captions/` (render_caps.py, captions.txt); out = `E:\Shorts\Abudance Wisdom Shorts Exports\Caption Exports\<name>.mov` |
| **Caps clean** (~$0.4) | `find_caption.jsx` (lists caption footage + its comp) → `clean_capcut.py "<file>"` (~5 min) → `verify_clean.py` (worst caption change ≤ 6) → re-point jsx | `projects/abw10-comp04/captions/capcut/` (find_caption.jsx, verify_clean.py, roadster2_replace.jsx: swap id, name regex, CLEAN path, precomp name) |
| **Head lock** (~$1–1.5, 6 layers) | `read_comps*.jsx` → `head_track.py` (all layer indices in ONE call) → `track_sheet.py` → `apply_headlock.py` → AE → `headlock_proof.py` | `projects/mj-skin-son-tyson/headlock/`; profiles: CSRT `head_box_track.py` |
| **Fuchsia letterbox** | `plan_band.py <render> plan.json in:out` → `letterbox.jsx.tmpl` (`projects/ronnie-coleman-truths/letterbox/`) → proof | `projects/mj-skin-son-tyson/letterbox/` (plan79.json, letterbox79.jsx, proof79.py) |
| **Sequencing from a brief** | PLAYBOOK § 0 + `find_quote.py`, `resolve_beats.py`, `plan_placement.py`, `place_sequence.py` | `projects/mj-skin-son-tyson/` (sources.json, beats.json, premiere/) |

Lessons that cost money last time: transcribe the CLEAN A1 dialogue (the mixed render made captions land up to 0.56 s
early); check the words.json schema (`clips[].words[]` with `w`/`start`/`end`) before parsing; caption files named
`<name>2.mp4` in Caption Exports are his CapCut returns (clean those, never the `.mov` we render).

## Open state
Not kept here any more (the 2026-10-18 list was long done). The hub's map of every live AW Short, what each waits on and
its session id is [HUB.md](HUB.md) § STATUS; one job's own state is its `projects/<job>/RUN.md`.

- **No new rules from a rejected pitch (Affan, 11 Dec 2026):** "we can't make rules right now ... we need to understand what goes viral and then set those things as rules". A rule needs evidence from viral Shorts (500K+). His notes on one pitch are notes on that pitch.
