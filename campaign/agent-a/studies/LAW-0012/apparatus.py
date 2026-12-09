"""A finite jump-chain apparatus. Active clocks and transport compete one label at a time."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())
R=json.loads((BASE/"routes.json").read_text())


def scenario(c,rng):
    n=D["issues_per_case"]
    ks=np.array(R["stage_counts"],dtype=np.int16)
    if c["route"]=="fixed3":
        ks,prob=np.array([3],dtype=np.int16),np.ones(1)
    else:
        prob=np.array([float(Fraction(x)) for x in R[c["route"]+"_fraction"]])
    issued=rng.choice(ks,size=n,p=prob)
    pending=issued.copy()
    phase=np.zeros(n,dtype=np.int8)
    alive=np.ones(n,dtype=bool)
    active=np.arange(n)
    pos,neg,click=0,0,0
    rates=D["central_ratios"]
    common=c["common_factor"]
    advance=rates["advance"]*common
    f=rates["clockwise"]*common*c["rotor_factor"]
    b=rates["anticlockwise"]*common*c["rotor_factor"]
    d=rates["decay"]*common*c["decay_factor"]
    while len(active):
        # A locally normalized discrete race, including the decay option only for a live cell.
        u=rng.random(len(active))*(advance+f+b+d*alive[active])
        adv=u<advance
        cw=(u>=advance)&(u<advance+f)
        ccw=(u>=advance+f)&(u<advance+f+b)
        death=u>=advance+f+b
        pending[active[adv]]-=1
        phase[active[cw]]=(phase[active[cw]]+1)%4
        phase[active[ccw]]=(phase[active[ccw]]-1)%4
        alive[active[death]]=False
        pos+=int(cw.sum())
        neg+=int(ccw.sum())
        click+=int(death.sum())
        active=active[pending[active]>0]
    counts=np.zeros((4,2),dtype=np.int64)
    np.add.at(counts,(phase,alive.astype(int)),1)
    # Independent real-state kernel, computed by summing all transient loops via a linear solve.
    # Index phase*2 + live. Exit after one advance with registers retained at the next gate.
    M=np.zeros((8,8))
    exitprob=np.zeros(8)
    for ph in range(4):
        for live in (0,1):
            i=2*ph+live
            norm=advance+f+b+live*d
            exitprob[i]=advance/norm
            M[i,2*((ph+1)%4)+live]+=f/norm
            M[i,2*((ph-1)%4)+live]+=b/norm
            if live: M[i,2*ph]+=d/norm
    kernel=np.linalg.solve(np.eye(8)-M,np.diag(exitprob))
    start=np.eye(8)[1]
    cdf=sum(float(p)*start@np.linalg.matrix_power(kernel,int(k)) for k,p in zip(ks,prob))
    return {"issued":n,"missed":int(np.count_nonzero(pending)),
            "by_K":{str(k):int(np.count_nonzero(issued==k)) for k in ks},
            "total_stage_quanta":int(issued.sum()),"clockwise_marks":pos,
            "counterclockwise_marks":neg,"decay_quanta":click,
            "terminal_phase_by_dead_alive":counts.tolist(),
            "exact_cell_law":cdf.reshape(4,2).tolist()}


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    rng=np.random.Generator(np.random.PCG64(D["apparatus_seed"]))
    raw={name:scenario(c,rng) for name,c in D["cases"].items()}
    args.out.write_text(json.dumps(raw,indent=2,allow_nan=False)+"\n")
