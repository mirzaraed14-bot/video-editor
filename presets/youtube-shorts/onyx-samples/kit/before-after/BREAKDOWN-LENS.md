# The breakdown lens: what Affan analyses in a Short (learned 2026-11-27)

The BEFORE half of the review is a real breakdown of THEIR Short in his terms, not a pitch. Rule from Affan, 11-27: "the feedback isn't enough, it feels like we're just trying to sell them our short; we need to actually break down the short ... then show our sample".

**Where this comes from** (all read, nothing played): the analysis parts of 6 of his reaction transcripts (`projects/*-reaction/transcript/words.json`: HPP Brad Pitt, Ready State, Ruslan, Lunch Table, Prophecy Watchers, Heretics), the six organic reel scripts (`projects/_onyx-organic-2026-11/SEQUENCING.md`), the @affancuts post caption "Your short isnt bad, your format was incorrect" (2026-11-08), and the names of the reaction exports in Drive (`G:\My Drive\Onyx Batch 7 Nov`, `Onyx Batch 15 Nov`; their transcripts stand in for the videos).

## What he checks, in his own words
| Check | His rule |
|---|---|
| **Title** | A curiosity loop OPENED by the title, never a statement; ~6 words; "if I landed on this short, why should I click?"; grammar and punctuation do not matter, short and hitting does |
| **Length** | Under ~50 s (his default 45 s, 55 s max, "don't go over a minute"); longer = harder to retain and more effort = "a net loss"; 1:38, 1:46, 2:00 Shorts get called out |
| **Hook / start** | Starts on the strongest line ("start from here, we saved almost 20 seconds"); who it is and why it matters, early |
| **Tangents** | Only parts directly tied to the hook; side information risks retention |
| **Captions** | A staple (mute viewers scroll off without them); white primary, colour secondary; close to the mouth |
| **Clutter** | Watermarks, extra cameras, overlays: "what am I looking at?"; split screen, head tracking |
| **Packaging / editing** | "Extracted from the interview, captions placed, uploaded" vs motion graphics, dynamic, on par with the show's brand; a minimal look needs good editing to hold people |
| **Platform fit** | YouTube bold and poppy, Instagram minimal; an Instagram variant is an underrated upload |
| **Channel context** | Subs vs average views: "this channel is very healthy ... it's packaging" |
| **Tone** | Always lead with what works ("the content is there, you cannot say it's not valuable"); the fix is the packaging, never the person |

## How a review uses it
1. **Measure first**, never guess: `analyze_short.py <their.mp4> <out_dir> --views N --median N --title "..."` (duration, cuts and average shot length, loudness, whether speech runs to the last frame, a 0-5 s frame strip to READ for a name card or title). Views and the page median come from the YouTube API and are always dated.
2. **Pick 4-6 callouts** in `ba.json`: each `{kind: works|further, label, text, at}`; at least 2 `works`; each is true on screen or in the data, and its evidence goes in `their.facts` (a callout with no fact there does not ship). Max 2 lines of text, plain words, never insulting.
3. **The AFTER tags answer the `further` callouts** (no name card in 5 s -> NEW HOOK; two numbers -> ONE NUMBER; cut-off ending -> THE PAYOFF) and add what the episode gave (CONTEXT FROM THE EPISODE).
4. Not claimed unless measured: caption height vs the mouth, music, colour, anything about audio quality (never played).
