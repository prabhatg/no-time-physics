"""Generate blind endpoint meters and, in a later stage, independent target readings."""
import csv
import itertools
import math
import random
from pathlib import Path

def emit(path, columns, rows):
    with open(path,'w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(columns)
        for row in rows:writer.writerow([format(x,'.12g') if isinstance(x,float) else x for x in row])

def cases():
    trials=list(itertools.product((.055,.147,.36),(.4,1.2),(1.6,2.6),(.223,.937,1.721,3.193,4.631,7.353,9.421,11.803)))
    random.Random(67001).shuffle(trials)
    for i,row in enumerate(trials):yield f'R{i:03}',*row

def bucket(value,scale):
    # Exact lattice points belong to the higher bin. Compensate round-off.
    return math.floor(value*scale+1e-9)

def collect():
    pilots=[]
    for duration in (.25,.5,1.):
        pilots.append((duration,1.31*duration,.04*duration))
    emit('reference-pilot.csv',['primary_cycles','backup_cycles','battery_debit'],pilots)
    output=[]
    for id,bank,k,gap,dwell in cases():
        remaining=bank;turns=0.; displacement=1.
        for _ in range(320):
            dt=dwell/320
            active=min(dt,remaining/.04)
            turns+=1.31*active
            remaining=max(0.,remaining-.04*active)
            displacement*=math.exp(-k*dt)
        output.append((id,bank,k,gap,bucket(remaining,250),bucket(turns%1,128)%128,bucket(displacement,256)))
    emit('blind-meters.csv',['id','initial_bank','spring_rate','mount_gap','charge_bin','phase_bin','spring_bin'],output)

def reveal(steps):
    results={}
    for id,bank,k,gap,dwell in cases():
        x=1.; rotor=0.; doublet=0.; fringe=1+0j; bankleft=bank; heat=0.
        dt=dwell/steps
        for _ in range(steps):
            xnew=x*math.exp(-k*dt)
            load=1-(x+xnew)/2
            r=(.73+.22*load)*dt
            d=(.51-.16*load)*dt
            phi=r-d+.35*dt
            rotor+=r;doublet+=d
            fringe*=complex(math.cos(phi),math.sin(phi))
            delta=min(bankleft,.04*dt);bankleft-=delta
            heat+=delta+(x-xnew)*(x+xnew)
            x=xnew
        results[id]=dict(rotor=rotor,doublet=doublet,real=fringe.real,imag=fringe.imag,
                         length=gap+x,heat=heat,backup_work=bank-bankleft)
    return results
