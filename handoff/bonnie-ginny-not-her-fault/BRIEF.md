# BRIEF: "Movie Ginny Wasn't Her Fault" (AW Short, Bonnie Wright), STOP 2 = the finished .mov (code-built; nothing written to Premiere)
▶ STATUS: written 30 Nov 2026 (machine clock ~20:50 PKT) from Affan's Tella walkthrough. Resume here: `STOP2-NOTES.md` (his notes, resolved), then `RUN.md` ▶ STOP 2, then `build/`.

## What he asked (his Tella, 30 Nov; `STOP2-NOTES.md` has the timecode map)
1. His live edit of the STOP 1 cut is the BASE (read back 20:13, `stop2/readback_live_20261130_2013.tsv`): 29.117 s, he trimmed ~4.5 s, deleted the three film covers and the two V3 placeholder labels, and dragged four face clips up to V2 to MARK THE OVERLAY SLOTS: **O1 2.567-4.917, O2 8.633-10.367, O3 13.583-16.150, O4 18.833-21.350**.
2. Ginny-Weasley overlays in those slots, "from the later movies", **a different scene each**, in the **letterbox look, zoomed in tight** (like Bonnie's tight framing), not zoomed out.
3. "The classic Abundance Wisdom style": transitions, captions, colour grade, everything. Subscribe CTA: first prompt **after 10 s**.
4. "A very well polished edit, enhance it" (the earlier jobs "weren't that impressive when starting out"). He is at the gym: no questions to him.

## Catalog pass (CLAUDE.md rule 5): state
Read: all of `research/effects-catalog/CATALOG.md` (FX-01..81) and all 137 images in `shots/` as 5 tiled sheets at 320 px (NOT full-size one by one: a gap, said in the delivery).
- **Fit this Short:** FX-29 Float Frame (footage never fills the screen: the letterbox overlay is a framed window over a dark field), FX-42 Kin Tag (name / role / relation stack beside a face: the "BONNIE WRIGHT / played Ginny Weasley" label from frame 1), FX-37 Ghost Dissolve (the overlay enters on a visible double exposure of Bonnie, not a cut), FX-40 Slow-Burn Portrait (one slow push on the tight Ginny face), FX-78 Cinema Vignette (the film window gets the heavy oval vignette and a warm-dark tint: it must read as FILM, not as a screenshot), FX-22 Red Isolate (her red hair: not used, a possible later accent).
- **Not yet used on this channel (as far as the hub files say):** FX-42 as the label, FX-37 as the overlay entrance.
- **The previous HP Short leaned on** (Radcliffe v4): object scenes (Polaroids), the HBP full-frame cover, purple / cyan transitions.

## What this Short does better than the last one of its kind (1 %)
- Every film window is **framed by what is in the shot**: the letterbox band is a TIGHT crop on Ginny's face (measured per frame by YuNet, the crop follows her), lifted so the caption line falls under her mouth, not on it; the burned-in subtitles of the Burrow Short are INPAINTED OUT of the two windows used (`build/clean_burrow.py`), not covered.
- **Topaz Iris x2 on every face shot and on the two DH2 film windows** (A/B at full size first: natural skin, crisp eyes, no plastic; poster text in the blurred background becomes garbled glyphs, flagged), stabiliser and Chronos OFF so the head lock and the timing are untouched.
- The label names her as Ginny from frame 1 (the IG top comment is "Is she Ginny Weasley?", 1,237 likes), as a Kin Tag (BONNIE WRIGHT / PLAYED GINNY WEASLEY), not a credit card; the host gets his own tag on his question.
- **Camera cuts of the source are frame-exact** (ffmpeg scene detect on the section file): no stray host frame in Bonnie's framing, the head lock never spans two cameras (STOP 1's times were one source frame early).
- Cuts he made are kept exactly. The two host-cutaway stretches he left uncovered (4.92-7.07 s, 23.53-25.63 s) STAY (he deleted the STOP 1 covers: his hand is a decision); one-line undo = a fifth/sixth Ginny overlay there.
- NOT built (said, not hidden): FX-37 Ghost Dissolve on the overlay entrances (the kit's purple dip / cyan blur are used), FX-40 Slow-Burn push, more than 2 distinct later-movie SCENES (HBP Burrow x2 shots, DH2 epilogue x2 windows: YouTube is flagged blocked since 27 Nov, the hub was asked).

## Rules for this build (hub + memory)
Hook = claim only; captions just under the lips, ONE base, from frame 1; labels LOW; two subtle CTA pills (the first after 10 s, never a label / the last 3 s); NO end screen; NO music; the kit's swish on every transition and a quiet card sound on the label; head steady across same-camera jump cuts; censor drug / self-harm words (none expected); media on X:; Lanczos on real faces, Topaz only where the hub's rule allows and watermark-checked; never save or export his Premiere; no playback; ASR on CPU under `.asr-lock`.
