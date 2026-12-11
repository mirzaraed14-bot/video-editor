# Tag guide: one row per Short (fixed 11 Dec 2026, before anyone tagged)

You are describing short vertical videos made of interview clips. For each code you get a folder with:
- `mini.jpg`: frames with their time burned in (2 per second up to 4.5 s, then 1 per second). Reads left to right, top to bottom.
- `words.txt`: what is said, `[second] words` (a machine wrote it; names may be misspelt; it doesn't say who speaks).
  If it's missing, read the burned-in captions on `mini.jpg`.

Look at the picture AND read the words for every Short, then write one row. Describe only what is there. Do not guess how well a
video did and do not look for it: that's being tested separately. Never open any other folder or file in this project.

**SUBJECT** = the famous person the video is about (often Michael Jackson, sometimes someone else).

Use ONLY the listed values. If two fit, take the one covering more of the video.

| # | Column | Values |
|---|---|---|
| 1 | code | S.. |
| 2 | subject | name |
| 3 | first_face (on screen at 0.0 s) | SUBJECT · FAMILY (his/her child, parent, sibling, spouse, ex) · INSIDER (knew them or worked with them: doctor, friend, co-star, lawyer, actor who plays them) · INTERVIEWER · OUTSIDER (fan, streamer, commentator, stranger) · NONE |
| 4 | first_voice (who says the first words) | same values |
| 5 | first_words | the first 12 words, copied |
| 6 | first_line | QUESTION · CLAIM (flat statement of a fact, judgment or belief) · SCENE (starts telling a moment: time, place, what happened) · QUOTE |
| 7 | promise_3s (what the first 3 seconds make you expect) | HARM (someone gets hurt, dies, is wronged) · CONFLICT (accusation, insult, argument) · BOND (love between family or friends) · SECRET (something hidden or not known gets told) · ODD (a strange habit or surprising fact) · FAME (how big, talented or rich someone is) · UNCLEAR |
| 8 | clear_3s (could a stranger say WHO and WHAT it's about after 3 s?) | YES · PARTLY · NO |
| 9 | voices | number of different people heard talking, interviewers included |
| 10 | speakers | who they are, short, in order |
| 11 | sources | number of different recordings people are heard TALKING in (not silent cutaways) |
| 12 | link | SOLO (one person talks, with or without an interviewer) · ONEWAY (one speaker talks about another speaker, not the reverse) · TWOWAY (two speakers each talk about the other) · SAMETHING (several speakers on the same event or thing, not about each other) |
| 13 | eras | THEN (all talking is old footage) · NOW (all recent) · BOTH |
| 14 | story | BLAME (someone did wrong to the subject) · DEFENCE (corrects something people wrongly believe about the subject) · DEATH (how he died, last days, body) · LOSS (family or others living with the loss) · LOVE (warm family or friend bond) · HABIT (a private habit, rule or choice explained) · STRUGGLE (the subject's own pain, poverty, childhood) · FILM (an actor, a role, a movie) · FUN (funny or light) · FAME (size, talent, records) · OTHER |
| 15 | turn (the biggest change in what you believe) | REVERSE (what you were told or assumed turns out the opposite) · REASON (an odd fact gets its reason) · MOOD (the facts stay the same, the feeling changes) · ESCALATE (same direction, gets worse or bigger) · NONE |
| 16 | turn_s | the second the turn lands (number), or - |
| 17 | turn_voice | SUBJECT · FAMILY · INSIDER · INTERVIEWER · OUTSIDER · - |
| 18 | villain (a specific named or shown person or group who did wrong) | YES · NO |
| 19 | who_hurt | SUBJECT · FAMILY · OTHERS · NOBODY |
| 20 | last_line | the last sentence, copied (max 20 words) |
| 21 | last_voice | SUBJECT · FAMILY · INSIDER · INTERVIEWER · OUTSIDER |
| 22 | ending | NEWFACT (the last line tells something new) · VERDICT (judges or sums up) · FEELING (says what someone feels) · JOKE · TRAILS (just stops, nothing lands) |
| 23 | end_mood | WARM · SAD · ANGRY · FUNNY · NEUTRAL |
| 24 | tears (someone visibly crying, or the voice says they cried) | YES · NO |
| 25 | real_child (a real photo or clip of a child, the subject as a child included) | YES · NO |
| 26 | shots | number of picture changes you can count on mini.jpg (a new person, place, photo or clearly new framing; a blur or fade between two pictures counts once) |
| 27 | broll | share of frames that are NOT the face of whoever is talking: 0-10 · 10-30 · 30-50 · 50+ |
| 28 | newcomer (someone who only knows the subject is famous can follow it) | YES · NO |
| 29 | retell | one sentence, max 20 words, plain: what a viewer would tell a friend |

Write a TAB-separated file with this exact header row (the column names above, in this order), one line per code, no tabs or
line breaks inside a field, no quote marks around fields.
