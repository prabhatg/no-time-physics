"""Regenerate audit.tsv from the parent checkout. The standalone replay consumes audit.tsv."""
from pathlib import Path
from collections import defaultdict
import csv,re,hashlib
items=defaultdict(list)
for r in csv.DictReader(open('../LAW-0406/claims.tsv'),delimiter='\t'):
    items[r['LAW']].append(' '.join(r.values()))
for s in open('../LAW-0406/follow.tsv'):
    items[s.split()[0]].append(s.strip())
for i in range(406,413):
    key=f'LAW-{i:04d}'
    items[key]=Path('../'+key+'/README.md').read_text().splitlines()[2:13]
    assert all(s.startswith('|') for s in items[key])
with open('audit.tsv','w') as f:
    print('LAW','entries','hits','digest16',sep='\t',file=f)
    for k,v in sorted(items.items()):
        s='\n'.join(v)
        hits=[a for a in ['emerg','clock','ruler','distance','count','brane','flavo','famil','metric','entangl','dilation','recoil','horizon'] if a in s.lower()]
        print(k,len(v),','.join(hits) or '-',hashlib.sha256(s.encode()).hexdigest()[:16],sep='\t',file=f)
