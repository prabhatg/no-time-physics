"""Gauge-covariance control and mean magnetic and static responses in 3+1."""
import numpy as np
import sympy as S
from scipy.special import roots_legendre
from scipy.integrate import quad
from math import sqrt,pi,exp

alpha=pi/24
j=1/(2*pi*sqrt(6))

def finite():
    # Artificial order. Two links enter node 3 from 1 and 2, then 3 -> 4.
    # Node 0 is below 1 and 2, giving a diamond with a common outgoing tail.
    L=S.zeros(5)
    for a,b,x in [(1,0,1),(2,0,S.I),(3,1,-S.I),(3,2,-1),(4,3,-1)]:
        L[a,b]=x
    K=3*L
    for i in [1,2]:
        K[4,i]=-4*L[4,3]*L[3,i]
    assert K[3,0]==0
    Q=S.diag(1,S.I,-1,-S.I,1)
    def dress(B):return B*(S.eye(5)+B/7).inv()
    X=dress(K)
    assert dress(Q*K*Q.H)==Q*X*Q.H
    P=K.applyfunc(abs)
    P[4,1]=P[4,2]=-4
    assert dress(Q*P*Q.H)==Q*dress(P)*Q.H
    h=S.diag(3,1,0,-2,-3)
    dK=S.I*(h*K-K*h)
    A=(S.eye(5)+K/7).inv()
    assert A*dK*A==S.I*(h*X-X*h)
    assert (S.diag(1,1,-2)/(2*S.sqrt(3)))**2==S.diag(1,1,4)/12
    print('exact finite covariance, pure gauge control, linear Ward identity passed',X[4,0])

def w(p,b):
    s=alpha*p*p
    return np.exp(-s)*(1 if b==1 else 3-4*s)

def ratio(h,b,N):
    # p=x², q=y². Suppress regions p or q>24 in transformed integration.
    z,wt=roots_legendre(N)
    z=(z+1)/2
    wt=wt/2
    top=1/h;cut=sqrt(24)
    cuts=sorted(set([0.,min(top,cut)]+([top-cut] if 0<top-cut<cut else [])))
    ans=0.
    for l,r in zip(cuts,cuts[1:]):
        x=(r-(r-l)*z**2)[:,None]
        wx=(2*(r-l)*z*wt)[:,None]
        ymax=np.minimum(cut,top-x)
        y=ymax*(1-z**2)
        wy=2*ymax*z*wt
        D=(1-h*h*(x+y)**2)*(1-h*h*(x-y)**2)
        ans+=np.sum(wx*wy*4*x*y*w(x*x,b)*w(y*y,b)*np.maximum(D,0)**1.5)
    return ans/6

def direct(h,b,N):
    z,wt=roots_legendre(N)
    u=(z[:,None]+1)/2
    v=(1-u)*(z+1)/2
    return np.sum((wt[:,None]*wt)*(1-u)/4*(1-u-v)**4*w(u*(1-v)/h**2,b)*w(v*(1-u)/h**2,b))/(6*h**4)

def V(x):
    v,e=quad(lambda u:exp(-alpha*u*u)*(1/(x*x+u)**.5+u/(x*x+u)**1.5),0,24,epsabs=1e-13,epsrel=2e-13,points=[x*x] if x*x<24 else None)
    v0,e0=quad(lambda u:exp(-alpha*u*u)*(3-4*alpha*u*u)/(x*x+u)**.5,0,24,epsabs=1e-13,epsrel=2e-13,points=[x*x] if x*x<24 else None)
    assert abs(v-v0)<2e-11 and e+e0<2e-11
    return v*j/2
finite()
print('axis B² unit scalar %.12g SU3 trace %.12g' %(-1/(192*pi),-1/(1152*pi)))
for b in (1,2):
    print('weight',b,'ell/T,ratio,Δratio/h², quadrature |Δ|')
    for i in range(1,8):
        h=2.**(-i)
        y=ratio(h,b,128)
        q=abs(y-ratio(h,b,64))
        if i<=3: q=max(q,abs(y-direct(h,b,192)))
        print('%.8g %.12g %.10g %.3g'%(h,y,(y-1)/h**2,q))
        assert q<1e-9
        if i==6 and b==2:
            assert abs(y-1)<.005
            assert abs((y-1)/h**2/(72/(pi*sqrt(6)))-1)<.01
print('r/ell ell*V 4*pi*r*V')
for x in (.01,.1,1,10,100):
    v=V(x)
    print(x,'%.11g %.11g'%(v,4*pi*x*v))
