import csv
import math
from pathlib import Path
from collections import defaultdict

T, R, A, M, K, LAG=32.,24.,12.,0.145,256.,12.

def write(name, rows):
    with Path(name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.13g') if isinstance(v,float) else v for k,v in row.items()})

def histories(filename, time_field):
    groups=defaultdict(list)
    for row in csv.DictReader(open(filename)):
        groups[row['world'],row['route'],row['seed']].append(row)
    result=defaultdict(list)
    for (world,route,seed),rows in groups.items():
        rows.sort(key=lambda x:int(x['grant']))
        assert len(rows)==8 and len({r['grant'] for r in rows})==8
        times=[float(r[time_field]) for r in rows]
        assert all(b>=a for a,b in zip(times,times[1:]))
        mass=[float(r['mass_at_grant']) for r in rows]+[0.]
        pulses=[]
        for j,r in enumerate(rows):
            t=times[j]+LAG
            n=int(float(r['quanta']))
            assert n>=0 and mass[j]-mass[j+1]>=-1.e-10
            if n>0:
                pulses.append((t,n))
            result[world,route].append((mass[j]-mass[j+1],tuple(pulses)))
    for paths in result.values():
        assert abs(sum(w for w,_ in paths)-1)<1.e-7
    return result

def acceleration_jumps(pulses,gain,fraction):
    q=0.
    for t,n in pulses:
        dm=n*gain*(math.sqrt(1-2*M/A)+(2*q+n)*gain/(2*A))
        q+=n
        if t<2*T:
            yield t,(1-fraction)*dm/R**2

def response(x):
    if x<1:return 1-x*x/2
    return (2-x)**2/2
