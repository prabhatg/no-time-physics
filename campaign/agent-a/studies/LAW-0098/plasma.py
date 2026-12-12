"""Exploratory hot initial condition. The periodic zero modes are collisionless after preparation."""
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from math import sqrt,exp
def run(n,g):
    raw=np.load('poly%d.npz'%n);P=raw['P']
    K,W=leggauss(g);K=25*(K+1);W=W*25
    T=(.001*30/(100*np.pi**2))**.25
    wt=32768*W*T**3*K**2/(2*np.pi**2*np.expm1(np.hypot(K,.3/T)))
    def rhs(t,y,out=False):
        p,s,r,b,a,H=y
        if max(abs(p),abs(s))>.025:raise ValueError('outside interpolation region')
        m=.3*exp(.5*p);q=T*K/a
        E=np.hypot(q,m)
        rho=wt@E/a**3
        ph=wt@(q*q/E)/(3*a**3)
        force=.5*(rho-3*ph)
        h=.0002*exp(p/3)/a**4
        rad=.001/a**4+h
        v=p**np.arange(9);w=s**np.arange(9)
        dp=np.arange(1,9)*v[:-1];ds=np.arange(1,9)*w[:-1]
        if out:
            return [rho,ph,rad,3*H*H-.5*r*r-.25*b*b-rad-rho-v@P@w]
        return [r,b,-3*H*r-dp@P[1:]@w-h/3-force,-3*H*b-2*v@P[:,1:]@ds,
            H*a,-.5*(r*r+.5*b*b+rho+ph+4*rad/3)]
    init=[0,0,0,0,1,0]
    init[-1]=sqrt(-rhs(0,init,True)[-1]/3)
    sol=solve_ivp(rhs,[0,20],init,rtol=2.e-10,atol=1.e-12,max_step=.025,method='DOP853',t_eval=np.linspace(0,20,2001))
    assert sol.success
    rows=np.column_stack((sol.t,sol.y.T,[rhs(t,y,True) for t,y in zip(sol.t,sol.y.T)]))
    print(n,g,'peak',np.max(abs(sol.y[:2]),1),'final a',rows[-1,5],'gas/rad',rows[-1,7]/rows[-1,9],
       'residual',max(abs(rows[:,-1])))
    return rows
a=run(96,64);b=run(128,128)
print('resolution',abs(a-b).max())
np.savetxt('gas.csv',b[::10],delimiter=',',header='t,p,s,dp,ds,a,H,rho,pressure,radiation,residual',comments='',fmt='%.11g')
