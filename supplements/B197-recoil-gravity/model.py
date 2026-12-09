"""Event-controlled, conservative donor–Vaidya–receiver transfer in G=c=1."""
import csv, json, math
from pathlib import Path
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import beta
from numpy.polynomial.legendre import leggauss

CASES=json.loads(Path('inputs/cases.json').read_text())
ROWS=list(csv.DictReader(open('inputs/G564-trial-ledger.csv')))
GEO=next(c for c in json.loads(Path('inputs/G574-design.json').read_text())['cases'] if c['label']=='symmetric calibration')
def counts(i):return tuple(int(next(r['positive'] for r in ROWS if int(r['case'])==i and int(r['profile'])==k)) for k in (0,1))
def quadr(f,x,y,n):
    p,w=GRID[n]
    return (y-x)/2*sum(weight*f((x+y)/2+(y-x)*node/2) for node,weight in zip(p,w))
GRID={n:leggauss(n) for n in (8,12,20,32)}
def compute(c,rival=False,measured=False,fine=True):
    a,b,M,m0,mc,W,h=[GEO[k] for k in ('a','b','total','middle','core','duration','gap')]
    red,blue=counts(c['source']);rref,bref=counts(2)
    gain=GEO['energy']/(.9*rref+1.1*bref)
    er=gain*.9*red;eb=gain*1.1*blue;E=er+eb
    if c['split']:broad=narrow=E/2
    elif c['reverse'] and not rival:broad,narrow=eb,er
    else:broad,narrow=er,eb
    def F(v):
        x=v/W
        if not 0<x<1:return 0.
        if measured:return (broad*x*(1-x)/beta(2,2)+narrow*x**4*(1-x)**4/beta(5,5))/W
        return (6*broad*x*(1-x)+630*narrow*x**4*(1-x)**4)/W
    def mass(v):
        x=max(0.,min(v/W,1.))
        if measured:return m0+quadr(F,0,x*W,12 if fine else 8)
        broadcdf=3*x*x-2*x**3
        narrowcdf=630*sum((-1)**j*math.comb(4,j)*x**(5+j)/(5+j) for j in range(5))
        return m0+broad*broadcdf+narrow*narrowcdf
    tau=lambda r,v:math.sqrt(1-2*mass(v)/r)
    null0=lambda r:math.sqrt(1-2*m0/r)
    integr=lambda f,u,v:quad(f,u,v,points=[p for p in (0.,W) if u<p<v],epsabs=1e-11,epsrel=1e-11)[0]
    t=c['t'];v0=t+a;v1=v0+h
    D=M-mass(t+b);A=mass(t+a)-mc
    in_flight=integr(F,t+a,t+b) if measured else mass(t+b)-mass(t+a)
    if measured:
        rel,at=(1e-11,3e-12) if fine else (1e-8,3e-9)
        arrival=solve_ivp(lambda rad,v:2/(1-2*mass(v[0])/rad),(a,b),[v0],rtol=rel,atol=at,method='DOP853',max_step=(b-a)/(18 if fine else 9)).y[0,-1]
        light=integr(lambda v:tau(b,v),v0,arrival)
        span=integr(lambda r:math.sqrt(1+2*mass(t+r)/r),a,b)
    else:
        def hit(v,r):return r[0]-b
        hit.terminal=True;hit.direction=1
        sol=solve_ivp(lambda v,r:[(1-2*mass(v)/r[0])/2],(v0,v0+6*(b-a)),[a],events=hit,atol=3e-12,rtol=1e-11,method='RK45',max_step=.027)
        arrival=sol.t_events[0][0]
        cuts=[v0]+([W] if v0<W<arrival else [])+[arrival]
        light=sum(quadr(lambda v:tau(b,v),lo,hi,32) for lo,hi in zip(cuts,cuts[1:]))
        span=quadr(lambda r:math.sqrt(1+2*mass(t+r)/r),a,b,32)
    base_echo=null0(b)*(2*(b-a)+4*m0*math.log((b-2*m0)/(a-2*m0)))
    echo=light-base_echo
    span-=integr(lambda r:math.sqrt(1+2*m0/r),a,b)
    inner=integr(lambda v:tau(a,v),v0,v1);outer=integr(lambda v:tau(b,v),v0,v1)
    crest=inner/outer-null0(a)/null0(b)
    trig=integr(lambda v:GEO['omega']*tau(a,v)+GEO['fluence_gain']*F(v)/(4*math.pi*a*a*tau(a,v)),v0,v1)
    return {'donor':D,'receiver':A,'in_flight':in_flight,'total_debit':E,'closure':D+A+in_flight-(M-mc),
            'centroid':integr(lambda v:v*F(v),0.,W)/E if E else 0.,
            'echo_excess':echo,'span_excess':span,'clock_ratio_change':crest,
            'local_sine_change':math.sin(trig)-math.sin(GEO['omega']*null0(a)*h)}
def run(mode):
    dest='forecasts.csv' if mode=='freeze' else 'readings.csv'
    with open(dest,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['case','channel','candidate','rival'] if mode=='freeze' else ['case','channel','observed','refinement'])
        for c in CASES:
            if mode=='freeze':a=compute(c);b=compute(c,True)
            else:
                if c['link']<2 or c['capacity']<1:continue
                a=compute(c,measured=True);b=compute(c,measured=True,fine=False)
            for k,v in a.items():w.writerow([c['name'],k,v,b[k] if mode=='freeze' else v-b[k]])
if __name__=='__main__':
    import sys
    run(sys.argv[1])
