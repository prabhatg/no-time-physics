"""Finite angular projection. Real rates, two separate samples of equal Born count."""
import numpy as np
from math import log,pi
from numpy.polynomial.legendre import leggauss
import sympy as sp
Y=sp.Symbol('Y')
Z=Y*(1-Y)
edges=[sp.Rational(i,100) for i in [2,5,15,30,50]]
def row(n):
    f=sp.integrate(Z**n,Y)
    return [f.subs(Y,b)-f.subs(Y,a) for a,b in zip(edges,edges[1:])]
M=sp.Matrix([row(n) for n in (0,1,2,4)])
weights=M.inv()*sp.Matrix([1,0,0,0])
assert M*weights==sp.Matrix([1,0,0,0])
K=float((sp.Matrix([row(3)])*weights)[0])
print('weights',*['%.11f'%x for x in weights],'third %.12g'%K)
def integrate(n,contact=0,derivative=0):
    q,p=leggauss(n)
    w=(.5+.25*q)[:,None]
    u=1-w
    res=np.zeros((4,5))
    for k,a,b in zip(weights,edges,edges[1:]):
        y=float(a+b)/2+float(b-a)*q/2
        z=y*(1-y)
        # do not cancel propagator factors in quadrature
        s=w*y
        t=w-s
        F=(2+s-t)/(2*s)+(2+t-s)/(2*t)+1-2/w+contact*(1+w)
        B=u*w/(s*t)-2*u**2/w+contact*(w-1)
        D=u*(F**2+(derivative*w*(1/s-1/t)/2)**2)
        G=B**2+contact**2*z**2
        TD=u*(1+u**2)/w**2
        TG=(1+u**4)/w**2
        m=float(k)*z**2
        measure=2*w*p[:,None]*p*float(b-a)/8
        for i,v in enumerate([D,G,TD,TG]):
            for j,f in enumerate([1,m,m*m,abs(m),m*z]):
                res[i,j]+=np.sum(measure*f*v)
    return res
base=integrate(64)
assert np.max(abs(base-integrate(32)))<1e-9
print('density accepted mean second abs linear-efficiency-moment')
for name,row0 in zip(['D','G','TTD','TTG'],base):print(name,*['%.11f'%v for v in row0])
gamma=2*(log(3)-.75)
gap=11/192
for contact,d in [(0,0),(1,0),(-7,0),(0,1)]:
    a,b,c,e=integrate(48,contact,d)[:,1]
    assert max(abs(a-gamma-gap*(1+d*d)),abs(b-gamma),abs(c),abs(e))<1e-10
    print('couplings',contact,d,'%.12f %.12f %.12f'%(a,b,a-b))
for a in [1e-5,9.19128033389e-7]:
    r=4*(1-a/2)/a
    factor=a/(8*pi)*(1e6/1.22089e19)**2
    noise=sum(base[:2,2])+r*sum(base[2:,2])
    fake=gap/(r*abs(base[2,4]))
    worst=gap/(r*sum(base[2:,3]))
    N=25*noise/(factor*gap**2)
    print('a, prefactor, joint residual, SNR5 equal N, worst relative, linear D slope')
    excess=base[0,1]-base[1,1]+r*(base[2,1]-base[3,1])
    print('%.12g %.10e %.10g %.8e %.9g %.9g'%(a,factor,excess,N,worst,fake))
    assert abs(excess-gap)<1e-8
    # mass term integrated on full acceptance. fixed massless normalization.
    for m in [.001,.01,.02,.05]:
        assert m*m < .02*.98*.25
        bias=r*4*(1-4*m*m)*m**4*log(3)/gap
        print('mass and tensor bias relative %.3g %.9g'%(m,bias))
print('weighted null',0.)
# Post-forecast subtraction of the tensor mass leakage. Does not correct scalar mass effects.
r,v=leggauss(64)
w=.5+r/4
H=w-1/(2*log(3))
residual=np.sum(v*H/w)/4
target=np.sum(v*H*w*(1-w))/8
assert abs(residual)<1e-13 and abs(target-gap*(.5-1/(2*log(3))))<1e-14
print('mass-null moment integral H/w %.8f signal %.12f'%(abs(residual),target))
