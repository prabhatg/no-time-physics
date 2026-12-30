"""Finite local events and time-dependent benchmarks are kept separate."""
from fractions import Fraction as F
from itertools import product, permutations
from math import exp,expm1,log
# Tokens P,Q produce attempts A,B, each writes one slot. Meeting C consumes
# both slots and marks outcome, then two independent local copies D,E.
deps=[set(),set(),{0,1},{2},{2}]
schedules=[p for p in permutations(range(5)) if all(all(p.index(j)<p.index(i) for j in dep) for i,dep in enumerate(deps))]
def run(p,bits):
    slots={}
    for i in p:
        if i<2: slots[i]=bits[i]
        elif i==2: slots[i]=int(slots[0] and slots[1] and bits[2])
        else: slots[i]=slots[2]
    return tuple(slots[i] for i in range(5))
assert len(schedules)==4
bits=list(product((0,1),repeat=3))
for z in bits: assert len({run(p,z) for p in schedules})==1
print('4 schedules x 8 inputs identical, including both output records')
for states in (bits,[b for b in bits if sum(b)%2==0],[b for b in bits if sum(b)%2]):
    for i,j in [(0,1),(0,2),(1,2)]:
        assert all(sum((b[i],b[j])==t for b in states)*4==len(states) for t in product((0,1),repeat=2))
    print('same pair marginals, triple-trigger fraction',F(sum(run(schedules[0],z)[-1] for z in states),len(states)))
# All possible label paths in an adaptive three-event tree. Different hidden
# holding times at each prefix, including survivor loss as a recorded label.
def law(trace,stretch):
    prob=F(1)
    for i,k in enumerate(trace):
        m=sum(trace[:i])+1
        v=[F(m+1),F(2+i),F(1,4)]
        if stretch: v=[x*F(11*m,2+i) for x in v]
        prob*=v[k]/sum(v)
    return prob
traces=list(product(range(3),repeat=3))
assert sum(law(t,0) for t in traces)==1 and all(law(t,0)==law(t,1) for t in traces)
print('27 adaptive trace probabilities invariant, normalized exactly')
# Local gate, fixed gate, rare limit and inverse-odds curvature
for g in (1.1,1.265,1.43,29.327):
    for x in (1e-10,.1,1,20):
        q=lambda u:-expm1(-u)
        for eta in (0,.5,1):
            r=q(x*g**(eta-1))/q(x)
            assert 1/g-1e-14<=r<=1+1e-14
            if x<1e-9: assert abs(r-g**(eta-1))<1e-9
            if eta==1: assert r==1
print('48 window checks passed')
for x in (.1,1,10):
    A,B,C=[1/(-expm1(-x/g)) for g in (1.1,1.265,1.43)]
    print('Poisson reciprocal midpoint excess %.9g'%((2*B-A-C)/A))
# Two timers and three paths. Observables are stable local return-before-expiry bits.
def contrast(raw,i,j):return log(raw[i]/raw[j])
def simulated(warp=False):
    probs=[[.8*exp(-rate*(path+delay+(.1 if warp and rate==2 and path==1 else 0))) for path in (.5,1,2)] for rate,delay in [(1,.2),(2,.1)]]
    ratios=[contrast(p,0,1)/contrast(p,0,2) for p in probs]
    print('route fractions',ratios)
    return abs(ratios[0]-ratios[1])
assert simulated()<1e-9 and simulated(True)>.06
