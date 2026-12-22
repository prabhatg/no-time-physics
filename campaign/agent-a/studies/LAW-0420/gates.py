"""Conserved stress in a continuum of pulses, support-lock.md. No observations."""
import numpy as np
from scipy.special import erfc,roots_legendre,roots_laguerre
from pathlib import Path
from math import pi,sqrt,log
def fmt(*xs):return ' '.join(x if isinstance(x,str) else '%.11g'%x for x in xs)
def quadrature(a,b,n):
    t,w=roots_legendre(n)
    return a+(b-a)*(.5+.5*t),w*(b-a)*.5
def spectrum(t,n):
    if t=='box':m,g=quadrature(.3,3.7,n)
    else:m,g=np.array([float(t)]),np.ones(1)
    return m,g/np.dot(g,(1+m/2)*np.exp(-m/2))
def filters(order):
    t,w=quadrature(log(.005),log(1.e6),order)
    p=np.exp(t)
    A=(1+2*p)/4*erfc(.5/np.sqrt(p))-np.sqrt(p/(4*pi))*np.exp(-.25/p)
    assert np.min(A)>0
    z,b=quadrature(0.,10.,2*order)
    u=z[None,:]/np.sqrt(p[:,None])
    Q=4*np.sinc(u/pi)**2-np.sinc(u/(2*pi))**2
    R=b*Q**2*np.exp(-z*z)/np.sqrt(p[:,None])
    J=R.sum(axis=1)
    J4=(R*u**4).sum(axis=1)
    return p,w*A*p,J,J4
def simulate(n):
    p,w,J,J4=filters(n)
    z,b=roots_laguerre(6)
    print('order, gate squared norm',n,fmt(w@(1/(p*J))))
    print('mr predicted absolute_error H_crosscheck density_only')
    for row in Path('static420.log').read_text().splitlines()[1:]:
        t=row.split()[0]
        m,g=spectrum(t,n//2)
        # For each applied filter use axial momentum and x²=m²+axial²+v/p
        # as independent integration coordinates. Full trace multiplier x²-axial².
        X=p[:,None]*m**2
        B=g*np.exp(-X)/p[:,None]
        raw=np.zeros_like(p)
        for v,dv in zip(z,b):
            raw+=dv*J*np.sum(B*(m**2+v/p[:,None])**2,axis=1)
        density=J4*B.sum(axis=1)
        H=raw/J
        H0=(np.exp(-X)*(2+2*X+X*X)@g)/(p**3)
        target=np.dot((1+m)*np.exp(-m),g)
        delta=abs(w@H-target)
        check=w@np.abs(H-H0)
        print(t,fmt(w@H,delta if delta>1.e-12 else '<1e-12',check if check>1.e-12 else '<1e-12',w@(density/J)))
        assert delta<.0001 and check<1.e-12
if __name__=='__main__':
    for n in [128,256]:simulate(n)
