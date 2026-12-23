---
name: feedback-never-overwrite-exports
description: "Never overwrite a file already in X:\\Claude Projects\\Exports\\ (cp -f / same name); any change, even one frame, gets the next version number"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7411bb5f-a945-410e-b1db-004269725dce
  modified: 2026-12-22T07:06:24.660Z
---

Never overwrite a file that is already in Exports. Any change, even one frame, ships under the next number.

**Why:** 22 Dec, Cruise Short: the hub had already gate-checked and sent the first v6 to Affan; my re-export at 12:03 replaced it under the same name (`cp -f`), so two different v6 files existed and the hub had to rename mine to v7.

**How to apply:** before copying to Exports, check the name is free (`cp -n` and look at the result; never `cp -f`). If a rebuild changes a delivered file, bump the number first. Related: [[feedback-check-live-before-rebuild]].
