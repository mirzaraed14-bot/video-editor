# Rules for every aw-mj14 raw-cut build (S2, S3, S4, S5), 15 Dec 2026

Each build has its own `projects/<job>/BUILD-BRIEF.md`: the approval, the sequence and that Short's own risks. This file holds the rules all of them share. Where the two disagree, the job's brief wins.

**Repo root:** `X:\Claude Projects\video-editor-client\video-editor`. This is the shared checkout, never a worktree.
- Write only inside your job folder.
- Keep `RUN.md` there, with a "▶ STATUS: resume here" block at the top, rewritten at every milestone.
- Talk to Affan about "the raw cut" and "the full edit". Never say "STOP 1" or "STOP 2".

**Written by:** the aw-mj14 research session (Opus), the session that started you. The research behind every row is in `research/aw-mj-2026-12-14/SEQUENCES-v2.md`. Build from your brief, not from that file.

## Read first
- `presets/youtube-shorts/abundance-wisdom/SESSION-START.md` and `SOP.md`.
- `lanes/premiere/lab-notes.md`, at least the entries from 2026-12-11 on.
- **The newest kit is `projects/speed-teacher-worst-student/`** (built 15 Dec in ABW12).
  - Copy its method and scripts into your folder: mezzanines, `analysis/plan_cut.py`, `premiere/build_place.py`, the read-back, the flash check, the level and verify steps.
  - Read its `RUN.md` "Differences from the brief" for what tripped it.
  - The kit before that is `projects/dorka-last-pup-cup/`.
  - Never edit another job's files.
- **Quote the cost first.** Aim for about 1.5 % of the week per raw cut: no extra research, few helpers, short reads.

## Word times
- Most rows give KIIS and Paris times as phrase "chunks", good to about ±1 s. YouTube rows are caption times, ±2 s.
- **Set every edge from your own word-level pass** on a short slice around each row (faster-whisper/WhisperX large-v3), plus a loudness trace.
  - Run it under `projects/_onyx-batch2-2026-10/.locks/gpu.lock` (mkdir + `owner`).
  - Only one ASR at a time. Never run a parallel large-v3.
  - Before an ASR, wait until free RAM is at least 2.5 GB and commit headroom is at least 5 GB. Premiere, Media Encoder and Chrome are open on this PC.
- Every line stays whole. No word may be clipped, and nothing from the next line may leak in. Mark any edge you're not sure of as an EAR CHECK.

## Downloads (YouTube unblocked 14 Dec; Affan approved these per Short in his chat)
- First check `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`. If it exists, stop and report.
- Route every call through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...` (180 s FIFO), one stream at a time.
  - Run `-F` first and take the best HD.
  - **No captions:** never `--write-subs` or `--write-auto-subs`.
  - Stop at the first bot page, 429 or 403. Write `youtube.BLOCKED` (date, session, what you saw) and report.
- Keep media on X: or E:, never C:. Copy, never move. Decode from t=0, never `-ss` before `-i` when you measure.

## Source-quality gate (before Premiere)
- Probe every file and make a contact sheet of every row window.
- Run the anchor test from PITCH-CHECKLIST § 2 at delivery scale: 1:1 face crops against the Prince ABC panels, the softest footage Affan has approved. Example: `projects/whitney-bobbi-last-day/proof/anchor_compare.jpg`.
- If a row is clearly below that, send ONE message (Affan in your chat, plus the hub) with the compare sheet, and stop before Premiere.

## Picture at the raw cut
- 9:16, 1080x1920, 60 fps, 48 kHz.
  - Make mezzanines as exact 1080x1920 60.000 fps 48 kHz files, the way `projects/mj-daughter-refused-moonwalk/` did.
  - Crop on the speaker, the Radcliffe AP way: Scale 177.78, Position keyed on the tracked face, LINEAR keys. That kit is `projects/hp-radcliffe-told-new-harry/`.
- Logos, banners and tickers: never aim a crop, patch or blur at a mark (the 11 Dec logos rule). List any that stay in frame.
- **Not at the raw cut:** zooms, speed changes, grade, Topaz, head lock, captions, real labels, SFX, music, CTA. Leave them for the full edit.
- **Minors:** Michael's own children on camera are allowed. Flag any other child you see.

## Premiere: the raw cut only
- **Read the live project name first.** The last AW project was ABW12.
- **Make ONE new sequence, `<Title> - raw cut`, in a new bin of the same name.** V1/A1 carries the rows; V2 carries muted cutaways, if your brief has any.
  - If there is no AW template, use the `createNewSequenceFromClips` route from your own 1080x1920 60.000 fps helper clip (`lanes/premiere/lab-notes.md` 2026-12-11).
- **Markers:**
  - one per row, with its number and words;
  - the LOW label slots your brief names (top at y 1260-1280);
  - two SUBSCRIBE slots of 2.8 s each, outside the first 5 s and outside the last row;
  - every EAR CHECK and JUMP CUT.
- **Edges:** plan them on SOURCE frames, then read back the in and out points Premiere actually took. Premiere floors to the source frame first, then to the 60 fps grid.
- **Levels:** bring A1 to about −17 LUFS per row, with peaks at or under −1.8 dBFS and one static gain per source.
- **Take the Premiere lock for every Premiere window:** mkdir `projects/_onyx-batch2-2026-10/.locks/premiere.lock` with an `owner` file, retrying every 15 s.
  - Up to four aw-mj14 builds may run at once, so hold the lock only for the window and release it right after.
  - Never remove another session's lock.
- **Never touch his state:**
  - Never save, export or `app.open`.
  - Never move his playhead or his active sequence: record both, restore both, and prove it.
  - Leave any sequence he made in the meantime exactly as it is.
  - Leave the other aw-mj14 raw cuts alone.
  - After the hand-off, write nothing to your sequence without his go.

## Machine and team rules
- **Silence:** never play audio or video out loud. Use only `ffmpeg -f null`, ffprobe or earshot. Mute every browser page with media as it loads. Put this rule in every helper's brief.
- No git commit or push. Stop only the processes you started.
- Helpers run with `model: sonnet`. No Fable agents.
- **Only the hub writes** HUB.md, LESSONS.md, RESULTS.md, CLAIMS, memory, lab-notes and presets. Send tool bugs and lessons to the hub (`local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`) with SendMessage.
- Nothing graphic, and nothing on the censor list. Swears that are already bleeped stay bleeped. Mark any unbleeped swear with a BEEP marker.

## Done = the raw cut
1. **The cut:** every line whole and every edge measured, plus a read-back of the placed sequence (clips, ins, outs, length).
2. **Checks:**
   - `source_share.py` on the read-back;
   - re-transcribe the read-back audio and compare it with the brief's words;
   - a flash check (no 1-frame flashes at cuts);
   - LUFS per source.
3. **Premiere left as you found it:** his playhead and active sequence restored, the project UNSAVED.
4. **Files:** `RUN.md` and the `proof/` sheets up to date.
5. **Report, then stop and wait for his creative direction.**
   - Send a short plain report to Affan in your chat, starting with "Affan", and to the hub with SendMessage. Your final message reaches the aw-mj14 session on its own.
   - Put the text sequence first, word for word, as placed.
   - Then the sequence name and project, the row table and real length, every difference from the brief, and the EAR CHECK spots.
