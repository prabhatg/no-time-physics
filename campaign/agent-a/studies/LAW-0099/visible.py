"""Free spectrum challenge after R breaking. All masses in gravitino units."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from collections import Counter
from math import exp,hypot,pi
for pairs,sing in [(1,0),(2,0),(2,7)]:
    chiral=3*(6+3+3+2+1+1)+4*pairs+sing
    vector=8+3+1
    for extra in (0,chiral-vector):
        B=Counter({0:2*(vector+extra),1:2*chiral})
        F=Counter({0:2*chiral,1:2*(vector+extra)})
        print('pairs singlets extra unmatched massive and massless',pairs,sing,extra,B[1]-F[1],B[0]-F[0])
        if extra:
            assert B==F
            print('moments with 1 percent gauge slope increase',*[B[1]-2*(extra+vector*1.01**n) for n in (2,4)])
def potential(s,u,c):
    y=1+2*u.real
    r=abs(s)**2
    z=1/y+c*abs(u)**2;dz=-1/y**2+c*u.conjugate()
    K=-3*np.log(y)-.75*abs(u)**4+z*r
    W=1+.5*s*s
    Ds=s+z*s.conjugate()*W
    Du=(-3/y-1.5*abs(u)**2*u.conjugate()+dz*r)*W
    metric=3/y**2-3*abs(u)**2+(2/y**3+c)*r
    return exp(K)*(abs(Ds)**2/z+abs(Du-dz*s*Ds/z)**2/(metric-abs(dz*s)**2/z)-3*abs(W)**2)
for c in [.99,1.,1.01]:
    for phase in [1,1j]:
        A,B=[2*potential(phase*h/np.sqrt(2),0j,c)/h**2 for h in (.002,.001)]
        m=(4*B-A)/3
        print('metric phase mass-squared',c,phase,m)
        assert abs(m-(1-c))<1.e-5
# Stability beyond quadratic order, allow U to relax at O(|s|^2).
for phase in (1,1j,np.exp(1j*pi/4)):
    for h in (.02,.01,.005):
        def coeff(x):
            return potential(h*phase,complex(*x)*h**2,1.)/h**4
        sol=minimize(coeff,[0.,0.],method='Powell',bounds=[(-4,4)]*2)
        print('exploratory quartic',phase,h,coeff([0.,0.]),sol.fun,sol.x)
for T in (.1,1,10):
    def pressure(sign):
        return -sign*quad(lambda x:x*x*np.log1p(-sign*exp(-hypot(x,1/T))),0,80,epsabs=1.e-13)[0]/(2*pi*pi)
    pb,pf=pressure(1),pressure(-1)
    print('T/m pressure/T^4 real boson, fermionic state, sum',T,pb,pf,pb+pf)
