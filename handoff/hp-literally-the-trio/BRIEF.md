# BRIEF: "They're Literally Harry, Ron, Hermione 🥹", the FULL EDIT (Affan's Tella walkthrough, 18 Dec 2026)

## ▶ STATUS: resume here (18 Dec ~07:15 PKT): full edit v2 built, checked, placed; see RUN.md
(was ~03:00 PKT:)
Notes resolved and written (this file). Building the code .mov (house kit) in this folder. No Premiere write yet: at the 02:08 read his
active sequence was our raw cut, so writes are barred while he sits there. Finish master + phone copy first; place only if `--check`
shows him elsewhere, else report "not placed".

**Cost quote:** a code-built AW full edit runs about 4-6 % of the week's limit (memory reference-usage-costs).

## 1. The walkthrough (ingested)
- Tella `affans-video-c1aif1fo`, 132.9 s, 1080p30, pulled with curl + ffmpeg `-c copy` (page never opened in a browser, nothing played):
  `tella/guide.mp4`. Hub-relayed words verified in the hub transcript e829b318 (origin human, 2026-12-17T21:06:00Z).
- Transcript: our large-v3 (`asr/guide.txt`, `asr/guide.words.json`). Frames: `proof/tella/`.
- His message also set the standing rule: base style **plus a creative layer** on every AW full edit.

## 2. His notes, resolved (Tella s → live timeline s)
| Tella s | He said | Timeline | Resolved |
|---|---|---|---|
| 23-43 | "Instead of this overlay we need something else from the show, on which we can see Dom clearly as Harry Potter, like an actual scene ... trailers ... very low light, the color grading won't sit right ... a good, well-lit shot" | 9.917-12.567 (his two V2 clips, split at 10.967) | Two HBO final-trailer shots over the same two slots: **H1** 9.917-10.967 = trailer 8.45-9.50 (train, Harry looking up, lit), **H2** 10.967-12.567 = trailer 113.25-114.85 (close by the bright window). |
| 45-55 | "letterbox format on this. But not so zoomed out ... zoomed in" | same | AW letterbox (README § 4 band 440-1484 + glow bars, Giraffe v4 twin-fill ruling), crop zoomed tight on the face, HBO Max bug outside the crop AND the blurred fill. |
| 60-68 | "because it's like quick cuts, we're going to extend this out because it's the same thing" | ~13.3-14.6 | **He did it himself on the call** (timeline sampled every 0.5 s, `proof/tella/extend.png`: a thin clip goes at 64.5 s, the gap closes by 67 s). Our readback (02:08) already has it: V1 stays exactly as he cut it (13.333-13.717 keeps the wide over A1's first words). |
| 72-83 | "She's a little bit above. Pull her face down ... lips close to the captions, not scarily close" | 13.333-15.967 (Arabella wide, V1 9-12) | Re-frame those four clips so her lips sit ~y900 (captions y940-1130). Picture only. |
| 90-99 | "when she actually quotes herself, we're going to zero saturation it, all grey" | ~20.6-23.2 | Saturation 0 from "oh" (20.62) to the end of "tomorrow" (23.20). |
| 102-112 | "use Arabella actually as Hermione, a super clear shot of her as Hermione" | 23.200-25.233 (his V2 slot) | **H3a** 23.200-24.633 = trailer 110.12-111.55 (headband + uniform, mouth closed), **H3b** 24.633-25.233 = trailer 132.65-133.25 (bright, smiling on "got the part"). Same letterbox treatment. Mouth closed in both, so no lips moving under Arabella's words. |
| 118-122 | "Here put the captions as crowd laughs" (playhead 29.72) | 29.75-30.35 | Caption `*crowd laughs*` (laugh measured: loud non-word 29.75-30.35, `fe/laugh.py`). |
| 131 | "Start the build" | | Full-edit go: head tracking allowed now. |

No Ron slot was marked, so none is added.

## 3. His live cut (the base): 36.067 s = 2164 frames at 60 fps
Readback `fe/live/readback_live.tsv` (V1 25, V2 3, A1 29 clips), framed stills `proof/live_cut_sheet.jpg`, audio rebuilt exactly
`fe/live/live_a1.wav`, words `fe/live/live_a1.words.json`. Row 1 of the raw cut (the snitch story) is GONE from his cut, so the 12.98 s
ear check is moot. No snitch photo anywhere; only the three cast children appear. Source share: Fallon ~75.6 %, Hugo ~24.4 %.

## 4. Text sequence (captions use the brief's words, not the ASR's)
| Timeline | Who | Words |
|---|---|---|
| 0.09-2.85 | Fallon (italic) | Now you are Harry Potter. That's got to feel cool. |
| 3.05-3.71 | Dom | Yeah it's weird man |
| 3.79-5.33 | Hugo (italic) | Who told you you're going to be Harry Potter? |
| 5.41-12.47 | Dom | I was with my dad and the casting directors Lucy and Emily they came to our hotel and they told us and I was just a bit shocked I didn't really know what to do |
| 12.59-13.61 | Fallon (italic) | Where were you when you found out? |
| 13.73-25.16 | Arabella | My mum and I were put up in a hotel and we thought we had an audition the next day and the casting directors came over and they sort of sat us down and I was like oh can we hurry up? I really want to get a good night's sleep before the audition tomorrow and little did I know that they were going to tell me that I actually got the part |
| 25.34-27.34 | Alastair | I started reading the books when I got cast |
| 27.38-29.02 | Fallon (italic) / Alastair | You started? / Yeah |
| 29.38-29.72 | Fallon (italic) | Did you finish? (published caption; ASR hears "Did you?" under the laugh) + `*crowd laughs*` |
| 30.41-32.60 | Alastair | I'm not great at finishing books you see |
| 32.66-34.33 | Fallon (italic) | You're Ron! You're in the books! (ASR heard "You're wrong": EAR CHECK) |
| 34.47-36.05 | Alastair | No I got halfway through book three |

## 5. The layers
- **Base (house kit, fork of `projects/mj-giraffe-money` v5 engine):** Topaz, head lock, one push-in per shot change, AE grade,
  letterbox glow bars, CapCut caption pass, CTA, SFX. No music bed. Gate: the four tables + `-count_packets` = 2164.
- **Labels (low, top ~y1260-1280, after 3 s):** DOMINIC McLAUGHLIN / HBO'S NEW HARRY 5.5-8.3 · ARABELLA STANTON / HBO'S NEW
  HERMIONE 12.7-15.4 · ALASTAIR STOUT / HBO'S NEW RON 25.35-27.5.
- **CTA pills (README § 12):** 15.6-18.4 and 27.5-30.3.
- **Creative layer, approved moves only (hub gate item 5):** E05 eye-line match cut from the kid into the character at 9.917 and 23.2 ·
  E17 light leak back to the studio at 12.567 and 25.233 · Hidden Answer pill 30.45-36.0: header "HOW FAR DID RON GET?", mosaic
  answer "BOOK 3" clearing on "book three" (34.47) · house transitions + SFX on the other shot changes. Memory Lens is out
  (7 Dec, "cheap AF"); no Colour Isolate (his grey-out is the whole frame).

## 6. Catalog pass (CATALOG.md read; all 140 stills viewed as 4 sheets, `proof/catalog/`)
- **Fit:** FX-37 Ghost Dissolve / match cut (kid → character, done here with the approved E05), FX-13 Depth-Sandwich Type (HARRY /
  HERMIONE / RON behind each kid: NOT built, unapproved move; offer a test clip), FX-23 Pointer Tag (our low labels do the job),
  FX-39 Source Handle Tag (not added: his labels rule, the trailer is HBO's own).
- **Not used yet on AW Shorts:** FX-13, FX-43 Tape Morph. **The last full edit leaned on:** generated giraffe plates, laugh captions,
  cyan/green swishes.
- **Better than the last (Giraffe):** each studio kid cuts straight into the finished character on a matched eye line, a real
  4K HBO source instead of generated plates, a grey-out on her self-quote and a hidden-answer hook that pays off on the last line.

## 7. Open flags for the report
Ear check "You're Ron!" (32.66) · 4-frame lip-sync shift on both mezzanines (eye check) · shared uv cache broken on this PC ("too many
temporary files"), run scripts set their own `UV_CACHE_DIR` · one new idea for later: character-name lettering (test clip on request).
