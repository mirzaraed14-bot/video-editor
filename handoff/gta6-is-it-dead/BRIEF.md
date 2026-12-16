# BRIEF: video 54, "Is GTA 6 dead?" (C1561, Affan Afterhours long-form)

## His ask (16 Dec)
"X:\Recordings\Afterhours\C1561.MP4 start an editing session in premiere of this video". Hub brief: one full build on a new
sequence "GTA 54 - <title>", better than his last upload. He recorded from the approved script (15 Dec) and riffed about 2x past
it: the cut keeps every line he SAID, in his order; a script line he did not say gets no card.

## Baseline (from files, not memory)
- His last upload is video 43, "How Manni L Perez Got Picked To Play Lucia In GTA 6" (12 Dec, 9:30). Its timeline is not in ABW11
  or ABW12 and nowhere else on this PC, so it is NOT measured here.
- The measured baseline is video 51 as built (DELIVERY.md): 254 pieces; V6 31 graphics + 47 face-motion scenes; 131 SFX cues; voice
  about -17.4 LUFS. Plus 49 v2 as he shipped it (his only changes: four restart trims).
- What hurt 51: viewers caught the premise backwards; we had it only as a delivery-note item, and the verbatim card showed the
  contradiction on screen (LESSONS 9 Dec). He unlisted it.

## What 54 does better (named, each checkable)
1. **Premise as a stop, cards gated.** His claims were set beside the sources BEFORE the cut (research/CLAIMS-HEARD.md: premise
   holds); the 4 side items went to him as their own message. New gate: every on-screen word is checked against CLAIMS-HEARD.md
   before its render, and no card runs under a line that misstates its source (the 51 failure).
2. **Script looks covered, measured on his eyes.** Head yaw (eye-line) said "reading" 69 % of the cut, but frames show those spans
   are him talking to the lens. His off-lens looks are eyes/head down or eyes aside for 0.8 s+: 49 spans, 89.8 s (work/cut/down_tl.json:
   lids + head pitch + iris; precision and recall both checked on frames, review/frames/). Every one sits under full-frame gameplay
   or a card; zooms never touch one. Proof: the plan asserts 100 % cover of every span; after placement a frame read. 51 did not
   measure this.
3. **Cut proven word-safe.** On top of 51's per-piece ASR and CTC joints: a whole-cut locked-vs-tightened large-v3 diff and a CTC
   compare against the raw at every joint it flagged (0 words eaten; RUN.md step 2).
4. **Post-launch gameplay first.** GTA 6 footage pulled for 48 and 49 (gta6-first-100k: robberies, ATM, bank, cars; gta6-everything-new:
   streams) mapped to his beats before any trailer shot; every clip carries its handle (FX-39), cams labelled, chat and counts blurred.
5. **Three catalog moves new to the long-forms** (table below): FX-36, FX-27, FX-45.
6. **Spoiler-safe.** A SPOILER tag runs the whole post-credits passage (his "spoiler alert" kept whole); side missions only as he
   names them, thumbnails and the Red Hulk title blurred; no ending or post-story footage anywhere else.
Carried: echo removal before placement; A1 DeReverb 0.40 -> Amplify (measured) -> Hard Limiter -6; about 10 hard-cut zooms a minute
at 1.30/1.50, none within 0.8 s, none on a glance span; bed 3 dB under 48's level, its own track per section, out under every zoom;
a crisp SFX on every graphic; labels only from his words; "shit" and Cal's "f***ing" bleeped (audio and screen).

## Catalog pass (video 54, 16 Dec)
**Read:** CATALOG.md FX-01..FX-81 in full; all 80 code stills (projects/gta6-more-story/work/catalog/main_01..07.jpg; shots/ holds 79
still files); all 58 motion strips in shots/: 42 on 50's strip sheets + the 15 those left out (FX-60..66, 68, 70..75, 80), sheeted for
this job in work/catalog/unseen_1..3.jpg + pc-tale-of-tape-strip.jpg, FX-36's own strip (unmapped in catalog.json), opened on its own.
**Last video (51) leaned on:** rebuilt post cards with read-along (FX-54 + FX-34), the dated strip (FX-68), banner bars (FX-65), a
count (FX-71), source handles (FX-39), section slams (FX-80); 47 face-motion scenes. 49 leaned on gameplay panels (42) + face zooms (22).
**Fits this video** (times = tightened clock, transcript/cuts.json):
| move | where (his words) | channel status |
|---|---|---|
| FX-36 Tale-of-Tape Strip | "GTA 5 online in that screenshot I saw had more live viewers than GTA 6" (~6-18 s): GTA V vs GTA VI, released 2013 / 2026, live Twitch viewers 16 Dec 14:53 UTC 204,631 / 36,047 (TwitchTracker, research/gate/GATE.md); "GTA V" on screen, never "GTA 5 Online" | **new** on long-form |
| FX-27 Red Word Quote (rack-out) | "someone at Rockstar actually confirmed ... sideways expansions, they absolutely can" (~339-349 s): Phil Hooker's exact Bloomberg words, "more sideways than upwards" in red, + "Nothing announced" | **new** on long-form (one Short used it) |
| FX-45 Liner-Note Highlight | "I made a video ... 70 percent ... the buildings will be enterable" (~278-298 s): his own July Short's line with "67%" turning yellow, labelled as HIS July Short (default; his answer on side item 1 can cut it) | **new** |
| FX-71 Funnel Count | "I'm making $200,000 per vault" (~47-52 s): his number counted up over gameplay, "PER VAULT: $200K", labelled as his (never a game fact). FX-75 punch-in DROPPED: the only vault HUD on disk (jason2-bags, a story heist) reads $3,000,000 / +$1,000,000, which contradicts his line | carried |
| FX-54 Dark Headline Card | "it absolutely deserves game of the year" (~405 s): "GAME OF THE YEAR · The Game Awards · 10 Dec 2026" | carried |
| what people say (title card) | "people are saying GTA 6 is dead already" (~378 s): the "GTA 6 is DYING already?" title + views (YT-LANDSCAPE.md) | carried |
| FX-39 Source Handle Tag | every streamer / YouTube clip | carried |
| FX-80 slams | section turns, words from his lines only | carried |
**Not for this video:** maps and places (FX-01..03, 20, 24, 61, 62: no geography in his lines); archive skins (FX-43..50: no archive);
sports data charts (FX-72..74: no series data in his lines); host-set builds (FX-10, 31, 51); interview/call props (FX-56..60: no
interviews or calls); FX-53 HUD inset (it shows his face, which must not show during glances).
