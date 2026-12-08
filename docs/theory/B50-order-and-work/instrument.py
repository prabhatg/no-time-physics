"""Full enumeration of momentum preparations and complex two-qubit state readout."""
import argparse
import csv
import itertools
import json
from pathlib import Path
import numpy as np
from predict import save
from scipy.linalg import expm

def momentum(layout,p,q,reverse):
    preps={'disjoint':((1,-1,1,-1),((0,1),(2,3))),
           'shared':((1,-1,-1),((0,1),(1,2))),
           'equal':((-1,-1,-1),((0,1),(1,2)))}
    pre,edges=preps[layout]
    total=0.;stats={}
    for a,b in itertools.product([0,1],repeat=2):
        state=list(pre);actions=list(zip(edges,(a,b)))
        if reverse:actions.reverse()
        for (i,j),on in actions:
            if on:state[i],state[j]=state[j],state[i]
        assert sum(state)==sum(pre) and sum(x*x for x in state)==sum(x*x for x in pre)
        mass=(p if a else 1-p)*(q if b else 1-q)
        stats[tuple(state)]=stats.get(tuple(state),0.)+mass;total+=mass
    assert abs(total-1)<1e-12
    return sum(w for x,w in stats.items() if x[-1]==1)

def spin(prep,theta,reverse):
    I=np.eye(2);X=I[::-1].copy();Z=np.diag([1.,-1.])
    identity=np.eye(4)
    state=np.ones(4)/2 if prep not in ('singlet','singlet_local') else np.array([0,1,-1,0])/np.sqrt(2)
    # Two carriers, or reference (first tensor factor) and mobile (second).
    rho=np.outer(state,state.conj())
    rx=expm(-.5j*.88*theta*X);rz=expm(-.5j*.73*theta*Z)
    u=np.kron(rx,I) if prep=='disjoint' else np.kron(I,rx)
    v=np.kron(I,expm(-.5j*.73*theta*X) if prep=='same_axis' else rz)
    analyzer=np.kron({'singlet':X,'disjoint':Z}.get(prep,I),I if prep=='disjoint' else Z)
    ops=(v,u) if reverse else (u,v)
    for gate in ops:
        assert np.max(abs(gate.conj().T@gate-identity))<1e-12
        rho=gate@rho@gate.conj().T
    return float(np.trace(rho@analyzer).real)

def run(cal,path,observations):
    with path.open() as f:rows=list(csv.DictReader(f))
    observed=[]
    for r in rows:
        if r['platform']=='momentum':
            p,q=(1.,1.) if r['material']=='forced' else (cal['p'],cal['q'])
            results=[momentum(r['probe'],p,q,d) for d in (False,True)]
        else:results=[spin(r['probe'],cal['theta'],d) for d in (False,True)]
        ea=abs(float(r['AB'])-results[0]);eb=abs(float(r['BA'])-results[1])
        observed.append(dict(platform=r['platform'],probe=r['probe'],material=r['material'],
                            AB=results[0],BA=results[1],maximum_error=max(ea,eb),passes=int(max(ea,eb)<.01)))
    save(observations,observed)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('cal',type=Path);ap.add_argument('forecast',type=Path);ap.add_argument('output',type=Path)
    args=ap.parse_args();run(json.loads(args.cal.read_text()),args.forecast,args.output)
