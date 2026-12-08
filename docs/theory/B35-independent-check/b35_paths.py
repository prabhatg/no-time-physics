#!/usr/bin/env python3
"""Independent pathwise audit of B35 synthetic outcomes, conditional fringes and work."""
import argparse
import csv
import gzip
import json
import math
from pathlib import Path
import numpy as np


def flight(rng, replicas, sections, persistent):
    elapsed = np.zeros(replicas, dtype=int)
    angle = np.zeros((replicas, 2))
    for i in range(sections):
        if i == 0 or not persistent:
            mode = rng.random(replicas) >= .62
        toss = rng.random(replicas)
        wait = np.where(mode, np.where(toss < .4, 9,13), np.where(toss<.7,4,6))
        elapsed += wait
        angle[:,0] += wait*np.where(mode,.01,.02)
        angle[:,1] += wait*np.where(mode,.091,.06175)
    return elapsed, angle


def simulate(rng, replicas, sections, persistent, independent):
    contact, angle = flight(rng,replicas,sections,persistent)
    arm = flight(rng,replicas,sections,persistent)[0] if independent else contact
    alive = np.ones(replicas,bool)
    armed = np.zeros(replicas,bool)
    port = np.full(replicas,3)
    pointer = np.zeros(replicas,int)
    visits = np.zeros(replicas,int)
    outcome = np.full(replicas,3)  # pending, becomes timeout at the horizon.
    for t in range(1,81):
        old_port = port.copy()
        moved = alive & (contact<t)
        pick = rng.random(replicas)
        port[moved] = np.select([old_port==0,old_port==1,old_port==2],
                                [np.where(pick<.42,0,1),np.where(pick<.2,1,2),
                                 np.where(pick<.37,0,2)],default=3)[moved]
        port[alive & (contact==t)] = 0
        visits += (port==0) & (old_port!=0) & alive
        angle[:,0] += ((port==1)*.02+(port==2)*.009)*moved
        angle[:,1] += ((port==1)*.06175+(port==2)*.0455)*moved
        pick = rng.random(replicas)
        up = (12-pointer)/32
        down = np.where(pointer>0,(4+pointer)/32,0)
        pointer += (alive & armed & (pick<up)).astype(int)-(alive & armed & (pick>=up) & (pick<up+down))
        fired = alive & (pointer==4)
        capture = rng.random(replicas)<.7
        outcome[fired] = 2
        outcome[fired & capture & (port==0)] = 0
        outcome[fired & capture & (port==2)] = 1
        alive[fired]=False
        armed |= alive & (arm==t)
    h=outcome==0
    reads=outcome!=3
    reset=pointer+.25*armed
    cost=reset+.1*reads+.15*h+.32*(outcome==1)
    obs={k:outcome==i for i,k in enumerate(("home","bypass","blank","timeout"))}
    obs.update(missed_launch=(visits>0)&~h, missed_entries=visits-h,
               cycle_work=cost,reset_heat=reset)
    for lab,arg in zip(("A","B","exchange"),(angle[:,0],angle[:,1],angle[:,1]-angle[:,0])):
        obs[lab+"_x"]=np.cos(arg[h])
        obs[lab+"_y"]=np.sin(arg[h])
    return {k:(np.mean(x), np.std(x,ddof=1)/math.sqrt(len(x))) for k,x in obs.items()}


def run(experiment, draws, seed):
    design=json.loads((experiment/"plan.json").read_text())
    fixture=json.loads((experiment/"held.json").read_text())
    with gzip.open(experiment/"measurements.csv.gz","rt") as f:
        exact=list(csv.DictReader(f))
    rng=np.random.Generator(np.random.PCG64(seed))
    rows=[]
    for route,sections in design["blind_launch_commands"].items():
        for det in ("encounter","independent"):
            data=[r for r in exact if (r["route"],r["detector"])==(route,det)]
            if not data:
                continue
            sums={k:math.fsum(float(r[k]) for r in data) for k in list(data[0])[3:]}
            obs=simulate(rng,draws,sections,fixture[route]["join"]=="retain",det=="independent")
            for k,(value,se) in obs.items():
                if k=="cycle_work":
                    ref=.25*sums["arm"]+sums["read_work"]+sums["capture_work"]+sums["up"]-sums["down"]
                elif k=="reset_heat":
                    ref=sums["reset_latch"]+sums["reset_pointer"]
                elif k.endswith(("_x","_y")):
                    ref=sums[k+"_mass"]/sums["home"]
                else:
                    ref=sums[k]
                rows.append((route,det,k,draws,seed,ref,value,se,(value-ref)/se if se else 0.))
    return rows


if __name__=="__main__":
    import sys
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("experiment",type=Path)
    p.add_argument("--draws",type=int,default=131072)
    p.add_argument("--seed",type=int,default=3511301)
    args=p.parse_args()
    w=csv.writer(sys.stdout,lineterminator="\n")
    w.writerow(("route","detector","observable","launches","seed","exact","sample","one_se","deviation_in_se"))
    for row in run(args.experiment,args.draws,args.seed):
        w.writerow([f"{x:.10g}" if isinstance(x,(float,np.floating)) else x for x in row])
