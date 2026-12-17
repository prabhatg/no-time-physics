"""Numerical common-step two-loop test. Drop finite thresholds and all Yukawas except top."""
import numpy as np
from scipy.integrate import solve_ivp
from math import log, exp, pi

def run(M,order,tol):
    y=np.array([59.,29.57,8.47,1.])
    cuts=sorted(set([91.19,1100.,3e4,1e5,M,2.435e18]))
    for lo,hi in zip(cuts,cuts[1:]):
        sup=lo>=M
        if sup:
            b=np.array([6.6,1.,-3.])
            B=np.array([[199/25,27/5,88/5],[9/5,25,24],[11/5,9,14]])
            c=np.array([26/5,6,4])
            d=np.array([13/15,3,16/3])
            y3=6
        else:
            b=np.array([4.1,-19/6,-7.])
            B=np.array([[199/50,27/10,44/5],[.9,35/6,12],[1.1,4.5,-26]])
            c=np.array([1.7,1.5,2])
            d=np.array([.85,2.25,8])
            y3=4.5
        for mass,dim,weak,charge,n in [(1100,1,2,-3,1),(3e4,3,2,1,2),(1e5,3,1,4,2),(1e5,3,1,-2,1)]:
            if lo<mass:continue
            C=np.array([charge**2/60,(weak**2-1)/4,4/3 if dim==3 else 0])
            T=dim*weak*C/[1,3,8]
            adj=np.diag([0,2,3])
            b+=2*n*T
            B+=n*T[:,None]*((8*C+4*adj) if sup else (12*C+8*adj))
        def f(t,y):
            a=1/y[:3]; z=y[3]
            dx=-b/(2*pi)+(order-1)*(-B@a/(8*pi*pi)+c/(32*pi**3*z))
            dz=z*d@a/(2*pi)-y3/(8*pi*pi)
            return [*dx,dz]
        def crossing(t,y):return y[0]-y[1]
        def strong(t,y):return min(y[:3])-5
        crossing.terminal=strong.terminal=True
        r=solve_ivp(f,(log(lo),log(hi)),y,method='DOP853',events=[crossing,strong],
                    rtol=tol,atol=tol*1e-3,max_step=.25)
        assert r.success and min(r.y[3])>0
        y=r.y[:,-1]
        if r.status==1:break
    label='cross' if len(r.t_events[0]) else ('edge' if len(r.t_events[1]) else 'cap')
    return label,np.array([exp(r.t[-1]),*y[:3],y[2]-y[0]])
print('S loops event mu x1 x2 x3 x3-x1')
for M in [1100.,1e6,1e10,1e12,1e14,1e16,1e18,2.435e18]:
    for n in [1,2]:
        key,x=run(M,n,1e-11)
        test,u=run(M,n,1e-9)
        assert key==test and np.allclose(x,u,rtol=1e-7,atol=1e-8)
        print('%.6g'%M,n,key,*('%.9g'%v for v in x))
