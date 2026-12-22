"""Exploratory physical audit. Dimensionless gate time and SI resource accounting."""
from math import pi,log,sqrt,sinh
from statistics import NormalDist
import numpy as np
from scipy.special import roots_legendre

def gate(n):
    # p=.5. Map the logarithmic side with x=.5+.5*t**4.
    t,w=roots_legendre(n)
    t=(1+t)/2
    w=w/2
    x=np.r_[t/2,.5+.5*t**4]
    v=np.r_[.5*w*log(2),2*w*t**3*(log(2)+4*np.log(t)-np.log1p(t**4))]
    assert abs(v.sum())<1e-12 and abs(v@x+1/8)<1e-12
    return x,v

def responses(n):
    x,v=gate(n)
    b=1+x[:,None]-x[None,:]
    f=lambda z:z*np.log(z)
    # Witness start 2 plus U, pump start V. U,V are zero or independent
    # uniforms across a unit interval. Integrate 1/(2+y-x+U-V).
    return np.array([2/pi*(v@k@v) for k in
       (1/(b+1),np.log1p(1/b),np.log1p(1/(b+1)),f(b+2)-2*f(b+1)+f(b))])

def emit(*args):
    print(' '.join(z if isinstance(z,str) else '%.9g'%z for z in args))

K=responses(384)
assert np.max(np.abs(K-responses(192)))<4e-13
emit('K point, broad pump, broad witness, both broad',*K)
A=2.31760123e-7
tp=5.391247e-44
c=299792458.
nu=c/1.064e-6
h=6.62607015e-34
T=1e3/c
N=10*T/(h*nu)
M=1e5
wo,wc=2*pi*nu,2*pi*4.29e14
unit=A*tp*T
z=NormalDist().inv_cdf(.95)+NormalDist().inv_cdf(.9)
emit('T N v_opt v_clock',T,N,unit*wo**2/5*pi**2/12,unit*wc**2/9*pi**2/12)
emit('Channel, rad/quantum, total rad, pairs, ideal years at 8T/pair')
for label,a,d,Q,n,m,j in [('o-c point',wo,wc,1/9,N,3/M,0),
        ('o-c',wo,wc,1/9,N,3/M,1),('o-o',wo,wo,1/5,N,1/N,3),
        ('c-c',wc,wc,1/9,M,3/M,0),('c-o',wc,wo,1/9,M,1/N,2)]:
    ph=a*d*unit*Q*K[j]
    delta=n*ph
    pairs=2*m*(z/delta)**2
    emit(label,ph,delta,pairs,pairs*8*T/31557600)
    if label=='o-o':
        emit('Equivalent displacement, impulse, gross displacement (1kg)',abs(c*delta/d),20*T/c,40*T*T/c)
for r in (2,4,10,3000):
    floor=1/(pi*sqrt(18)*(r-1)**1.5)
    emit('r and locality ceiling',r,floor)
    if r==4:
        for theta in (.1,1):
            u=pi*theta*(r-1)
            emit('theta and thermal ceiling',theta,floor*(u/sinh(u))**2)
