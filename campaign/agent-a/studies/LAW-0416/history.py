"""Run with the checkout to rebuild audit.tsv. Standalone archive includes the output."""
import csv,hashlib,re
from collections import defaultdict
from pathlib import Path
items=defaultdict(list)
for r in csv.DictReader(open('../LAW-0406/claims.tsv'),delimiter='\t'):
    items[r['LAW']].append(' '.join(r.values()))
for s in open('../LAW-0406/follow.tsv'):
    items[s.split()[0]].append(s.strip())
for i in range(406,416):
    k='LAW-%04d'%i
    for name in ([k,k+'-bridge'] if i==415 else [k]):
        t=Path('../'+name+'/README.md').read_text()
        items[k].extend(t.splitlines())
assert sorted(items)==['LAW-%04d'%x for x in range(1,416)]
with open('audit.tsv','w') as f:
    print('LAW','entries_or_lines','term_hits','sha256',sep='\t',file=f)
    for key,rows in sorted(items.items()):
        s='\n'.join(rows)
        hits=[p for p in ['quark','Yukawa','CP','Nelson','spurion','record','clock','ruler','flavo','geometr','exchange','threshold','axion'] if p.lower() in s.lower()]
        print(key,len(rows),','.join(hits) or '-',hashlib.sha256(s.encode()).hexdigest(),sep='\t',file=f)
