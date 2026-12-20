"""Dump every vidIQ tool call + raw result from this session's transcript into raw/vidiq19/.

Same idea as dump_velio.py: every vidIQ number in IDEAS.md is copied from these files. Usage:
    python -I dump_vidiq.py <session.jsonl>
Writes raw/vidiq19/NN-<tool>-<slug>.json, each {"tool", "input", "result"} with the result verbatim
(vidIQ answers in markdown text), and raw/vidiq19/INDEX.md.
"""
import json, re, sys, pathlib

PREFIX = "mcp__712cbd21-e907-4fdf-b3e6-85a39aeeb9ce__"
src = pathlib.Path(sys.argv[1])
out = pathlib.Path(__file__).parent / "raw" / "vidiq19"
out.mkdir(parents=True, exist_ok=True)

calls, results, order = {}, {}, []
for line in src.read_text(encoding="utf-8").splitlines():
    try:
        rec = json.loads(line)
    except Exception:
        continue
    msg = rec.get("message") or {}
    content = msg.get("content")
    if not isinstance(content, list):
        continue
    for c in content:
        if c.get("type") == "tool_use" and str(c.get("name", "")).startswith(PREFIX):
            if c["id"] not in calls:
                calls[c["id"]] = (c["name"][len(PREFIX):], c.get("input", {}), rec.get("timestamp"))
                order.append(c["id"])
        elif c.get("type") == "tool_result" and c.get("tool_use_id") in calls:
            body = c.get("content")
            if isinstance(body, list):
                body = "".join(x.get("text", "") for x in body if isinstance(x, dict))
            results[c["tool_use_id"]] = body

index = ["# Raw vidIQ calls (dumped from the session transcript; results verbatim)", ""]
for n, cid in enumerate(order, 1):
    tool, inp, ts = calls[cid]
    body = results.get(cid)
    slug = re.sub(r"[^A-Za-z0-9]+", "_", str(inp.get("keyword", "call")))[:60].strip("_") or "call"
    name = f"{n:02d}-{tool}-{slug}.json"
    (out / name).write_text(json.dumps({"tool": tool, "input": inp, "timestamp_utc": ts, "result": body}, indent=1, ensure_ascii=False), encoding="utf-8")
    head = (body or "").splitlines()[0][:120] if body else "-"
    index.append(f"- `{name}` ({ts}): {tool} {json.dumps(inp, ensure_ascii=False)} -> {head}")
(out / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
print(f"{len(order)} calls dumped to {out}")
