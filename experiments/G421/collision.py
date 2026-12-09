"""Elastic 1+1 collision. Forecast boosts to CM; evaluator finds the second energy root."""
from functools import lru_cache
from math import asinh,atanh,sinh,cosh,tanh,sqrt
from scipy.optimize import brentq
@lru_cache(None)
def collide(m,M,y,a,mode):
    p=m*sinh(y);k=M*sinh(a);P=p+k;E=m*cosh(y)+M*cosh(a)
    if mode=="forecast":
        Y=atanh(P/E)
        yf=2*Y-y;af=2*Y-a
    else:
        pmin=m*P/(m+M)
        def balance(u):return sqrt(m*m+u*u)+sqrt(M*M+(P-u)**2)-E
        if abs(p-pmin)<1e-10:return y,a
        # Convex energy has its minimum at co-motion and trivial root at p.
        bound=3*(E+abs(P)+1)
        other=brentq(balance,-bound,pmin,xtol=2e-14) if p>pmin else brentq(balance,pmin,bound,xtol=2e-14)
        yf=asinh(other/m);af=asinh((P-other)/M)
    assert abs(m*sinh(yf)+M*sinh(af)-P)<3e-11
    assert abs(m*cosh(yf)+M*cosh(af)-E)<3e-11
    return yf,af

def trajectory(c,mode):
    m,M1,M2,y0,a1,a2,D,d2=c
    y1,b1=collide(m,M1,y0,a1,mode)
    y2,b2=collide(m,M2,y1,a2,mode)
    v0,v1,v2=map(tanh,(y0,y1,y2))
    d1=D/v0
    x2=D+d2*v1
    shared=dict(v2=v2,x2=x2,incident1=y0,outgoing1=y1,outgoing2=y2,drift1=d1,drift2=d2,
                target1_out=b1,target2_out=b2)
    if v2>=-1e-10 or x2<=0:
        return dict(status="no_reunion",**shared)
    d3=-x2/v2
    if d1+d2+d3>60:
        return dict(status="late_reunion",**shared)
    legs=list(zip((d1,d2,d3),(y0,y1,y2)))
    # Event impulses are measured in each pre-impact traveler rest frame, m=local rest mass.
    impulses=[m*sinh(y1-y0),m*sinh(y2-y1)]
    eled=[m*(cosh(y1)-cosh(y0)),M1*(cosh(b1)-cosh(a1)),
          m*(cosh(y2)-cosh(y1)),M2*(cosh(b2)-cosh(a2))]
    if mode=="forecast":
        tau=[dt/cosh(y) for dt,y in legs]
    else:
        tau=[sqrt((dt-dt*tanh(y))*(dt+dt*tanh(y))) for dt,y in legs]
    return dict(status="returned",**shared,legs=legs,tau=tau,j=impulses,
                rest_impulse_from_actuator=[M1*(sinh(a1-y0)-sinh(b1-y0)),M2*(sinh(a2-y1)-sinh(b2-y1))],
                lab_impulse=[m*(sinh(y1)-sinh(y0)),m*(sinh(y2)-sinh(y1))],
                ledger=eled,rapidity=(y0,y1,y2),positions=[0.,D,x2,0.])

def comb_records(legs,pitch):
    """Count distinct null fronts with fixed offsets from both counterpropagating trains."""
    u,v=.21*pitch,.64*pitch; pairs=[]
    from math import floor
    for dt,y in legs:
        un=u+dt*(1-tanh(y));vn=v+dt*(1+tanh(y))
        nu=floor(un/pitch)-floor(u/pitch);nv=floor(vn/pitch)-floor(v/pitch)
        pairs.append((nu,nv));u,v=un,vn
    return pairs

def comb(legs,pitch):
    return sum(pitch*sqrt(nu*nv) for nu,nv in comb_records(legs,pitch))


def count_bounds(legs,pitch):
    """Certified duration bracket using only integer front counts, with unknown fractional phases."""
    lo=hi=bound=0.
    for a,b in comb_records(legs,pitch):
        mid=pitch*sqrt(a*b)
        l=pitch*sqrt(max(a-1,0)*max(b-1,0))
        h=pitch*sqrt((a+1)*(b+1))
        lo+=l;hi+=h;bound+=max(mid-l,h-mid)
    return lo,hi,bound
