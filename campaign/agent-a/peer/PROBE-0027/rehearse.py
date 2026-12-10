"""Replay the 14 published design worlds only. Takes no hidden record or seed."""
import sys,csv,json
from pathlib import Path
from crosscheck import count_only,energy_only
from compare import compare
inputs,worlds=map(Path,sys.argv[1:])
examples=sorted(worlds.glob('R[0-9][0-9]-*'))
assert len(examples)==14
for i,p in enumerate(examples):
    d=inputs/p.name/'public'
    out=compare(json.loads((p/'energy.json').read_bytes()),json.loads((p/'count.json').read_bytes()),
                energy_only(d/'ladder.csv.gz'),count_only(d/'trips.csv',d/'survey.csv.gz'))
    if not i:
        w=csv.DictWriter(sys.stdout,fieldnames=['example',*out],lineterminator='\n')
        w.writeheader()
    w.writerow(dict(example=p.name,**out))
