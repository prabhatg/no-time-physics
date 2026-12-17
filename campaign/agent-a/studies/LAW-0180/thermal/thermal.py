"""Infinite-volume energy of half-filled bands and a conditional two-branch photon completion."""
from math import pi, exp, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from numpy.polynomial.legendre import leggauss
import json
B0=pi**2/15
F0=7*pi**2/60
temps=[.005,.01,.02,.04,.08]
params=json.load(open('speeds.json'))
def continuum(z):
    return 2/pi**2*quad(lambda x:x*x*sqrt(x*x+z*z)*expit(-sqrt(x*x+z*z)),0,100,epsabs=1e-13)[0]
def cube(n,stag):
    # Largest component is x, two others are x*u, x*v.
    u,w=leggauss(n)
    u=(u+1)/2
    w=w/2
    cap=pi/2 if stag else pi
    b=np.array([0,.01,.04,.16,.64,cap])
    x=(b[:-1,None]+np.diff(b)[:,None]*u).reshape(-1,1,1)
    weight=(np.diff(b)[:,None]*w).reshape(-1,1,1)
    weights=3*x*x*weight*w[None,:,None]*w[None,None,:]/pi**3
    assert abs(weights.sum()-(cap/pi)**3)<1e-12
    k=[x,x*u[None,:,None],x*u[None,None,:]]
    return weights,sum(np.sin(q)**2 for q in k),sum(4*np.sin(q/2)**2 for q in k)
def direct(E,w,T,fermion):
    y=E/T
    if fermion:return ((E*w)*expit(-y)).sum()/T**4
    # stable Bose form at both ends
    return ((E*w)*np.exp(-y)/(-np.expm1(-y))).sum()/T**4
def low(m,c,T,b):
    # Share inside both |hat k|<=m/4 and omega<=m/4. Bound lattice Jacobian by extrema.
    cap=m/(4*max(c,1))
    low=quad(lambda x:x**3/np.expm1(x),0,c*cap/T,epsabs=1e-15)[0]/(pi*pi*c**3*b)
    return low,low/(1-cap*cap/4)**1.5
def scores(n):
    W,s,d=cube(n,False)
    W2,s2,_=cube(n,True)
    out=[]
    for kind,m,c in params:
        tastes=1 if kind=='W' else 2
        if tastes==1:
            Ef=np.sqrt(s+(m+d/2)**2)
            wt=W*4
        else:
            Ef=np.sqrt(s2+m*m)
            wt=W2*8
        Eg=c*np.sqrt(d)
        for T in temps:
            f=direct(Ef,wt,T,True)
            b=direct(Eg,W*2,T,False)
            out.append((f,b))
    return np.array(out)
if __name__=="__main__":
    coarse=scores(14)
    fine=scores(22)
    err=abs(fine-coarse)
    print('max absolute quadrature difference F %.4g B %.4g'%tuple(err.max(axis=0)))
    print('model m c T F/T4 gamma/T4 total two-speed one-speed one-massless corrected-two low-min low-max')
    for i,(f,b) in enumerate(fine):
        kind,m,c=params[i//len(temps)]
        T=temps[i%len(temps)]
        tastes=1 if kind=='W' else 2
        fm=continuum(m/T)*tastes
        print(kind,m,c,T,'%.10g %.10g %.10g %.10g %.10g %.10g %.10g %.10g %.10g'%(f,b,f+b,fm+B0/c**3,fm+B0,F0*tastes+B0,fm/(1+m if kind=="W" else 1)**1.5+B0/c**3,*low(m,c,T,b)))
        if T/c<.02:assert abs(b/(B0/c**3)-1)<.01
        if m==.1 and T==.005:assert f<1e-4
        if m==.001 and T==.02:assert abs(f/(tastes*F0)-1)<.02
    assert err.max()<1e-5
