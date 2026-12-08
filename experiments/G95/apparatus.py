"""Supported scalar cartridge, Dirichlet solver, and local event recurrence."""
from fractions import Fraction as F
from common import N,K,M,periods

# Explicitly supplied hidden instrument response; never imported by forecast.py.
COUPLING=F(1,64)
MICRO=512


def equilibrium(source,q):
    # Thomas elimination of the local tridiagonal balance at interior sites.
    up=[F(0)]*N;rhs=[F(0)]*N
    for i in range(1,N):
        den=2+up[i-1]
        up[i]=-1/den
        rhs[i]=(F(q if i==source else 0)+rhs[i-1])/den
    y=[F(0)]*(N+1)
    for i in reversed(range(1,N)):y[i]=rhs[i]-up[i]*y[i+1]
    return y


def delays(profile,rule):
    local=[]
    for phi in profile:
        micro=MICRO*(1+COUPLING*phi)
        assert micro.denominator==1 and micro>0
        local.append(micro.numerator)
    # Implement a tile with separate delays at its two ends, in both directions.
    halves=[6*x if rule!="material_only" else 6*MICRO for x in local]
    return local,halves


def route(start,stop,t,halves):
    sign=1 if stop>start else -1
    for here in range(start,stop,sign):
        t+=halves[here]
        t+=halves[here+sign]
    return t


def beacon(x,material,local,halves):
    bins=periods()
    phase=0; ticks=0; t=0
    arrival1=route(x,0,t,halves)
    # The remote ring emits directly on its Kth material return.
    while ticks<K:
        t+=local[x]
        phase=(phase+1)%bins[material]
        if phase==0:ticks+=1
    arrival2=route(x,0,t,halves)
    unit=local[0]*bins["A"]
    first,last=arrival1//unit,arrival2//unit
    return dict(remote_ticks=ticks,ring_stage_events=ticks*bins[material],
        first_source_stamp=first,last_source_stamp=last,delta_source_ticks=last-first,
        first_receipt_micro=arrival1,last_receipt_micro=arrival2)


def echoes(x,local,halves):
    t=0; obs_denom=periods()["A"]*local[0]
    records=[]
    for i in range(M):
        emitted=t
        at_mirror=route(0,x,emitted,halves)
        t=route(x,0,at_mirror,halves)
        records.append(dict(nonce=i+1,emission_micro=emitted,reflection_micro=at_mirror,
                        reunion_micro=t,emitted_A_stamp=emitted//obs_denom,returned_A_stamp=t//obs_denom))
    return records
