---
name: feedback-faces-never-flashed-out
description: Affan 2026-12-03 — a grade preset must never wash a face out or whiten dark skin; faces look organic and stand apart from the background
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6a4c07a0-f5c4-4440-989e-4e56a30baeef
  modified: 2026-12-03T05:20:15.413Z
---

On the Michael Caine AW Short, Affan liked the video but rejected the colour: Caine's face was so flashed out and white that
it blended into the white backdrop, and in the Morgan Freeman shots Affan wanted the black skin shown, not whitened by the
preset. In general: faces and their colour should look nice and organic, and the skin should pop out from the background.

**Why:** the stock AW After Effects grade clips bright skin and its vignette drags a white backdrop down to the same
brightness as the face; it also lifts and oranges dark skin. Pushing its input (gamma / saturation) made skin look sunburnt.

**How to apply:** before shipping any grade, compare each face with the source and with the backdrop behind it, on real
frames, and fix a face that blends in before he has to say it. For this video v2 tried a skin-selective grade on the
interview shots (`projects/caine-saw-her-on-tv/build/finish.py` `grade_skin`); Affan had not judged v2 when this was
written, so it is an option, not a locked method, and not a licence to swap his grade elsewhere.
**Scope: the colour GRADE only, not transitions.** He picked the E17 light leak himself (7 Dec 2026, smj menu), and it is in
the trio, Thor and Humble Shorts at the house white lift (`WHITE_CAP = 0.40` in `fx_hp.py`); he shipped Thor and Humble. On
22 Dec 2026 the hub (Dumbledore) and Paris's session both misread this rule and tried to remove or weaken that transition.
Don't: about 4 warm frames at a cut are his style.

Related: [[feedback-aw-grade-faceless-only]], [[feedback-fix-only-what-he-named]].
