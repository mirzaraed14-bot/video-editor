---
name: reference-gmail-connector-wraps-links
description: "Links typed into a Gmail-connector draft body get saved as unsigned google.com/url redirects (Google's \"Redirect Notice\"); retyping the link in Gmail web saves it clean"
metadata:
  node_type: memory
  type: reference
  originSessionId: 4f6ff510-e01c-4ae4-a5c4-8388b194173e
  modified: 2026-12-08T23:46:00.000Z
---

**What I found on 2026-12-08** (Affan clicked an S7 review link and called the Redirect Notice "shady"):
- **Bodies written through the connector get wrapped.** When a body went in through the Gmail connector's create_draft / update_draft, every URL in it was saved as `https://www.google.com/url?q=<url>&source=gmail&ust=...&sa=E`.
  - This held for plain-text bodies, HTML bodies, and even links written without `https://`.
  - The wrapped URL has no `usg` signature, so anyone who clicks it gets Google's "Redirect Notice" page first.
- **Retyping in Gmail web fixes it.** On the 5 S7 drafts of 12-08, I deleted the link in the Gmail web composer and typed the bare URL again. On save, it was stored as a clean `<a href="https://drive.google.com/...">`, checked with get_draft FULL_CONTENT.
- **Quoted links can carry the problem forward.** A message that quotes earlier text which went through the connector body path carries the wrapped link along: the F5 bumps to Matt (Barbell Logic) and Gianni (The Crew Has It) did this on 12-08.
  - The F6 drafts to Dan Le Batard and Good Night (created 12-08 12:55) quote their 12-07 S7 emails with CLEAN hrefs. So a wrapped link in a quote only comes from a body that went through the connector.

**Not verified yet:**
- Whether the connector's send_message re-wraps a clean draft when it sends. Test it on the first send: read the sent message back as RAW, and only then send the rest.
- How the 12-07 Bread Basket S7 was sent.

**How to apply:**
- Before any draft with a link that matters goes out, read it back with get_draft FULL_CONTENT and look for `google.com/url`.
- To fix a wrapped link: retype it in the Gmail web composer (in the built-in browser pane, signed in as affan@abundanceditingschool.com), or Affan sends from there.
- Plain-text bumps with no links are unaffected.

Record: onyx-sweeps/send/S7-DRAFTS-2026-12-08.md. Related: [[project-onyx-sample-shorts]], [[feedback-onyx-s7-review-first]].
