#!/usr/bin/env python3
"""Audit both clocks without importing either original predictor or simulator."""
import csv
from itertools import combinations
import json
from math import acos, cos, exp, log, prod, sin, sqrt
from pathlib import Path
from scipy.integrate import quad

ROOT=Path(__file__).resolve().parent
def read(id,name):return json.loads((ROOT/'inputs'/id/name).read_text())
def scores(id):return list(csv.DictReader((ROOT/'inputs'/id/'scores.csv').open()))
def integral(f,a,b):return quad(f,a,b,epsabs=2e-12,epsrel=2e-12,limit=200)[0]

def accelerated():
    cases=read('T525','design.json')['cases']
    raw=read('T525','acquisition.json')
    scores_by_case=scores('T525')
    audit=[]
    for j,(c,acq) in enumerate(zip(cases,raw)):
        L=c['reader']['length']
        # Numerically integrate the local optical path with lapse interpolated between the two ends.
        t=sum(integral(lambda x: 2/(1+(1/r-1)*x/L),0,L) for r in c['reader']['colors'])
        pred=[(1+cos(.62*t))/2,exp(-.28*t)]
        n=[acq['independent_ensemble_sizes'][k] for k in ('oscillator','instability')]
        obs=[acq['meter'][k]/nn for k,nn in zip(('matter_plus','undecayed'),n)]
        for i in (0,1):
            row=scores_by_case[2*j+i]
            assert abs(float(row['candidate'])-pred[i])<2e-12 and abs(float(row['observed'])-obs[i])<1e-12
        record=dict(case=c['name'],t=t,candidate=pred,reading=obs)
        if c['name'] in ('forward','inward'):
            # In this range the inverse acts on the first half-period, requiring a known phase branch.
            tphase=acos(2*obs[0]-1)/.62
            tdecay=-log(obs[1])/.28
            s1=sqrt(obs[0]*(1-obs[0])/n[0])/(.31*abs(sin(.62*tphase)))
            s2=sqrt(obs[1]*(1-obs[1])/n[1])/(.28*obs[1])
            record.update(t_phase=tphase,t_decay=tdecay,se_phase=s1,se_decay=s2,
                          difference_in_se=(tphase-tdecay)/sqrt(s1*s1+s2*s2))
        audit.append(record)
    return audit

def cascade():
    cases=read('T553','inputs.json')['cases']
    raw=read('T553','records.json')
    scores_by_case=scores('T553')
    audit=[]
    for j,c in enumerate(cases):
        rates=c['rates']; nsrc=len(rates); k=c['k']
        # One source releases at t; exactly k-1 of the other independent sources have already released.
        terms=[(i,s,set(range(nsrc))-{i}-set(s)) for i in range(nsrc)
               for s in combinations([h for h in range(nsrc) if h!=i],k-1)]
        def density(t):
            survival=[exp(-r*t) for r in rates]
            return sum(rates[i]*survival[i]*prod(1-survival[h] for h in s)*prod(survival[h] for h in left)
                       for i,s,left in terms)
        omega=c['frequency']; mu=c['relaxation']
        def d(t):return sin(omega*t/2)**2
        def b(t):return 1-exp(-mu*t)*(1+mu*t)
        # All specified rates are positive. Truncation mass <= nsrc exp(-50).
        end=50/min(rates)
        funcs=[lambda t:1.,d,b,lambda t:d(t)*b(t)]
        norm,p,q,joint=[integral(lambda t:density(t)*f(t),0,end) for f in funcs]
        assert abs(norm-1)<1e-11
        n00,n01,n10,n11=raw[c['name']]['joint_counts_00_01_10_11']
        n=n00+n01+n10+n11
        x,y,z=(n10+n11)/n,(n01+n11)/n,n11/n
        for i,(pr,ob) in enumerate([(p,x),(q,y)]):
            row=scores_by_case[2*j+i]
            assert abs(float(row['candidate'])-pr)<2e-12 and abs(float(row['observed'])-ob)<1e-12
        audit.append(dict(case=c['name'],candidate=[p,q],reading=[x,y],
                          predicted_joint=joint,measured_joint=z,predicted_covariance=joint-p*q,measured_covariance=z-x*y))
    return audit

if __name__=='__main__':
    result={'T525':accelerated(),'T553':cascade()}
    print(json.dumps(result,indent=2))
