"""Copy every raw Velio tool call (input + result, untouched) out of this session's transcript into raw/velio/.

Usage: python -I extract_velio.py <session.jsonl> <out_dir>
Each call becomes NNN-<tool>.json = {"tool", "input", "result"}; result is the JSON the tool returned, parsed when it parses.
Re-running overwrites with the same numbering (calls are numbered in transcript order)."""
import json, os, sys

PREFIX = "mcp__78f49ecd-f3ce-4ecd-a97f-9ea8b3a8bb8d__"
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
uses, results, order = {}, {}, []
with open(src, encoding="utf-8") as f:
    for line in f:
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        msg = rec.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for c in content:
            if not isinstance(c, dict):
                continue
            if c.get("type") == "tool_use" and str(c.get("name", "")).startswith(PREFIX):
                if c["id"] not in uses:
                    order.append(c["id"])
                uses[c["id"]] = (c["name"][len(PREFIX):], c.get("input"))
            elif c.get("type") == "tool_result" and c.get("tool_use_id") in uses:
                body = c.get("content")
                if isinstance(body, list):
                    body = "".join(x.get("text", "") for x in body if isinstance(x, dict))
                results[c["tool_use_id"]] = body
n = 0
for i, uid in enumerate(order, 1):
    name, inp = uses[uid]
    body = results.get(uid)
    try:
        parsed = json.loads(body) if isinstance(body, str) else body
    except ValueError:
        parsed = body
    with open(os.path.join(out, "%03d-%s.json" % (i, name)), "w", encoding="utf-8") as f:
        json.dump({"tool": name, "input": inp, "result": parsed}, f, ensure_ascii=False, indent=1)
    n += 1
print("wrote %d Velio calls to %s" % (n, out))
