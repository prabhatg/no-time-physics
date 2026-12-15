from challenge import Integral
import numpy as np
from math import pi,acosh,cosh,exp
from scipy.special import k0
from scipy.integrate import quad
from scipy.optimize import brentq
from functools import lru_cache
K=1/(2*pi*pi)

def continuum(d,n):
    # Count integer image vectors per squared radius via d convolutions.
    a=np.bincount(np.arange(-n,n+1)**2)
    b=a
    for i in range(d-1):
        b=np.convolve(b,a)
    r=np.sqrt(np.arange(1,len(b)))
    return brentq(lambda x:2/pi**2*(b[1:]@k0(x*r))-K,.8,8)

def weights(L):
    i=np.arange(L//2+1)
    multiplicity=1+((i!=0)&(2*i!=L)).astype(int)
    return (2+np.cos(2*pi*i/L))/3, multiplicity/L

@lru_cache(None)
def box(m,L):
    b,w=weights(L)
    ww=np.outer(w,w).ravel()
    bb=.5*np.outer(b,b).ravel()
    total=0
    for bi,wi in zip(b,w):
        u=bi*bb
        c=(1.5+m*m)/u-2
        s=np.sqrt((c-1)*(c+1))
        r=(1/(c+s))**L
        total+=wi*(ww@(((1+r)/(1-r)*c/s+2*L*r/(1-r)**2)/(u*s)**2))
    return total

def independent_box(m,L):
    # Direct periodic four-momentum sum, using reflected frequency classes.
    b,w=weights(L)
    bb=1.5*np.outer(b,b).ravel()
    ww=np.outer(w,w).ravel()
    total=0
    for i,bi in enumerate(b):
        tmp=(1.5+m*m-bb[:,None]*bi*b[None,:])**(-2)
        total+=w[i]*(ww@(tmp@w))
    return total

def bracket(f,a,m):
    i=max(2,int(a/(2*m)))
    while f(i)<0:i+=1
    while i>1 and f(i-1)>0:i-=1
    assert f(i-1)<0<f(i)
    return i,f(i-1),f(i)

def study():
    A={d:continuum(d,22) for d in (1,4)}
    for d in (1,4):
        print('continuum',d,'%.9f refinement %.2g'%(A[d],abs(A[d]-continuum(d,14))))
    q=quad(lambda t:1/np.expm1(A[1]*cosh(t)),0,5,epsabs=1e-11)[0]
    assert abs(q-.125)<1e-9
    for m in (.1,.05,.025,.0125):
        I=Integral(36);J=Integral(24)
        u=m*m
        B=I.pair(u)(0)
        R=J.pair(u)(0)
        inv=B+K
        M=brentq(lambda y:I.pair(u)(y)-inv,0,2*acosh(1+2*u))
        b=bracket(lambda t:inv-I.static(u,t),A[1],m)
        c=bracket(lambda L:inv-box(m,L),A[4],m)
        direct=abs(box(m,c[0])-independent_box(m,c[0]))
        err=max(abs(R-B),*(abs(I.static(u,t)-J.static(u,t)) for t in [16,b[0],b[0]-1]))
        assert direct<1e-8 and err<1e-4
        print('m %.5g B0 %.9g M %.10g direct %.2g refine %.2g'%(m,B,M,direct,err))
        print('T* %d before %.8g after %.8g, L* %d before %.8g after %.8g'%(*b,*c))
        print('T inv mCharge recoveredM_naive recoveredM_corrected')
        for t in (16,32,64,128,256):
            P=I.static(u,t)
            therm=inv-P
            mCharge=np.sqrt(1.5+u-1.5)
            if therm<=0:
                print('%d %.8g %.6g reject reject'%(t,therm,mCharge))
                continue
            # measured static exchange susceptibility chi = P / (1-gP)
            chi=P/(1-P/inv)
            def infer(bubble):
                inferred=1/(1/bubble-1/chi)
                if inferred<=B:return float('nan')
                return brentq(lambda y:I.pair(u)(y)-inferred,0,2*acosh(1+2*u))
            correct=infer(P)
            assert abs(correct-M)<1e-9
            print('%d %.8g %.6g %.9g %.9g'%(t,therm,mCharge,infer(B),correct))
study()
