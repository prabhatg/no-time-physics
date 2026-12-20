"""Stationary inverse test in synthetic Einstein cylinders."""
import numpy as np
from math import pi, sqrt, exp, fsum
A = np.array([1.,2.,3.])
H = np.array([.18,.26,.13])
N = np.arange(1,4)
U = np.arange(1,3)
R = 6/A**2
gain = np.array([[3.,1.,2.],[.4,8.,.1],[2.7,1.3,.6]])
def lags(M2=1.,xi=.5,correction=0.):
    potential = M2+xi*R+correction
    freq = np.sqrt(potential[:,None]+(N**2-1)/A[:,None]**2)
    theta = H[:,None]*freq
    assert np.all((0<theta) & (theta<pi))
    return gain[:,:,None]*np.sin(theta[:,:,None]*U)/freq[:,:,None]
def infer(reading,counts,n=2):
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        c = .5*reading[...,1]/reading[...,0]
        p = np.arccos(c)**2
        b2 = (p[...,n-1]-p[...,0])/(n*n-1)
        b = np.sqrt(b2)
        u = p[...,0]/b2
        y = np.sqrt(counts/b)
        z = y/y[...,:1]
        slope = (u[...,1]-u[...,0])/(z[...,1]-1)
        xi = (u[...,0]-slope)/6
        delta = u[...,2]-u[...,0]-slope*(z[...,2]-1)
        test = p[...,4-n]/b2-u-((5-n)**2-1)
        good = (np.isfinite(xi)&np.isfinite(delta)&(z[...,1]>1)
                &np.all(np.isfinite(test),axis=-1)&np.all(counts>0,axis=-1)
                &np.all(reading[...,0]>0,axis=(-1,-2)))
    return good,xi,delta,test,b,u,z
def fmt(v):
    return ' '.join('%.9g'%float(i) for i in np.atleast_1d(v))
read=lags()
volume=2*pi*pi*A**3*H
alt=lags(3.,1/6)
assert np.max(abs(alt[0]-read[0]))<1e-9
print('conformal rival max absolute lag change per sphere',fmt(np.max(abs(alt-read),axis=(1,2))))
for name,l in [('linear',read),('quadratic',lags(correction=.5*(R-R[0])*(R-R[1])))]:
    ok,xi,d,test,b,u,z=infer(l,volume)
    print(name,'h/a',fmt(b),'u',fmt(u),'z',fmt(z),'xi',fmt(xi),'delta',fmt(d),'dispersion',fmt(test))
    assert ok and abs(xi-.5)<1e-9 and np.max(abs(test))<1e-9
    assert (abs(d)<1e-9 if name=='linear' else abs(d-20)<1e-9)
# Independent heat check using a direct sum truncated past n=120.
for a in A:
    for xi in (1/6,.5):
        for tau in (.04,.02):
            s=tau*a*a
            trace=fsum(n*n*exp(-s*(1+(n*n-1+6*xi)/a**2)) for n in range(1,121))
            scaled=trace*(4*pi*s)**1.5/(2*pi*pi*a**3)*exp(s)
            ratio=scaled/exp(-tau*(6*xi-1))
            print('a xi s/a^2 scaled ratio',fmt([a,xi,tau,scaled,ratio]))
            assert abs(ratio-1)<1e-9
rng=np.random.default_rng(34404)
for rho in (100000,1000,-1):
    n=2
    if rho==-1:
        n=3; rho=100000; rng=np.random.default_rng(34405)
    for sig in (1e-5,1e-3):
        if n==3 and sig==1e-3:continue
        counts=rng.poisson(rho*volume,(1024,3))
        sampled=read*(1+sig*rng.normal(size=(1024,3,3,2)))
        ok,xi,d,test,b,u,z=infer(sampled,counts,n)
        passes=ok&(abs(xi-.5)<.05)&(abs(d)<.1)
        print('n rho sigma valid pass xi_2.5,50,97.5 delta_2.5,50,97.5 q95_absdisp',
              n,rho,sig,ok.sum(),passes.sum(),fmt(np.quantile(xi[ok],[.025,.5,.975])),
              fmt(np.quantile(d[ok],[.025,.5,.975])),fmt(np.quantile(abs(test[ok]).max(axis=1),.95)))

        with open('bridge.dat','w' if (n,rho,sig)==(2,100000,1e-5) else 'a') as f:
            for count,x,y,t,v,s in zip(counts,xi,d,test,ok,passes):
                print(*count,'%.5g %.5g %d'%(x,y,int(v)+int(s)),file=f)
