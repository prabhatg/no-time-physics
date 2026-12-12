"""Timelike stress response. Metric perturbation in its rest frame, mostly minus for gamma matrices."""
import numpy as np
from scipy.integrate import quad
from math import sqrt
I=np.eye(2);O=np.zeros_like(I)
g0=np.diag([1,1,-1,-1])
g=np.array([np.block([[O,s],[-s,O]]) for s in [np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]])
def spin2():
    pol=[np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
    for i,j in [(0,1),(0,2),(1,2)]:
        t=np.zeros((3,3));t[i,j]=t[j,i]=1/sqrt(2)
        pol.append(t)
    return pol
def direct(m):
    # Set invariant energy and interaction scale to one.
    E=.5;p=sqrt(E**2-m*m);k=np.array([0.,0.,p])
    a=E*g0-p*g[2]+m*np.eye(4);b=E*g0+p*g[2]-m*np.eye(4)
    def pol(sign):
        out=[]
        for i in range(3 if m else 2):
            e=np.eye(3)[i];e0=0.
            if i==2:e=e*E/m;e0=sign*p/m
            out.append((E*e-sign*k*e0,np.cross(sign*k,e),m*e))
        return out
    r=np.zeros(3)
    for t in spin2():
        d=np.einsum('i,ijk->jk',t@k,g)
        r[0]+=(2*k@t@k)**2
        r[1]+=2*np.trace(a@d@b@g0@d.conj().T@g0).real
        for h in pol(1):
            for j in pol(-1):
                r[2]+=(2*sum(l@t@y for l,y in zip(h,j)))**2
    return r/5*(2*p)*30
def weight(m):
    x=m*m;b=sqrt(max(1-4*x,0))
    return np.array([b**5,6*b**3*(1+8*x/3),b*(13+56*x+48*x*x) if m else 12.])
def dispersion(q):
    # spectral density proportional to s^2. Three derivatives remove contact terms up to q^4.
    def integrand(s,j):
        return s*s*weight(1/sqrt(s))[j]/(s+q*q)**4
    return [3*q*q*quad(integrand,4,np.inf,args=(j,),epsabs=1e-14,epsrel=1e-10)[0] for j in (0,1)]
if __name__=='__main__':
    for m in [0,.01,.1,.3,.49]:
        w=weight(m);u=direct(m);err=max(abs(u/w-1))
        print('mass ratio direct predicted error',m,u,w,err)
        assert err<1.e-8
    for q in [.1,1,10,100]:
        a,b=dispersion(q)
        print('Q/m scalar Dirac matched 4+Dirac',q,a,b,4*a+b)
