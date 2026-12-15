# BRIEF (full edit): "Michael Shut Down Toy Stores", his Tella walkthrough, 15 Dec 2026

## ▶ STATUS: resume here
- 15 Dec 2026 ~12:50 PKT: Affan typed in this session "go full edit base style + creative" with his Tella
  https://www.tella.com/video/michael-jackson-video-editing-guide-3mke5gxn (4:17). Go verified: it is his own message in this chat.
- Files: `guide/guide.mp4` (copy, never played), `guide/guide.vtt` (Tella's transcript, mixed with the raw-cut audio playing under him),
  `guide/sheet1-6.jpg` (frames at the moments he points).
- Cut = HIS live sequence, read-only 12:50 (`premiere/readback.tsv`, the raw cut is saved as `premiere/readback_rawcut_0550.tsv`).
  He tightened it to 33.017 s and lifted clips to V2: those are his overlay slots. His deletions are decisions.
- The full edit is built on a NEW sequence / code-built render. His raw-cut sequence is not touched.

- **Overlay decisions (13:35):** 8.38-11.00 toy store = NOT FOUND (3 web searches, local scan, one YouTube API search: only paparazzi clips at Tom's Toys / Ed Hardy, YouTube then bot-blocked the pull) -> his own fallback, Prince's actual footage, no overlay, no transition there.
  12.90-16.12 = AI clip (Higgsfield Kling 3.0, employees + cardboard only, no real face) with a vintage grade in code, letterboxed on its own band, 0.5x.
  20.40-22.03 young Prince = NO clean child-Prince VIDEO found (helper: toddlers only, text/blur on every moving one, the only ~4-year-old is a still) -> Prince's own footage; named in the report, his call.
  28.73-30.77 crowd = Take Two Bucharest walk-through (E:), letterboxed, 0.8x, 3 soft flashes. Label PRINCE JACKSON / MICHAEL'S SON at 3.62 s. CTA prompts 16.4 s + 25.0 s. Fade to black 32.30 s -> end.

## His cut (words as placed, timeline s)
"Give me the most Michael or unbelievable moment you did with your dad. | I look back on it now and it's shutting down toy stores. I think
that's just insane. It's crazy. It's really, and for me that was normal growing up, but looking back and seeing it now is, and I always
remember they would cardboard or tape up the window so he could have privacy in there. | Did you get it as a kid what they were doing or
did you really, did it hit you? Or I understand it more now, like it was explained to me as a kid and why they were doing these things,
but after seeing it kind of a third person point of view and why he had to do things like that. | It's not an easy thing to do to shut
down a toy store. It really is. It's one of those MJ things."
He removed: "for like three of us" (the stumble), the Heal Los Angeles Foundation line, and "you know, but" before "it really is".

## His notes = overlay slots (V2) and what goes in each
| Slot (timeline s) | Words under it | His direction (Tella) |
|---|---|---|
| V2 0.00-1.37 | "Give me the most Michael" | Use Prince, not the host: a shot of Prince in this exact same setting, NOT speaking, just listening to him. |
| V2 8.38-11.00 | "for me that was normal growing up, but looking back and seeing it now is" | MJ in a toy store, private, no one there / shopping or with his kids. NOT the supermarket clip ("it's not a toy store, don't resort to it"). If none is found, resort to the actual footage (Prince). |
| V2 12.90-16.12 | "cardboard or tape up the window so he could have privacy in there" | Generate a vintage 2000s-looking clip of toy-store employees covering the windows with cardboard while Michael is inside. Letterbox, slow motion, does not have to be realistic, can be a little animated / vintage. |
| V2 20.40-22.03 | "it was explained to me as a kid and" | "Self-explanatory": Prince as a kid. |
| V2 28.73-30.77 | "it's not an easy thing to do to shut down a toy store" | Any overlay of MJ overwhelmed by a crowd / camera flashes / paparazzi (not necessarily a toy store). |
| End | after "MJ things" | Fade to black at the end. |
| Style | | "Base style plus creative effort, editing, all that stuff": the AW house kit + the effects already accepted (no new untested effect). |

## House kit (hub gate item 1)
Topaz every take, head lock at same-camera cuts, AE grade, glow bars / white edge on every letterbox or split, caption pass just under the
lips, README §3 zoom depths eased, 2 subtle SUBSCRIBE prompts (README §12), soft SFX on every entrance, NO music, fade to black.

## Rules that bind this build
- Never real MJ likeness generated: the AI clip shows employees and cardboard only (Michael implied, never drawn).
- Minors: Michael's own children allowed; any other child = flag. SOP rule 3: overlays are real HD VIDEO, no still cards.
- Higgsfield credits need his yes (preflight is free). Silence: no playback of anything.
- 22.7 ms sound lag of the KIIS mezzanine (sync test): the audio is placed 22.7 ms earlier than the picture clips in the build (content unchanged).
