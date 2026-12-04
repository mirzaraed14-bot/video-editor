# RUN: abw11-seq34-short (@affanwizu captions, ABW11)

## ▶ STATUS: resume here
**2026-12-04: DONE, caption_qa PASS, hand-off sent.** `abw11-seq34-short.srt`, 67 cues, 0 → 62.317 s, NORMAL yellow single-line (he said only "caps"), baseline **y1220** (median chin y1105 + 115). Lowest chin y1245 at 20.3 s = he looks down for ~1 s on a V2 clip (19.77-20.85): the line touches his beard there; one base per video kept.
Sequence: **ABW11 · Sequence 34**, 36 V1 + 4 V2 clips (V2 fills the V1 gaps, same source) of `X:\Recordings\Btch 30 Nov\C1524.MP4`, 60 fps, 40 A1 clips, nothing on A2+. Read only, nothing changed in Premiere.
**CENSOR:** 43.16 "suicide" is captioned `s*icide` (the AW asterisk form); his audio still says it (not touched: captions-only lane). Asked him once whether the audio gets a bleep too.

## Content
Big-budget movies, shows and games hide hints and easter eggs (who the rulers are, conspiracy theories), sometimes child-related stuff (Cuties 2020, Balenciaga), "allegedly" because the elites lean to satanism; karmic retribution = the poisoned apple (told = s*icide, not told = murder), so corporations show it first and later say "we showed it".

## Steps
1. `sequence_reference.py "Sequence 34"` → 62.317 s, GATE A OK.
2. `chin-line.py` → y1105 → y1220.
3. `work/run_all.sh` (launched detached; a background `until grep ALL_DONE` waited on it): transcribe ok (1), 7 windows, codeswitch ok (1).
4. `captions.txt` → build.py `--y 1220 --srt --dur 62.317` → caption_qa: FAIL HANGING 23.72 "allegedly allegedly" (two slow emphatic words, 1.65 s) → one cue per "allegedly" (also at 55.28) → **PASS** (warns understood: "car..." = karma; LONG WORD allegedly; "aisa" is right).

## Flags for his ear
21.85 "balenciaga ka bhi" · 42.41 "s*icide kari hai" (kari / ki) · 60.00 "hamne kuch chhupke ni kia" (ur heard "koi chhupke ni kie") · 2.13 "tv" kept lowercase.
