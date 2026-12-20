"""H-normalized spectator. Out modes adapted from LAW-0344 relic.py."""
from math import sqrt, pi, exp, fsum, atan
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss
from flint import arb,acb,ctx
from scipy.integrate import solve_ivp
ctx.prec=256
MP=2.435e18
scale=sqrt(6)*1.973269804e-16
def fmt(*v):return ' '.join('%.8g'%x for x in v)
@lru_cache(None)
def out(p,m,h):
    u=arb(float(m))
    b=arb(float(p))**2/(2*u)
    n=acb(-.5,-b)
    v=-n/2
    z=acb(0,u*h*h)
    pre=(2*u)**(-arb(1)/4)*(-arb.pi()*b/4).exp()*acb(2)**(n/2)*(-z/2).exp()
    g=pre*z.hypgeom_u(v,.5)
    dg=-z*g-2*z*pre*v*z.hypgeom_u(v+1,1.5)
    assert g.rad()<1e-18 and dg.rad()<1e-18,(p,m,g,dg)
    return complex(g),complex(dg)/h

def incoming(p,m,L,h):
    nu=acb(.25-m*m-2*L).sqrt()
    fac=(arb.pi()*h).sqrt()/2*(-arb.pi()*nu.imag/2).exp()
    z=acb(float(p))*h
    def H(x):return z.bessel_j(x)+acb(0,1)*z.bessel_y(x)
    f=fac*H(nu)
    df=(-f*(nu+.5)+z*fac*H(nu+1))/h
    assert f.rad()<1e-18 and df.rad()<1e-18
    return complex(f),complex(df)

def ramp(u,d):
    s=sqrt(d*(2+d))
    return exp((2*d/s)*(atan(u/s)+atan(d/s)))/(1+d)
def grid(n):
    nodes,weights=leggauss(n)
    iv=[0,.1,.5,1.,2.,4.,6.,9.,12.,16.,20.,24.]
    p=[];wt=[]
    for l,r in zip(iv,iv[1:]):
        x=.5*(nodes+1)
        p.extend(l+(r-l)*x*x)
        wt.extend(weights*(r-l)*x)
    return np.array(p+[12.,24.]),np.array(wt)

def calc(m,L,d,n):
    p,wt=grid(n)
    h=1+d
    A=ramp(d,d)/h if d else 1.
    f=np.array([incoming(x,m,L,h) for x in p]).T
    g=np.array([out(x,m*A,h) for x in p]).T
    def wr(F):return np.max(abs((F[0]*F[1].conj()).imag-.5))
    err=max(wr(f),wr(g))
    if d:
        def deriv(u,y):
            x,v=y.reshape(2,-1)
            freq2=p*p+(m*ramp(u,d))**2+L*(1-u/d)/(1+d/2+u*u/(2*d))**2
            return np.concatenate([v,-freq2*x])
        sol=solve_ivp(deriv,[-d,d],f.ravel(),method='DOP853',rtol=1.e-11,
                      atol=1.e-13,t_eval=[d])
        assert sol.success
        f=sol.y[:,-1].reshape(2,-1)
        err=max(err,wr(f))
    occ=abs(g[0]*f[1]-g[1]*f[0])**2
    dn=wt*p[:-2]**2*occ[:-2]
    I=[fsum(dn[p[:-2]<cut])+(0 if d else L*L/(4*cut)) for cut in (12,24)]
    return I,err,occ[-2:]*p[-2:]**4,A

def ratio(mass,H,I,A):
    g=106.75
    ent=(2*pi*pi*g/45)*((90/(pi*pi*g))**.25*sqrt(MP*H*A))**3
    return mass*H**3*I/(2*pi*pi*ent*8.17e-11)
def tensor(H):return 2*(H/(pi*MP))**2/2.10e-9

print('case ell_in_1e-25m mass_GeV H_GeV mu r_if_Hstar_eq_H')
print('L=6xi-1 d A I24 tail12 tail24 max_W_error grid_change cutoff_change abundance match fitted_m fitted_H fitted_length_m fitted_r')
cases=[('reference',scale/1e-25,6.e9),('fit1',603167462.1,603167462.1/.1),
       ('fit2',671660460.1,671660460.1/.3),('mid',scale/7.5e-25,6.e9)]
for label,mass,H in cases:
    m=mass/H
    print(label,fmt(scale/mass/1e-25,mass,H,m,tensor(H)))
    for L in [0,2]:
        hits=[]
        for d in [0.,.5]:
            coarse,e1,_,_=calc(m,L,d,12)
            I,e2,tail,A=calc(m,L,d,24)
            err=max(e1,e2)
            dn=abs(coarse[-1]/I[-1]-1)
            dp=abs(I[0]/I[-1]-1)
            R=ratio(mass,H,I[-1],A)
            hits.append(abs(R/5.4-1)<.1)
            fit=mass*(5.4/R)**.4
            print(fmt(L,d,A,I[-1],*tail,err,dn,dp,R),hits[-1],
                  fmt(fit,fit/m,scale/fit,tensor(fit/m)),flush=True)
            assert err<1e-7 and dn<.01 and dp<.01
        print('transfer',label,L,all(hits))
