"""Pastes the stats.py output (tables.md) into DEMAND.md between <!--T:prefix--> and <!--/T--> markers.
Re-runnable: run stats.py > tables.md, then this. Prefix = the start of a '## ' header in tables.md."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
tab = open(os.path.join(HERE, 'tables.md'), encoding='utf-8').read()
sec = {}
for block in re.split(r'^## ', tab, flags=re.M)[1:]:
    head, _, body = block.partition('\n')
    sec[head.strip()] = body.strip('\n')
p = os.path.join(HERE, 'DEMAND.md')
d = open(p, encoding='utf-8').read()
miss = []


def rep(m):
    key = m.group(1)
    hits = [h for h in sec if h.startswith(key)]
    if len(hits) != 1:
        miss.append((key, hits))
        return m.group(0)
    return f'<!--T:{key}-->\n{sec[hits[0]]}\n<!--/T-->'


d = re.sub(r'<!--T:(.*?)-->.*?<!--/T-->', rep, d, flags=re.S)
open(p, 'w', encoding='utf-8').write(d)
print('filled; missing/ambiguous:', miss)
