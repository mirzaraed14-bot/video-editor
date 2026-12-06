---
name: feedback-use-fable-allowance
description: "Affan 2026-10-21: NO Fable agents; agents run on Opus only when the task needs it, Sonnet/Haiku otherwise; check with the advisor which model a task needs. 2026-11-10: Fable 5.2 IS the advisor and that's wanted; hubs stay Opus, edit sub-sessions default to Sonnet once the BRIEF locks the creative calls. 2026-11-17: RESEARCH sessions = Opus main + Fable advisor + Sonnet agents (Fable boss, Opus manager, Sonnet employee)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ba0c4372-a56a-4e31-9e42-90041477178f
  modified: 2026-12-05T10:33:04.211Z
---

**Rule (Affan, 2026-10-21, MJ siblings short):** "don't use agents of fable, use opus only, and use advisor as well to see if a
task actually requires opus, don't just use opus for everything" + "you can use agents but of opus and other models".
This REPLACES the 2026-10-14 note that said to delegate to Fable's separate weekly pool.

**Why:** his call on the usage pools (the Fable pool is no longer to be spent on agents).

**How to apply:** before launching any subagent, ask the advisor (or decide explicitly) which model the task needs and pass
`model` explicitly: `opus` only for judgment-heavy work (creative choices, adjudicating evidence), `sonnet` for mechanical
work against stated criteria (running a template's scripts, scanning sheets against rules), `haiku` for pure command runs.
Small leftovers stay in the main session (an agent's startup can cost more than the work). Gate agent output at judgment
points (e.g. captions: the agent writes captions.txt + the mishear table, the main session reviews, then renders).
Related: [[feedback-usage-budget]].

- **2026-11-02, said again (Onyx batch 6, after 23 % of the week went on day one):** "use Opus where is needed… you don't have to use
  opus for everything… otherwise use sonnet". The batch-6 builders all ran on Opus, which was the mistake. **Builders default to SONNET**
  (cutting, kit scripts, renders, placing, QA against the brief); Opus only for the judgment pieces: the sequencing/teardown of a sample,
  creative calls a reviewer can't settle, adjudicating conflicting evidence. Where a Sonnet builder is unsure, it hands the question
  back to main, and main uses the **advisor** rather than spawning an Opus agent.
- **2026-11-10: Fable 5.2 is the advisor now, and that's wanted.** Affan: "I really want to use fable 5.2 as advisor for basically
  everything." `advisorModel` in ~/.claude/settings.json is `fable` (it was `opus` until 11-10, so all advice before that date came
  from Opus). Keep calling the advisor as usual; the NO-Fable rule above is about agents, not the advisor. A session that existed
  before 11-10 keeps its Opus advisor until he runs `/advisor fable` and then `/compact`. Fable usage also counts toward the
  all-models weekly limit (Anthropic help article; the Fable meter is only a cap on the Fable share), so the no-Fable-agents rule
  still matters. Related: [[feedback-usage-budget]].
- **2026-11-10: the roles (Affan).** "Fable is the head, opus is gonna be used where it's needed according to Fable, sonnet …
  according to Fable as well." Fable = the advisor in every session, consulted at each decision point, including which model a job
  needs. Opus = judgment, where the advisor says it's needed. Sonnet = the head of execution. In practice:
  - The main hub sessions (one per channel) stay on Opus: they talk with Affan, make the creative calls (sequencing, picks) and
    write the BRIEF.
  - A sub-session started for an edit gets its `model` passed explicitly. **Sonnet by default** once the creative calls are locked
    in its BRIEF (sequencing OK'd); Opus only when the job itself still needs creative judgment (a new format, picks, sequencing not
    yet approved). Ask the advisor before starting it, and name the model and the reason in the hand-off.
  - Agents inside any session follow the rules above: Sonnet builders, Haiku for pure command runs, Opus only for judgment.
  - **Reviewers never go below Sonnet** (Affan 2026-11-10, "keep Sonnet"): a Sonnet edit session's rough-cut second pass and
    edit-review reviewers/skeptics stay on Sonnet, not Haiku. Written into CLAUDE.md step 2 and edit-review § Token efficiency.
  - Found 11-10: most edit sub-sessions had been started on Opus (AW Shorts, English, Onyx samples); only the Scott Clary hub was
    starting Sonnet ones.
- **A session cannot see its own advisor model, so never guess it** (Affan 2026-11-10, "bruv wtf" after the AW hub said its advisor
  "may still be Opus" when it was on Fable). Two signals don't count as proof: the "keeps Opus 5.5" line `/advisor` prints, which
  is stale, and the Fable usage meter. That meter read 0 % on 11-10 after ~8 Fable advisor calls, because it doesn't move for
  advisor use or rounds it away. The proof is the transcript: open the `.jsonl` in `~/.claude/projects/<project folder>/` that
  contains Affan's latest message and read the last `"advisorModel":"…"` on an assistant entry (`claude-fable-5-2` = Fable). When
  asked, check that and answer in one line. If you can't check, say "it's set to Fable" and move on; don't send him to `/compact`.
- **2026-11-12, checked, not assumed:** the AffanWiz C1454 sub-session (`ba0c4372…`, started 11-09) still read `"advisorModel":"claude-opus-5-5"`
  on every entry, so the AffanWiz idea research he asked to run "with the Fable advisor" was advised by Opus 5.5 (agents on Sonnet). He was told.
  A session started before 11-10 must be checked before saying "Fable" about its advice.
- **2026-11-15, relayed by the Main Brain hub "for the user":** hubs are back on Opus at xhigh effort, and EVERY sub-session a hub
  starts now runs on Sonnet at xhigh: pass `model: claude-sonnet-5-5` and `effort: xhigh` on every `start_session`, research
  sessions included. This replaces the "Opus when the job still needs creative judgment" exception above for sub-sessions; that
  judgment stays in the hub. The hub moved the existing sub-sessions to Sonnet xhigh itself.
  - **Checked by the AW hub (15 Nov ~17:50 PKT) in the Main Brain transcript.** His words: "inform all sessions and switch back to
    opus extra and editor sub sessions will now run on sonnet as well". "Extra" is for the Editors; xhigh on the sub-sessions is the
    Main Brain's reading, since his words name no effort for them. Checked live: aw-dr-ig-mj and aw-dr-hp-cast read claude-sonnet-5-5
    / xhigh, and the AW hub reads claude-opus-5-5 / xhigh.
- **2026-11-17, his words to the AW hub (supersedes the 11-15 "every sub-session on Sonnet" line FOR RESEARCH SESSIONS):** "For each
  session the main model will be Opus fable will be run as advisor and Sonnet will just be doing the actual execution so Fable is the
  boss Opus is the manager and Sonnet is the actual employee that's going to be the framework". Said for the two AW research sessions
  (MJ + IShowSpeed) he asked for that day.
  - **How to apply:** a research sub-session starts with `model: claude-opus-5-5` (effort xhigh); its advisor is Fable (check
    `advisorModel` in its .jsonl, never assume); every agent it spawns for execution (downloads, transcripts, page scans, frame
    sheets) passes `model: sonnet`; still no Fable agents. Build sessions keep the 11-15 Sonnet default unless he says otherwise
    (he set the 16 Nov overnight builds to Opus + Fable himself).
- **2026-11-19 (GTA 29 Bigfoot edit session, mid-run): "use sonnet as execution model opus as manager and fable as boss advisor"**
  — the same three roles now stated for an EDIT session too: the Opus session manages (plans, judges, adjudicates), every
  executor/reviewer agent passes `model: sonnet` (effort xhigh), and the Fable advisor is consulted before the approach and
  before done. No Fable agents.
- **2026-11-25, GTA 41 take-2 review (his words, an explicit exception): "use Fable to really dial in the foundation of this editing
  style ... pass it down to Opus and then Sonnet for the actual execution because Fable is going to be the one that will deploy agents
  and actually understand humorous funny editing".** → For a STYLE FOUNDATION study (the creative "why it's funny" layer) and the
  beat plan that comes out of it, a Fable AGENT is allowed and wanted (Agent tool `model: fable`); Opus manages and turns it into
  a build plan; Sonnet agents execute. The no-Fable-agents rule still holds for everything else (builders, scans, reviewers).
- **2026-11-26, GTA 41 full build, at $270 = 12 % (his words): "yo relax on the usage brh" + "use sonnet for executions".**
  - He then said the Fable advisor calls are fine ("only like 2.5 %"; measured $51 ≈ 2.3 %). So keep advisor calls, at most ~2 per builder.
    The usage to cut is the volume of builder rounds and the manager's own mechanical work.
  - **How to apply (lean mode):**
    - Fewer builder rounds: no rebuilds for taste, short hand-backs.
    - No extra Opus cold-check agent.
    - The Opus manager does no mechanical work itself (frame grabs, PSNR, composites, sheet scans). A Sonnet agent does it and flags; the manager views only the flagged items and decides.
    - Builders are resumed only when needed, with short hand-backs.

- **2026-12-05, AW hub, an explicit exception in his words: "launch a new research session on Fable"** (the AW competitor theory
  book: why we don't hit 1M every time). → When he asks for a Fable SESSION by name, give him one. `start_session` cannot start above
  the hub's own model, so start it with a one-line "ready" first turn, switch it with `set_session_model` to `claude-fable-5-2`, then
  send "go". Its agents stay Sonnet; no Fable agents. Without his explicit ask, research stays Opus + Fable advisor (below).

**Standing from Mon 30 Nov 2026 (Main Brain's WEEK-PLAN.md, relaying Affan):** RESEARCH sessions run on Opus with the Fable advisor. EDITING runs in a NEW Sonnet session, started only when Affan gives the edit prompt, never by a research session moving on to build. The 27 Nov "all Sonnet until the reset" plan ended at the 30 Nov 07:00 reset.
