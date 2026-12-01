# NickEh30 Family Friendly GTA 6 - RUN (STOP 2 = the finish build)

## ▶ STATUS: resume here
**26 Nov 2026, STOP 2 BUILT (v1g, no SFX): `outputs/nickeh30-family-friendly-v1g-nosfx.mp4` (copy `X:\Claude Projects\Exports\nickeh30-family-friendly-v1g-nosfx.mp4`).** Nothing was listened to. **"isn't it?" is NOT in the file** (no source; see Open).
Started on Affan's chat word "when i give you the tella that means start the build" (his Tella closing words 11:05: "start the build now"). Finish surface = a code-built flat render (Travis A2 v8 chain copied into `v1/`), NOT his Premiere timeline;
Premiere contact = read-only reads of his live sequence (09:23 and 11:23, identical; his active sequence + playhead unchanged each time; nothing saved, exported or played; lock released).
`v1/` and `X:\...\Exports\nickeh30-family-friendly-v1.mp4` (an earlier draft) are superseded by v1g.

**Independent judge (fresh Opus, frames only) on v1c:** PASS 16 / FAIL 2 / CANNOT-TELL 3 (sound rows). Its defects D1 (throw caption over Jason), D2 (two one-frame glitches in beat 9 = a join in the lossless plate; the plate is now re-timestamped and every frame order-checked), D3 (a caption on his glasses at 40.5-40.95), D6 (SUBSCRIBE cursor in the bottom safe band) are fixed in v1d; D4 (dark band under the disc box) lifted; D5 (captions over Tim's mouth, follows the nose-to-lip rule) and D7 (apostrophes) left. Report: `v1/proof/JUDGE-REPORT.md`.

### Open (the first things to tell him)
1. **"isn't it?" is not in the footage.** `nick_c52` (12.083 s) ends on "me"; no local file has more. Options: his OK to download a longer c52 / the stream VOD around 24 Nov 22:38, or keep the 0.5 s ending hold (last frame + room tone + fade) that is in v1c.
2. **Nothing was listened to** (silence rule). By-ear list: (a) the three italic NPC captions OH MY GOD / DUMB*SS / B*TCH are UNVERIFIED (the ASR heard none of them; placed by the loudness profile; the speaker is open); (b) the bleep on 6a2; (c) the demonic voice (measured only: pitch 150 -> 114 Hz, loudness matched); (d) the head of "dang" and "not" after the 2-frame move; (e) the SFX mix.
3. **About 3.3 s with no speech** from "What?" (31.9 s) to the Tim line (35.2 s): beat 7 + his own extension ask (the throw); the 2 s clip-pause rule is broken on purpose, flagged.
4. **The stoplight shot is weak:** Nick's c29 night clip (the lamps are 30-40 px in the source). Not searched: `gta6-everything-new`, `gta6-bigfoot-secrets`, the slow-mo `hq_*.mov`, the low-res `research/screen*` clips (`v1/src/stoplight.md`).

### Where I deviated from his timeline (each one logged; all reversible)
- 7(a) got 7(b)'s framing (his words: "remove Jynxzi completely"); the stream picture is cropped from y110 so no counter/toast strips show.
- 6b1/6b2: Position x 672 -> 542 so Jason leaves the caption band (his 07:24 note: captions must not overlap his body).
- The throw extension re-crops the stream picture to x270-1350 (the man falls at x1180-1420, outside his crop); `jyn_2` 21.1-22.9 s; Jynxzi's cam never shows (it starts at x1350+ and y653+).
- 9d: the head of "dang" and of "not" moved 2 frames earlier (they were cut 17 ms inside the sound).
- Head steady: constant per-piece offsets at the same-camera joins (Joe 2b/2c, Tim 8b, c52 9a/9c1/9c2, 9d b) so the nose no longer jumps (before: up to 20 % of the face width; after: <= 4 %).
- Transitions chosen by me (peach / pink / green), none on a piece under 45 frames. **Push-ins (added in v1e after he asked "why are there no zooms"):** the AW house push per shot change (one layer per same-camera run, depth by block length, pivot on the face / the seam, gentler 0.88-0.90 on Joe and the 6a3 close-up), plus his 9d push and a slow push on the stoplight. Tim is left without one (a 60-75 px corner cam: mid-shot only).
- The ending hold: +0.5 s (last frame frozen, room tone from the pause, a 0.5 s fade to black).

### His notes after the first delivery (27 Nov)
- "why are there no zooms" -> the AW push-in on every shot (v1e).
- "the first oh my god literally no one is saying that, turn that into *playing*; then the dumba** b*tch after, put a little label that the NPC is saying it" -> v1f: the upright OH MY GOD (20.2-21.6 s, the ASR's guess) is now the italic annotation `*PLAYING*`; the NPC lines stay italic (OH MY GOD / DUMBA** / B*TCH) with a small `NPC` label at the bottom (21.56-24.1 s). Read: only the FIRST oh my god is replaced; the NPC's own "oh my god" before the swears stays (tell me if he meant that one too).
- "the whoosh sound effects are too loud" -> v1f: transition whooshes -19 / -20 / -21 dBFS (were -11 / -12 / -13), the throw whoosh -22 (was -14), the label swishes -25 (were -17); the hits and the BRAAM are unchanged.
- "remove all sfx" -> v1g: the audio is the dialogue only (+ the bleep on 6a2 and the demonic voice on 6a3, which are processing, not SFX); no whooshes, hits, label swishes, BRAAM or SUBSCRIBE cue. Same picture as v1f (stream-copied); the v1f mix with SFX is `v1/audio/mix1.wav` and `Exports
ickeh30-superseded
ickeh30-family-friendly-v1f.mp4`. Rebuild = `NOSFX=1 python -I v1/build/mix1.py` -> `audio/mix_nosfx.wav`.

## Defaults taken
1. Jynxzi out of the whole of beat 7.
2. **"dang" is the first word of 9d** (two ASR passes + a voiced spectrum; "it's" follows it, so the whole line "dang, it's not looking good for me" is intact). It is NOT deleted: 9c3, the piece he deleted, was not that word (the STOP 1 forced alignment put it there wrongly). His 10:33 "zoom here when he says dang" = the push-in that starts at the head of 9d. This replaces the earlier "dang is deleted" reading (TELLA-1 section 6).
3. Black bands -> the blurred twin (a dark-grey floor, never black) with white glow bars on the panel edges (his "letterbox format"); slivers of the other panel (< 25 %) dropped.
4. 6a2 ("bitch") bleeped (1 kHz) and starred; "dumbass" kept, starred in the caption.
5. Gore unblurred (his 07:31).
6. "Jason throws Lucia" = his words, confirmed on full-resolution frames (a man in a white shirt with a backpack throws a woman with long dark hair in a red top). The STOP 1 BRIEF said "a man": it was wrong.

## Coverage: every Tella row -> what covers it (checked on frames of the file unless marked)
| Tella | His ask | Covered by |
|---|---|---|
| 00:01 | classic AW style | engine: AE grade, glow bars, caption glow stack, house transitions, SUBSCRIBE x2 (16.0 s, 31.0 s) |
| 00:31 | disc-box overlay at "GTA 6" | V2 slot 0.95-1.83 s = `gta6-reviews-compilation/overlays/clips/o2b_unboxing.mp4` in the kit letterbox band (the file that Short used) |
| 00:57 | "possible" cut midway | 1b tail kept at his +0.1 s; the word is whole (STOP 1 edge table) |
| 01:36 | stoplight full-screen slow-mo | V2 slot 3.87-5.30 s = `nick_c29` 6.40 s at 0.5x + a slow push-in (weak, see Open 4) |
| 02:04 | 1d letterbox, glow lines, zoom | 04_1d (158 %), glow bars on the panel edges, no split |
| 02:42 | Joe zoomed all the way in | 05_2a / 06_2b / 07_2c / 10_4 at his 221 %, full-bleed, head offsets |
| 03:28 | Nick evil, grey, flash grey | 09_3b: saturation to 0 in 4 frames + a +30 flash at the cut, back in 2 frames |
| 04:16 | remove this | 3c stays deleted |
| 04:59 | glow line at every split seam, ONE caption base | seam y960 on every split; one caption base (seam / nose-to-lip on his zooms) |
| 05:58 | demonic voice + red glowy eyes + grey | 14_6a3: grey (6-frame flash), iris-tracked red glow (MediaPipe FaceMesh, 204/204 frames), voice pitched -0.76x + growl layer + double + room, BRAAM + sub-drop under it |
| 07:05 | game panel zoomed, no face of him, no blur | 15_6b1 / 16_6b2: his 127 %, the cam sliver dropped, Px moved to clear the captions |
| 07:48 | cut this out | beat 7's first 1.417 s stays cut |
| 08:03 | zoom into Nick, remove Jynxzi, glow line | 17_7 / 18_7 / throw: his 125 %, Jynxzi never on screen |
| 08:23 | extended throw | 18x_7throw: 1.8 s, release at about 21.55 s, the fall |
| 08:45 | *Jason throws Lucia* | italic annotation caption over the throw |
| 09:35 | vignette all but the profile box and his face | beat 9: keep rect + face ellipse, rest at 30 % |
| 10:21 | zoom from "dang", keep zooming | 25_9d + 26_9d (+ hold): ONE push-in, Z 1.0 -> 0.80, pivoted on his face |
| 10:49 | he must say "isn't it?" | **NOT SOURCED** (Open 1) |
| standing | captions, labels, SFX on every graphic, CTA x2, bleep | all in; labels NICKEH30 / JOE BART / TIMTHETATMAN (bottom, Gretaros, glow rule) |

## Files (v1/)
`build/` = cutjson (his cut -> cut.json), pieces1 (picture from raw), topaz1, eyes2, faces1, audio1, mix1, make_timeline1, finish.py (the engine), plate1, final1.sh, gate1 / sync1 / sync2 / capsync2 / capvis1 / headjoin1 (the gates).
`captions/` = asr1, fixwords, synthetic.json, captions.txt, make_plan, postplan, render_caps, capcut_pass. `proof/` = contact sheets, stills, `gate_report.txt`, `caption_sync.tsv`, `caption_first_frame.tsv`, `sync_picture.tsv`, `sync_topaz.tsv`, `eyes_check2.png`.
