"""Nonstationary vacuum and instantaneous release, dimensionless Jordan units."""
from math import exp,log,sqrt,pi
import numpy as np
from scipy.integrate import solve_ivp

def run(u,D,fine):
    opt=dict(method='DOP853',max_step=.25 if fine else .5,
             atol=1e-13 if fine else 1e-11,rtol=1e-11 if fine else 1e-9,
             dense_output=True)
    def rhs(n,q):
        y,l=q
        r=u*u*exp(-4*max(n-D,0))
        return ((r+y*y/4)*exp(-l)-1-y,y*exp(-l)-4)
    def acceleration(n,q):
        return q[0]-2*exp(q[1])
    vac=solve_ivp(rhs,(0,D),[0,2*log(u)],**opt)
    assert vac.success
    y1=vac.sol(1)[0]
    yd=vac.y[0,-1]
    if u<1:
        rad=solve_ivp(rhs,(D,D+.5),vac.y[:,-1],**opt)
        assert rad.success
        return np.array([y1,yd,rad.y[0,-1],exp(rad.y[1,-1]/2)])
    acceleration.direction=1
    a=solve_ivp(rhs,(D,D+31),vac.y[:,-1],events=acceleration,**opt)
    assert a.success and len(a.t_events[0])==1
    acceleration.direction=-1
    acceleration.terminal=True
    b=solve_ivp(rhs,(D+31,D+2300),a.y[:,-1],events=acceleration,**opt)
    assert b.success and len(b.t_events[0])==1
    assert 9<y1<11 and (D<1.95 or 480<yd<500 and b.t[-1]-a.t_events[0][0]>150)
    return np.array([y1,yd,a.y[0,-1],exp(a.y[1,-1]/2),a.t_events[0][0]-D,b.t[-1]-D])

print('u D refinement Y1 YD Ylater hlater [start-D end-D] (later=D+31 except u=.01, D+.5)')
for u in (.01,1e5,1e15,1e26):
    for D in ([1.95] if u<1 else [1.,1.55,1.95]):
        x,y=run(u,D,False),run(u,D,True)
        for name,arr in [('base',x),('fine',y)]:
            print('%g %g %s'%(u,D,name),*(format(v,'.7g') for v in arr))
        err=max(abs(x-y)/np.maximum(1,abs(y)))
        assert err<1e-5
        print('mixed error below',next(k for k in [1e-10,1e-9,1e-8,1e-7,1e-6,1e-5] if err<k))
for m in (5.43157422,20):
    tensor=2*(.54*m*1e-12/2.435e18)**2/(pi*pi*2.1e-9)
    print('m_meV rmax .033/rmax Shtanov_5.41_GeV',m,'%.5g %.5g %.5g'%(tensor,.033/tensor,3e6*(106.75/100)**.125*(1000/m)**.25))
