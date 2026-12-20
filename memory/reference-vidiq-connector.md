---
name: reference-vidiq-connector
description: "vidIQ: a claude.ai connector on Affan's account (free plan, 170 credits/month, renews the 17th); short-form outliers ~5 credits, long-form ~7; the 18 Dec AW test found no winner/flop separation"
metadata:
  type: reference
---

- **Where:** the vidIQ connector (claude.ai, `mcp.vidiq.com`), added 18 Dec 2026 on Affan's account. Sessions started before it was
  added may not see its tools; a fresh session does. The vidIQ Chrome extension in the Claude in Chrome profile never showed scores.
- **Cost:** free plan, 170 credits a month (150 renewable + 20 add-on), renews on the 17th. `vidiq_outliers` cost about 5 credits a call on Shorts (18 Dec)
  and about 7 on long-form (19 Dec: five `contentType: long` calls took the balance from 65 to 30), `vidiq_balance` 0.
  This client sends numbers and lists as text, so leave out `limit` (validation fails); the call then runs with defaults. Check the cost on each tool's description before calling; get his OK before spending a large share.
- **Read-only for us:** it also has tools that post, upload, edit videos and reply to or remove comments. Never use those.
- **The AW test (18 Dec):** `research/aw-vidiq-test-2026-12-18/RESULT.md`. 10 biggest vs 10 worst AW Shorts: vidIQ's outliers didn't
  tell them apart (10/20 and 9/20). On a famous person it returns lane neighbours, not the same story. Not a pre-post filter for AW.
  Related: [[feedback-viral-pick-bar]], [[feedback-winner-500k]].
