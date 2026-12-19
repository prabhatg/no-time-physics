"""Piecewise SLy fit using arXiv:2110.08285 table II in solar mass units.
Match pressures and recompute continuity constants at the implied crossings."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import pi,log,exp
gm=np.array([1.35692,3.005,2.988,2.851])
K=np.array([.089492,84572.6,74935.5,31071.4])
rho=(K[:-1]/K[1:])**(1/np.diff(gm))
assert np.all(np.diff(rho)>0)
b=np.r_[0,np.cumsum(K[:-1]*rho**(gm[:-1]-1)*(1/(gm[:-1]-1)-1/(gm[1:]-1)))]
def ent(r):
    j=np.searchsorted(rho,r)
    return log(1+b[j]+K[j]*gm[j]/(gm[j]-1)*r**(gm[j]-1))
bounds=np.array([ent(r) for r in rho])
def eos(h):
    h=max(h,0.)
    j=np.searchsorted(bounds,h)
    g=gm[j]
    r=(max(0.,np.expm1(h)-b[j])*(g-1)/(g*K[j]))**(1/(g-1))
    p=K[j]*r**g
    return p,r*(1+b[j])+p/(g-1)
def run(rc,eta,step):
    hc=ent(rc);p,e=eos(hc)
    r0=1e-5
    def rhs(r,y):
        m,h=y;p,e=eos(h)
        return (4*pi*r*r*e,-(m+eta*4*pi*r**3*p)/(r*(r-2*m)))
    def surface(r,y):return y[1]
    surface.terminal=True
    out=solve_ivp(rhs,(r0,30),[4*pi*r0**3*e/3,hc-2*pi*(e/3+eta*p)*r0**2],rtol=2e-10,atol=1e-12,method='DOP853',max_step=step,events=surface)
    assert len(out.t_events[0])>0
    return out.y[0,-1],out.t[-1]*1.47662504
print('crossings',*rho,'offsets',*b)
data=[]
for step in [.2,.05]:
    row=[]
    for eta in [1,0,.99,1.01]:
        rc=brentq(lambda x:run(x,eta,step)[0]-1.4,.0006,.0023,xtol=1e-13)
        M,R=run(rc,eta,step)
        print('step eta central mass radius',step,eta,rc,M,R)
        assert abs(M-1.4)<1e-6
        row.append(R)
    data.append(row)
    print('change km',row[1]-row[0])
    print("fluctuating mean and rms km",row[1]-np.mean(row[2:]),np.std(row[2:]))
assert max(abs(np.subtract(*data)))<.01
