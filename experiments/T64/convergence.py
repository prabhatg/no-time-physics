"""Evaluate the physical criterion from the frozen protocol independently of numerical replay."""
import csv,sys
from pathlib import Path
from common import write_rows
with Path(__file__).with_name('observations.csv').open() as f: readings=list(csv.DictReader(f))
rows=[]
for speed in [.4,.6]:
    for turn in ['sudden','steered']:
        data=sorted((int(r['f']),float(r['measured'])) for r in readings if float(r['v'])==speed and r['turn']==turn)
        assert [f for f,_ in data]==[1,2,4,8]
        values=[y for _,y in data];decreases=all(a>b for a,b in zip(values,values[1:]))
        rows.append(dict(speed=speed,turn=turn,**{'error_f'+str(f):y for f,y in data},strictly_decreases=decreases,below_threshold=values[-1]<.01,physical_pass=decreases and values[-1]<.01))
write_rows(sys.argv[1],rows)
