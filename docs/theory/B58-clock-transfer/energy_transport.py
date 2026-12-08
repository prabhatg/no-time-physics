"""Exploratory sensitivity to which part of the measured tooth energy crosses the probe radius."""
import csv
from collections import defaultdict
from forecast import predict
from transfer import histories,write
ledger=defaultdict(lambda:[0.,0.,0.])
with open('source-ledger.csv') as f:
    for row in csv.DictReader(f):
        sums=ledger[row['world'],row['route']]
        for i,k in enumerate(('spring','retained','spill')):
            sums[i]+=float(row[k])
outputs=[]
for (world,route),paths in sorted(histories('source-profile.csv','local_elapsed').items()):
    gross,stored,spill=ledger[world,route]
    spent=sum(w*sum(n for _,n in train) for w,train in paths)
    assert abs(spent-gross)<1.e-8 and abs(gross-stored-spill)<1.e-8
    for mode,frac in (('both_exported',1.),('stored_only',stored/gross),('spill_only',spill/gross),('neither_crosses',0.)):
        clock,phase,z=predict(paths,frac*.00572,.5)
        outputs.append(dict(world=world,route=route,transport=mode,gross=gross,retained=stored,spill=spill,exported_fraction=frac,clock=clock,phase=phase,real=z.real,imag=z.imag,visibility=abs(z)))
write('transport-sensitivity.csv',outputs)
