"""Exact area identities, relation-only fixture audit, near-null and continuum checks."""
import csv
import json
from pathlib import Path

import numpy as np
import sympy as sy
from generator import materialize, sample, lengths
from reader import Order, enclosing, read


def main():
    a,b,d,e=sy.symbols('a b d e', positive=True)
    # Probes (a,b+e) and (a+d,b); open axes differences d,e.
    past_only=(a*e,d*b);past_common=a*b
    future_only=((1-b-e)*d,(1-a-d)*e);future_common=(1-b-e)*(1-a-d)
    assert sy.cancel(past_only[0]*past_only[1]/past_common-d*e)==0
    assert sy.cancel(future_only[0]*future_only[1]/future_common-d*e)==0
    assert sy.cancel((sy.prod(past_only)+sy.prod(future_only))/(past_common+future_common)-d*e)==0
    f=json.loads(Path('anonymous_fixture.json').read_text())
    order=Order(tuple(int(v,16) for v in f['past_hex']),tuple(int(v,16) for v in f['future_hex']))
    mask=int(f['samples_hex'],16)
    for (x,y),expected in zip(f['probes'],f['expected']):
        assert read(order,mask,f['lo'],f['hi'],x,y)==expected
    # A null pair becomes spacelike without changing any finite observed relation.
    points=sample(85117,200)
    origin=np.array([[.4,.3],[.4,.7]])
    # Move the high-v probe left, leaving every unrelated third event in its
    # original order on the u-axis. The marker pair stays strictly unrelated.
    margin=np.min(abs(points[:,0]-.4))/2
    perturbed=origin.copy();perturbed[1,0]-=margin
    g,s,l,h,ids,_=materialize(points,[origin],62)
    gg,ss,ll,hh,ids2,_=materialize(points,[perturbed],62)
    assert g==gg and s==ss and ids==ids2
    v=read(g,s,l,h,*ids[0])['value']
    assert v==0. and lengths(perturbed)>0.
    # As a separate generator-side check, enumerate every admissible candidate
    # rectangle using raw coordinates; compare to relation-only Pareto pruning.
    enum=[]
    for seed in range(16):
        points=sample(17+seed,45); probes=np.array([[.35,.65],[.65,.35]])
        g,s,l,h,ids,cc=materialize(points,[probes],43)
        cp=points[np.all(points<probes.min(axis=0),axis=1)];cf=points[np.all(points>probes.max(axis=0),axis=1)]
        lower=np.concatenate((cp,[[0.,0.]]));upper=np.concatenate((cf,[[1.,1.]]))
        oracle=min(int(np.all((points>p)&(points<q),axis=1).sum()) for p in lower for q in upper)
        actual,lp,lf=enclosing(g,s,l,h,*ids[0]);assert actual==oracle
        enum.append(dict(seed=seed,coordinate_oracle=oracle,order_only=actual,maximal_past=lp,minimal_future=lf))
    with open('enclosure_independent.csv','w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(enum[0]));w.writeheader();w.writerows(enum)
    d0=.28;d1=d0*np.sqrt(.7*.8)
    Path('identities.txt').write_text('Symbolic common-past, common-future and pooled area residuals: 0, 0, 0.\n'
        +'Anonymous fixture reproduced both published readings without coordinates.\n'
        +f'Null and near-null spacelike markers have identical full order. Truths 0 and {lengths(perturbed):.10g}; both estimates {v:g}.\n'
        +f'Warp alternatives {d0:.10g} and {d1:.10g}. Any common estimate has absolute error >= {abs(d1-d0)/2:.10g} on at least one alternative.\n'
        +f'Minimax relative error lower bound on this pair {abs(d1-d0)/(d1+d0):.10g}.\n')

if __name__=='__main__':main()
