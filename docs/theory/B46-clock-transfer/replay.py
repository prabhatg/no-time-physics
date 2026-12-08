"""Transfer the B43 classical phase-mixture criterion to T135's two-qubit analyzer."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

def main(raw,out):
    grouped=defaultdict(dict)
    with raw.open() as f:
        for r in csv.DictReader(f):
            port,reading=r['reading'].split('_')
            grouped[r['world'],r['variant'],r['ring'],port][reading]=complex(float(r['real']),float(r['imag']))
    records=[]
    for (world,variant,ring,port),vals in sorted(grouped.items()):
        a,b,e=(vals[k] for k in ('A','B','exchange'))
        r=(a+e)/2
        marginal_margin=1-abs(a)**2-abs(b-a*a)
        midpoint_margin=1-abs(r)**2-abs(b-r*r)
        assert abs(a)<=1 and abs(r)<=1 and midpoint_margin>=0 and marginal_margin>=0
        error=abs(a-e)/2
        records.append(dict(world=world,material=variant,ring=ring,port=port,
                            marginal_disk_margin=marginal_margin,midpoint_disk_margin=midpoint_margin,
                            minimum_simultaneous_error=error,compatible_at_001=int(error<.01)))
    assert len(records)==24
    with out.open('w') as f:
        wr=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        wr.writeheader()
        wr.writerows({k:format(v,'.12g') if isinstance(v,float) else v for k,v in r.items()} for r in records)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.input,a.output)
