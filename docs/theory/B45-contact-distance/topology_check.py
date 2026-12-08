"""Compare apparatus contacts to the independent, archived G197 rod records."""
import csv
import sys
from device import specimen

with open(sys.argv[1]) as f:
    records=list(csv.DictReader(f))
for route in ('amber','violet'):
    for world,latch,kind in [('plain',0,'loop'),('braced',0,'loop'),('braced',1,'chord')]:
        target,edges,_=specimen(f'{route}_{kind}')
        predicted={tuple(sorted(e)) for e in edges}
        observed={(int(r['a']),int(r['b'])) for r in records if (r['route'],r['world'],int(r['latch']))==(route,world,latch)}
        assert predicted==observed,(route,world,latch)
        print(route,world,latch,len(edges),target)
