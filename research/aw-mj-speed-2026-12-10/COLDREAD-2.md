VERDICT: FIX THEN SEND

Narrow re-read of `VERDICT.md` v0.3 (files only, 10 Dec 2026). No media played, no network. Scope: sequence table, § 7 labels, cited paths, numbers vs named files, camera claims.

## What checks out
- `python -I research/aw-mj-speed-2026-12-10/tools/seq_words.py` (run from repo root) matches the table on all 5 rows:
  - every quoted word;
  - every file time, and YouTube time = 3610 s + file time for JP, file time for CHD;
  - every duration: 4.59 + 3.04 + 3.92 + 6.25 + 9.89 = 27.69 s; JP 11.55 s (41.7 %), CHD 16.14 s (58.3 %).
- Rounded ~s column (4.6, 3.0, 3.9, 6.3, 9.9) sums to 27.7, as the header says.
- No stale 27.59, 16.04, 6.15 or 11.50 (as a total) in `VERDICT.md`. The only "11.50" is the beat-4 RMS dip time, which is correct. The stale numbers are in `README.md` (finding 6).
- The pauses match the files: 0.75 s inside "and ... was" (ASR 36.94 to 37.69; silencedetect 36.89-37.74), 0.42 s after "dressed" (silencedetect 35.49-35.91), 0.50 s before "that's the wrong show" (words.json 3795.93 to 3796.43).
- Every cited path exists: `proof/beats_loudness.txt`, `proof/jp_moon_probe.txt`, `proof/jp_moon_sheet.jpg`, `proof/chd_3684_sheet.jpg`, `proof/chd_3766_sheet.jpg`, `proof/fan_X8EySpOdRro_sheet.jpg`, `anchor/eyes_region_vs_prince.png`, `anchor/jp_zoomout_vs_prince.png`, `anchor/chd_vs_prince.png`, `api/s01`-`s13` (s10 included), `api/c_X8EySpOdRro.json`, `ig/IG-LOG.md`, `COLDREAD.md`. s10 is a stub with 0 items and says why (written 21:10 from the API log line of 20:55:25). Nothing is marked done while pending.
- Numbers match their files:
  - Jaafar `K9EVU1xwyv8` 2,629,018 on 2026-04-25; `xuRARsLf-u4` 2,020,800 on 2026-10-20; 301 uploads.
  - CALIBRATION line 61 (50 %, n = 7), line 79 ("never plan a batch"), members at lines 104-110, "three of the five hits sit at 566-637K" at line 114.
  - `projects/mj-paris-night-he-swore/BRIEF.md` line 49 (SOP rule 1 fails).
  - `projects/mj-son-step-outside/BRIEF.md` line 87 (2001 MSG source is an AI upscale of SD).
  - Daughter Said THIS 51K is a follow-up miss (TEARDOWN line 451).
  - IG-LOG: pass 2 = 6 searches, 2 posts, 8 loads; pass 3 = 2 searches, 5 posts, 7 loads; 3 no-result phrasings in pass 2; `DbRxlK9AF6K` 1,869 / 62 / 188 / 394; top comment 113.
  - Loudness values quoted in the verdict match the file.
- Camera, CHD (`proof/chd_3684_sheet.jpg`): Cooper is on camera between the cuts at 3706.99 and 3718.72, so "who your father is" (3709.75-3710.95) is on Cooper. Claim is right. Frames 3700-3703 are Paris, 3704-3705 Cooper, 3706 a 0.58 s Paris flash, 3707-3718 Cooper, then the wide.
- Camera, JP (`proof/jp_moon_sheet.jpg`): the frames at 92 and 93 s are Josh. Beats 1 and 3 sit in Paris close-ups. The 0.47 s on Josh at the end of beat 2 is right (92.23 to 92.70).
- Fan clip sheet matches the G5 text (stage, "...TX" sign, Paris laughing, no fan in frame).

## Findings, most severe first

1. **MAJOR. The one BLOCKER from the first read is still open, but § 5 says "All applied or answered".**
   - Proof: § 7 row 1 itself says "Not applied" and "An open call for the hub and Affan". `VERDICT.md` § 5 "Cold read" bullet says "1 blocker, 7 major and 5 minor. All applied or answered". Risk 6 repeats that a viewer who skips beat 1 hears a general line. The kept words of beat 5 are "someone" and "something that is one of a kind". Michael, dad and father are never said there.
   - The row 1 label ("Partly applied, partly answered, not applied") is honest. The summary line is not.
   - Fix: change § 5 to "1 blocker left open for Affan (referent in the payoff)". Or close it: the verdict says labels name speakers and beat 1's label is "MICHAEL'S DAUGHTER". Putting that same label on beat 5 (or "PARIS · ON HER DAD") would carry the referent without a new picture.

2. **MAJOR. § 7 row 2 says "Applied", but the premise still states as her words what the kept words do not say.**
   - Proof: the description says "why trying to turn her into Michael only makes you miserable". The arc says "trying to turn her into him only makes you miserable". "What the viewer gets" says "no one has held a light to her dad, so don't try to make her him". CHD words 3775-3785: "turn someone into something that is one of a kind ... You're going to make yourself miserable". She says "someone" and "something". The link to Michael and to herself comes from Cooper's question, which is not in the Short. The first read's finding 2 was this gap.
   - Fix: relabel row 2 "Partly". Reword the description to what the kept words say, for example "and what she says about trying to turn someone into something one of a kind". Or put the "her / him" reading in the same open call as finding 1.

3. **MAJOR. § 7 row 5 says "Applied", but SOP 3 is still not tested.**
   - Proof: the first read asked to mark SOP 3 OPEN until the 2 s Iris + Proteus test is run. § 4 SOP 3 now reads "PASS (CHD); JP just below Prince, zoom-out fallback" and ends "The 2 s Iris + Proteus test stays a build step". PITCH-CHECKLIST § 2 as the verdict quotes it: just below means test a zoom-out. What was done is a still comparison (tiles), judged by eye. JP is 42 % of the Short.
   - Fix: gate cell = "PASS CHD / OPEN JP (test at build)". Relabel row 5 "Partly".

4. **MINOR. "On camera for every word" is still in three places, against the 0.47 s on Josh.**
   - Proof: line 11 header ("Paris on camera for every word"); § 2 ("Paris (28) speaks every word on camera"); README line 64 ("every word on camera"). Table row 2 and the SOP 3 gate row both say "here for." is on Josh's reaction shot, and that is Paris's voice over Josh. § 7 row 4 says "Applied".
   - Fix: "Paris on camera for every word except the last 0.47 s of beat 2 (source cutaway to Josh)".

5. **MINOR. G5 is marked PASS with a PENDING inside it.**
   - Proof: § 4 G5 row: "PASS", then "What she says in the clip: PENDING (the ASR is queued)... Until then G5 rests on her two tellings and the comments".
   - Fix: "PASS on the tellings; fan-clip ASR OPEN".

6. **MINOR. `README.md` carries v0.2 and v0.3-draft numbers that disagree with the verdict.**
   - Proof: line 64 "kept span 27.59 s" (file: 27.69); "onset measured at CHD 3791.50" (verdict and tool: 3791.40); the block above it has "beat 6 -16.3 LUFS, beat 5 -15.0" (verdict: beat 4 -15.5, beat 5 -16.2) and "jp_face_delivery_pair.png is level with the Books SO/JO tiles" (verdict: JP just below Prince, from the re-cropped tiles).
   - Fix: update or mark as superseded.

7. **MINOR. `proof/beats_loudness.txt` labels are v0.2 labels.**
   - Proof: JP1, JP3, JP4 are verdict beats 1, 2, 3. CHD5 is beat 4 and CHD6 is beat 5. JP1 is measured over 5.34 s, which includes the 0.75 s pause that is now cut. The "JP LRA 3.0" in § 4 comes from the whole 115 s clip in `jp_moon_probe.txt`, not from the beats.
   - Fix: relabel the file by verdict beat, or add one line saying so; say "whole-clip LRA".

8. **MINOR. Two small Instagram figures do not match `ig/IG-LOG.md`.**
   - Proof: § 5 says "10 of 15 'paris jackson call her daddy' results were not opened". The log lists 14 other codes besides the 2 identified, and one of those (`DcKepxODIBX`) was read later, so 12 to 13 are unopened. § 5 gives `DcHxZbmAg9q` as "16 Aug"; the log says 2026-08-17 (UTC).
   - Fix: "13 of 15" (or "most"), and "17 Aug (UTC)".

9. **MINOR. The verdict contradicts itself on the advisor and on what is still running.**
   - Proof: § 3a row 14 says "advisor #1 and #2 before, a cold read (applied, § 7) and the final advisor". § 5 lists advisor #3 as done ("on v0.3 (~21:50)") and also says "The final advisor call is the last step". The title block is stamped v0.3 ~21:45, so advisor #3's changes came after the stamp. The status block says this re-read "is running". Once this file exists, that line is stale.
   - Fix: say how many advisor calls are done and that the last one is still to come. Re-stamp the version. Change "is running" to "done: `COLDREAD-2.md`".

## Count
- BLOCKER: 0
- MAJOR: 3 (findings 1-3, all about § 7 / § 5 labels claiming more than the body delivers)
- MINOR: 6 (findings 4-9)

The sequence table, the totals and the camera claims are sound. The idea is not re-reviewed here. Fix findings 1-3 (relabel or close), then send.
