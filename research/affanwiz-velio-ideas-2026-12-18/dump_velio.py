"""Dump every Velio tool call + raw result from this session's transcript into raw/velio/.

Every number in IDEAS.md is copied from these files. Usage:
    python dump_velio.py <session.jsonl>
Writes raw/velio/NN-<tool>-<slug>.json, each {"tool", "input", "result"} with the result verbatim,
and raw/velio/INDEX.md (one line per call).
"""
import json, re, sys, pathlib

PREFIX = "mcp__78f49ecd-f3ce-4ecd-a97f-9ea8b3a8bb8d__"
src = pathlib.Path(sys.argv[1])
out = pathlib.Path(__file__).parent / "raw" / "velio"
out.mkdir(parents=True, exist_ok=True)

calls, results = {}, {}
order = []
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
                calls[c["id"]] = (c["name"][len(PREFIX):], c.get("input", {}))
                order.append(c["id"])
        elif c.get("type") == "tool_result" and c.get("tool_use_id") in calls:
            body = c.get("content")
            if isinstance(body, list):
                body = "".join(x.get("text", "") for x in body if isinstance(x, dict))
            results[c["tool_use_id"]] = body

index = ["# Raw Velio calls (dumped from the session transcript; results verbatim)", ""]
for n, cid in enumerate(order, 1):
    tool, inp = calls[cid]
    body = results.get(cid)
    try:
        parsed = json.loads(body) if body else None
    except Exception:
        parsed = body
    slug = "-".join(str(v) for k, v in sorted(inp.items()) if k in ("includedKeywords", "includedConcepts", "youtubeUrlOrVideoId", "searchPriority", "publishedWithinDays", "page"))
    slug = re.sub(r"[^A-Za-z0-9]+", "_", slug)[:80].strip("_") or "call"
    name = f"{n:02d}-{tool}-{slug}.json"
    (out / name).write_text(json.dumps({"tool": tool, "input": inp, "result": parsed}, indent=1, ensure_ascii=False), encoding="utf-8")
    cnt = len(parsed.get("results", [])) if isinstance(parsed, dict) and "results" in parsed else "-"
    index.append(f"- `{name}`: {tool} {json.dumps(inp, ensure_ascii=False)} -> {cnt} results")
(out / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
print(f"{len(order)} calls dumped to {out}")
