import json, sys
sys.stdout.reconfigure(encoding='utf-8')
p = sys.argv[1]
for line in open(p, encoding='utf-8'):
    try: d = json.loads(line)
    except Exception: continue
    if d.get('type') != 'assistant': continue
    ts = d.get('timestamp', '')
    for c in d.get('message', {}).get('content', []) or []:
        if not isinstance(c, dict) or c.get('type') != 'tool_use': continue
        n = c['name']; i = c.get('input', {})
        if 'navigate' in n:
            print(ts, 'NAV', i.get('url', '')[:150])
        elif n == 'WebSearch':
            print(ts, 'WEB', i.get('query'))
        elif 'search_research_database' in n:
            print(ts, 'VELIO-GLOBAL', json.dumps({k: v for k, v in i.items()})[:160])
print('--- batch navigates')
for line in open(p, encoding='utf-8'):
    try: d = json.loads(line)
    except Exception: continue
    if d.get('type') != 'assistant': continue
    ts = d.get('timestamp', '')
    for c in d.get('message', {}).get('content', []) or []:
        if isinstance(c, dict) and c.get('type') == 'tool_use' and 'browser_batch' in c['name']:
            for a in c.get('input', {}).get('actions', []):
                if a.get('name') == 'navigate':
                    print(ts, 'BATCH-NAV', a.get('input', {}).get('url', '')[:150])
