# Opening guide (first 3 seconds only), fixed 11 Dec 2026
Each sheet has 8 videos, one row each: code at the left, then 8 frames from 0.0 to 2.8 seconds (0.4 s apart). `words.tsv` has the words of the
first 7 seconds (machine-made, may have small errors). The captions burned into the frames show who is speaking only indirectly: check if the
mouth of the person on screen is moving or closed/listening.
Columns (tab-separated, this header): code	first_face	first_voice	to_face	kind	why
- first_face: who is on screen in the FIRST frame. STAR (the famous person the video is about) / FAMILY (their relative) / OTHER (anyone else) / NONE (object, text, no face)
- first_voice: who says the first words. SAME (the person on screen in the first frame) / SOMEONE_ELSE (a voice that is not the person on screen) / UNSURE
- to_face: YES only if the first words are spoken BY SOMEONE ELSE, addressed directly TO the person we see in the first frame (a question, an insult, an accusation,
  a compliment: "you...", "tell us...", "did he...", "do you think...") so that we watch that person take it. NO in every other case (they speak themselves, a narrator
  or fan talks ABOUT them, the interviewer is the one on screen, photos with voice over).
- kind: QUESTION / ATTACK (insult or accusation) / OTHER, only when to_face = YES, else -
- why: max 10 words
