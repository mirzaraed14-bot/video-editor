# RUN: mj-giraffe-money (AW Short, "Michael Had Giraffe Money")

## ▶ STATUS: resume here (15 Dec 06:18 PKT, DONE: raw cut placed, all checks run, reported. STOPPED: waiting for Affan's creative direction)
- Sequence "Michael Had Giraffe Money - raw cut" (bin of the same name) in ABW12.prproj: 1080x1920 60 fps, 48.000 s, V1 7 clips / A1 7 clips,
  15 markers. Placed 06:16 (8 s window); his active sequence + playhead restored and proven; "Sequence 02" untouched; nothing saved or exported.
- Checks: read-back mismatches none (`premiere/READBACK.md`); source share KIIS 46.1 % / Steve 28.1 % / Eddie 25.7 %; flash 0; rows -17.3 / -16.75 /
  -17.0 / -17.0 LUFS, peaks <= -1.8 dBFS; re-transcription matches, nothing leaked ("Any" at 0.00 is only heard by ASR with a silent lead-in,
  `asr/head_pad.txt`); lip sync + anchor test pass. Proof of the placed framing: `proof/framing_placed.jpg`.
- Do NOT write to the sequence again without Affan's go.

## Measured edges (source seconds)
- 1a KIIS 342.4333-344.7667 (host), 1b 344.7667-353.75 (Prince). Row 1 = 11.32 s.
- 2a 364.1833-368.0333 (Prince), 2b 368.0333-369.70 (host on screen, the upload's own cut), 2c 369.70-375.0167. Row 2 = 10.83 s.
- 3 Eddie (upload time) 313.55-325.90, 12.35 s. Ends on the upload's cut to the wide shot; his stand-up stays.
- 4 Steve (upload time) 148.20-161.70, 13.50 s. Enters at "This" after the upload's whoosh transition ("Really smart guy." left out);
  ends after "number". Three baked 1000 Hz bleeps at file 30.346 / 34.756 / 39.226 s (the fourth, 42.686, is the next line, outside).

## Source files
- Steve: ONE section, upload 120-218 s (hub, 15 Dec 05:49: sections of 2 min or less, not the whole 3:37 clip), 1920x1080 29.97,
  `raw/stv.mp4`; file t=0 = upload 120.0 s. The first whole-clip pull was stopped before it called YouTube.

## Log
- 05:30 brief and rules read. KIIS on disk (1920x1080, 23.976). The KIIS file's first audio packet has a stray pts 0.0227
  (dts 0): decode with `asetpts=N/SR/TB`, not `first_pts=0`, or the sound lands 22.7 ms late.
- 05:40 Eddie section 1280x720 59.94 (612+234), no bot page. Lip sync checked on mouth strips (m/b closures on the audio).
  Anchor test PASS (`proof/anchor_edd.jpg`). Levels measured: KIIS +1.7 dB, Eddie +4.8 dB, every row within 0.3 LU of -17.
- 05:46 Steve pull refused by the block flag.
- 05:48 the hub cleared the block (false positive). 05:5x Steve's section pulled.
- ~06:00 row 4 measured; picture test PASS (`proof/anchor_stv.jpg`), lip sync PASS (`proof/stv_mouth.jpg`), levels stv +3.6 dB.
