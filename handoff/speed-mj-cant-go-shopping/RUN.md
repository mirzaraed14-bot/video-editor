# RUN: speed-mj-cant-go-shopping ("Speed and Michael can't go shopping", AW Short, working name), STOP 1 raw cut

## ▶ STATUS: resume here (6 Dec 2026, 12:00 PKT, build session, Sonnet): STOP 1 DONE, WAITING FOR AFFAN
- The sequence **"Speed MJ Can't Go Shopping - raw cut"** is IN ABW11 (bin "Speed MJ Can't Go Shopping"), 14 spans on V1/A1, the beat 4 cover on V2 (enabled, picture only), 28 markers, 47.67 s. `premiere/READBACK.md` = **PASS** (read 11:54:51 from Premiere, after the last write). NOT saved, NOT exported.
- Premiere windows (all under the shared premiere.lock, quiet gate read inside, dialog-watch job-local): (1) 11:53:55-11:54:08 create + place + read-back (11 s); his active "Sequence 37" restored, playhead ticks identical (14330736000000), Sequence 02 unchanged (26 clips), sequences 101 -> 102. The 13 range-marker ends failed there ("Illegal Parameter type": marker.end wants a NUMBER of seconds, lab-notes 2026-10-04) -> (2) 11:54:43-11:54:52 by-name window `premiere/fix_marker_ends.jsx` set all 13, V1/A1/V2 rows unchanged, his active sequence + playhead unchanged. Lock released both times.
- Proofs: `proof/` (FIRST_LAST_beat*.jpg + frames/, 5 fps crop sheets, LAG_MEASUREMENTS.txt, LOUDNESS.md, tone/, ASSEMBLED_REREAD.md = silent re-read of the cut rebuilt from the read-back in/outs: every line present in order). `DELIVERY.md` written.
- **HAND-OVER DONE: write NOTHING more to the sequence without Affan's go.** Never re-run `run_window.py --run` (it refuses over an existing sequence). Next owner: Affan watches it in Premiere, then Ctrl+S; his calls are in DELIVERY.md.
- Weekly meter at start: **96 % all models** (Fable 26 %), resets 7 Dec 07:00 PKT; end-of-job figure in the final report.
- Live project: **ABW11.prproj**. Sequence 02 = 1080x1920 @60, 26 clips, v3/a4 (the clone source), untouched.

## The plan (premiere/plan.json, place_rows.json)
Total **47.6667 s** (2860 frames @60) tight; as recorded (same edges, no inner pause trimmed) **50.00 s**; 2.33 s of inner pauses removed (beat 1 1.70, beat 3 0.20, beat 7 0.43). Speed 23.80 s / Michael 23.87 s (49.9 / 50.1 %); as recorded Speed 26.1 s / Michael 23.9 s.
| beat | who | source (word time) | tl start | dur | pieces |
|---|---|---|---|---|---|
| 1 | Speed P4 | 12.5426-22.4092 (5 pieces, pauses 0.20/0.25/0.55/0.70 s removed) | 0.0 | 8.167 | B1.1-B1.5 |
| 2 | Michael PHM | 1300.0667-1306.1167 | 8.1667 | 6.050 | B2.1 |
| 3 | Speed P4 | 28.5926-35.7759 (2 pieces, 0.20 s removed) | 14.2167 | 6.983 | B3.1-B3.2 |
| 4 | Michael PHM | 1310.0000-1312.3333 (+ V2 cover PHM 1369.6) | 21.2 | 2.333 | B4.1 |
| 5 | Speed P4 | 38.4759-40.9259 | 23.5333 | 2.450 | B5.1 |
| 6 | Michael PHM | 1333.40-1348.8833 | 25.9833 | 15.483 | B6.1 |
| 7 | Speed P4 | 95.2426-97.6426 + 98.0759-99.9592 (0.43 s removed) + 105.5426-107.4592 (5.58 s content cut) | 41.4667 | 6.200 | B7.1-B7.3 |
Time bases: P4 mezz = word time + 0.007439 s; PHM mezz = whole-film time - 1290 + 0.000 (analysis/lagcheck.out). Framing per span: analysis/geometry.py (crop centres in source px). Levels: proof/LOUDNESS.md (A1 Level -3.0 .. +1.0 dB, every beat -17.0 LUFS, peaks <= -2.4 dBFS).

## Edge test (a) 25 ms RMS at the cut vs the nearest real pause, (b) small.en CPU re-read of the placed span (gapped between 1 s of silence), no piece of a neighbour word
Interpretation used for (a): P4 pauses are DIGITAL SILENCE (floors -130..-180 dBFS), so "within 3 dB of the pause" is met by any cut at or below -60 dBFS; PHM: within 3 dB of the local pause minimum (+-250 ms) OR at/below the file's own pause floor (-31..-38 dB on the seat interview, about -30 under the store music, about -25 under the crowd noise). Source: analysis/variants.out, asr/gapped_v1.report.txt, asr/gapped_b4.small.en.txt (b4 re-read with the no-speech/log-prob thresholds OFF: with the defaults small.en returns nothing for the crowd-noise line).
| edge | level at cut / pause min (dB) | (a) | (b) re-read | verdict |
|---|---|---|---|---|
| B1 in 12.5426 | -101.6 / -180 | pass | "You just can't ..." whole, no neighbour word | clean |
| B1 inner cuts (out 15.2926 / in 15.4926; 17.2926 / 17.5426; 19.2926 / 19.8426; 20.9259 / 21.6259) | -85..-115 / -180 (one -77.1/-124.1) | pass | whole beat re-read = every word, no stray word | clean |
| B1 out 22.4092 | -71.9 / -71.9 | pass (file floor) | "... for myself." last, nothing after | clean |
| B2 in 1300.0667 | -37.4 / -39.0 | pass (1.6 dB) | "It's my dream ..." whole | clean |
| B2 out 1306.1167 | -41.2 / -45.3 (4.1 dB over the +-250 ms minimum, 3-10 dB BELOW the seat pause level) | pass by the file-floor rule | "... put things in a basket." no "because" | clean. The sequence table's out 1305.94 is NOT used: it clips the end of "basket" (real end 1306.07). |
| B3 in 28.5926, out 30.7759 / in 30.9759, out 35.7759 | -80.8, -91.9 / -180, -82.5 (-95.6 min) | pass | "All it takes is one person. It was SP(eed)..." / "...Speed x4": no neighbour word; after the last "Speed." the level falls to -78 at 35.76, next word "I" starts 36.32. The unbroken re-reads add a stray "be hot" / "high" after the fifth "Speed": that is the drawn-out vowel of "speeeed" (0.52 s long), not the next word (0.55 s later) | clean |
| B4 in 1310.0000 | -16.0 / -25.0 | FAIL (a): crowd-noise bed, speech -13..-16 dB over a -25 dB bed; "it" runs straight into "people" in the first reading (no pause between them) | "People crowd around you, they want autographs." first word starts at the span start, no "it" | (b) clean; (a) cannot be met. KEPT (see Decided) |
| B4 out 1312.3333 | -12.7 / -24.0 | FAIL (a), same reason | last word "autographs." then nothing, no "and" | (b) clean. KEPT |
| B4 fallbacks (in 1308.42 / out 1314.64) | -15.8/-25.6; -15.7/-20.4 | FAIL (a) too | in: "When I try to do it, people crowd ..."; out: "... and they want to sign things and take pictures." | NOT used: they restore words the sequence dropped after the cold reads |
| B5 in 38.4759 | -70.4 / -77.2 | pass | "I generally can't go anywhere on this earth." first word "I", no "like," | clean (fallback 36.96 NOT used) |
| B5 out 40.9259 | -91.6 / -116.3 | pass | last word "earth." | clean |
| B6 in 1333.40 | -17.6 / -33.0 | FAIL (a): the cut is inside "So" (its energy starts 1333.295, the first clean picture frame is 1333.36 and a 60 fps landing on it would show one collage frame; 1333.40 lands exactly clean) | "So a good friend of mine ..." heard, but its first ~0.1 s (the "s") is cut | brief rule "So whole" and "never a collage frame" cannot both hold: picture rule kept. Alternative 1333.28 (so whole, "So," heard, -33.3/-37.8 passes) shows 3 collage frames. AFFAN DECIDES (marker) |
| B6 out 1348.8833 | -34.2 / -35.6 | pass | "... as if they were shopping." no "So" after | clean (fallback 1351.22 NOT used) |
| B7a in 95.2426 / out 97.6426 / in 98.0759 / out 99.9592 | -111.6/-118.1; -89.0/-180; -109.6/-180; -82.7/-180 | pass | "You go back to your hotel room and it's just me, I'm just looking at myself in the mirror, like whoa." | clean |
| B7b in 105.5426 | -56.8 / -60.4 (3.6 dB over; 0.6 dB outside the 3 dB rule, at -57 dBFS, inaudible; the next source frame lands inside "At") | marginal fail | "At the end of the day I'm just like everybody else." whole, no piece of "sometimes" | clean by ear-level, flagged |
| B7b out 107.4592 | -87.1 / -109.0 | pass | "else." last | clean |

## Heard differently from the sequence table (small.en re-read of the placed spans)
- B1: a spoken "like" sits before "I can't even go" ("...regular stuff like I can't even go"); the table drops it. It is inside piece 1 (flowing, no pause around it), so it stays; cutting it would be a mid-sentence cut. Affan's call.
- B2: "supermarket market" (first machine reading) = ONE "supermarket" in the re-read ("go in a supermarket").
- B3: "Yo, is that Speed?" is heard as "It was SP"/"it was that speed?" (both machine readings, not "Yo, is that Speed"): needs Affan's ear. "Oh my God" heard as "Oh my God". The "Boom" x5 run is heard as 3 booms in one re-read and not at all in the unbroken one: unreliable; first reading has five. Nothing was cut inside the runs.
- B5: "generally" (not "genuinely").
- B6: "a whole shopping mall" (table says "the whole").
- B4: the line is real speech under crowd noise: with the default thresholds small.en returns nothing (no-speech filter), with them off it reads it exactly.

## Sound checks (silent: numpy/ffmpeg only; proof/tone/)
- Beat 4 (PHM 1310.00-1312.33, with 8 s of context): no steady line on a mains multiple; 5 held tones in the exact span (voice range 137-420 Hz plus one at 1376.6 Hz), grid score 0.46 on 5 tones (means nothing) and 0.13 over the 8 s context (scattered = voice); a 48.8 Hz line 13.9 dB over its neighbours (the same 48.8 Hz line as beat 6's, a low rumble); no store-music tuning grid (the reference store stretch scores 0.82 with 57 held tones). Verdict: crowd noise + the same 48.8 Hz rumble; no hum worth a cut and no music; nothing to fix.
- Beat 6: 23 held tones in 15.5 s, grid 0.18; narrow lines 48.8 Hz (14.3 dB) and 50.8 Hz (13.1 dB). The faint 987 Hz tone (about PHM 1341.3) and the 48.8 Hz line are LEFT ALONE, as the brief says.

## Decided without Affan
1. (a) interpretation for digital-silence P4 and the PHM file-floor rule (table header).
2. Beat 4 uses the default edges (no fallback): (b) clean, (a) not attainable by any candidate; the fallbacks would put back words the sequence dropped.
3. Beat 6 starts at 1333.40 (clean picture), losing about 0.1 s of "So".
4. Beat 2 out at 1306.1167, not the table's 1305.94 (clips "basket").
5. Framing changes sit on the source's own shot changes as Position + Scale key pairs 0.6 ms apart (the Speed kit's method), not as razors: each beat stays one V1/A1 pair per piece. Shot changes: P4 12.763 (host -> Speed), 32.157 (close -> wide, beat 3), 97.389 (-> host) and 99.224 (-> Speed) in beat 7; PHM 1343.20 (store -> seat, beat 6).
6. Beat 4 V1 = the film's own crowd shot, fixed centre crop; V2 = picture-only cover (video-only subclip of PHM 1369.6, 2.333 s, scale 177.78, centre x 500), ENABLED; no audio on it.
7. Tight pauses (house rule): the pauses removed are in the plan table and in the PAUSE CUT markers.
8. A1 review level per beat = -17 LUFS (gains in proof/LOUDNESS.md).
9. Beat 3 wide shot framed on Speed at 108 % (host out); beat 6 store shot at 214.29 % (top 896 lines, "2003" below the crop); seat shots full height centred on Michael.
10. Beat 7's join is a camera change (medium -> close-up at 103.103), not a same-camera jump cut; the marker "HEAD LOCK at STOP 2" is on it anyway.
11. Beat 1 opens on the host for 0.21 s (the interview's own cut-in); not trimmed (it would cut "You"). Beat 7 shows the host from 97.389 to 99.224 over Speed's voice (1.40 s of the cut); kept (it is the interview's own edit). Both flagged with markers.
12. Beat 6: other people (the mall's extras) are inside the crop at 1338.8-1341.2 and 1342.2-1343.0; not covered, flagged with a marker (the brief's "nobody else inside the crop" is not met; a tighter crop cannot hold Michael).

13. Beat 6 is not tightened inside: the first reading's 0.40/0.80/0.90 s "pauses" are voice over the store-music bed (real dips 0.17-0.25 s at 1341.6, 1346.6, 1348.8), so there is nothing to trim; this is why the tight runtime is 47.67 s, not the table's 44.4 s.

## Skipped
- Razor at the shot changes (replaced by key pairs, decision 5).
- Nothing else of the brief's STOP 1 list was left out. Nothing saved, nothing exported, no head lock/captions/labels/grade/zoom/transitions/SFX/CTA/music/Topaz.

## Hard rules in force (from the brief)
Lock `projects/_onyx-batch2-2026-10/.locks/premiere.lock` for every Premiere window (reads included); quiet gate read inside the lock; never move his playhead; restore his active sequence; never save / export / app.open / close Premiere; no audio playback; small.en CPU under `.asr-lock`; no downloads; nothing on C:; commit nothing; write only under this folder.
