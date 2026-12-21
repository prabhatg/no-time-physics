"""Exploratory ideal detector. Numerical convergence test, not certified quadrature."""
import numpy as np
from scipy.special import jv,roots_legendre
from scipy.interpolate import CubicSpline
from locus385 import R,P,B,D,lip
from math import sqrt,pi
Lset=[.025,.05,.1,.2,.4]
names=['cone','five','half','repair','entire','spring','pole']
def interp(f):
    ell=sqrt(6)*1.05/4
    # h_minus = negative part of Im K / (pi*s)
    s=(np.arange(512*4*f)+.5)/(4*f)
    def neg(x):
        d,e,g,_=lip(R(float(x)))
        return max(0,-float((d+e/50+3*g/100).imag)/(pi*ell*x))
    h=np.array([neg(x) for x in s])/(4*f)
    H=h.sum()
    A=(h/s).sum()
    print('h integrals',f,'%.8f %.8f'%(H,A))
    assert abs(H-.6916433)<.0004 and abs(A-.045397)<.00006
    t=P([0,1])
    b,d=B,D
    coeff=[]
    for j in range(3):
        coeff.append((b,d))
        b,d=t*b.derivative()+d,t*d.derivative()
    def k(x):
        if x>256:
            # H_5 = 8π·1.08/z² + O(z^−4) from the small-volume profile
            return (1-8*pi*1.08/x**2)/ell
        x=R(float(x))
        v=[b(x)+d(x)*x.log() for b,d in coeff]
        return float(v[0]+v[1]/50+3*v[2]/100)/ell
    lz=np.linspace(-12,16,900*f)
    z=np.exp(lz)
    y=np.array([k(x) for x in z])
    w=np.array([np.sum(h*x/(s+x)) for x in z])
    return CubicSpline(lz,z*(1/y-ell)),CubicSpline(lz,z*(1+A)*(1/(y+w)-1/(1/ell+H)))
def A(k):
    def prim(x):
        integral=1-jv(0,x)-2*jv(np.arange(2,121,2)[:,None],x).sum(axis=0)
        return x*jv(121,x)+120*integral
    return (prim(23*k)-prim(13*k))/k**2
def simulate(f):
    five,repair=interp(f)
    k=np.arange(2,110*f,.0625/f)
    rad=k*A(k)**2
    dist=np.array([.1647,.0521])[:,None]+np.array([0,.014,.028])[None,:]
    def window(w):
        return np.exp(-dist[:,:,None]*w)*np.expm1(-.054*w)*np.expm1(-.098*w)/(.054*.098*w**3)
    ref=window(k)@rad
    # Composite midpoint in vertical momentum. Project out all contact constants.
    p=np.arange(.5/f,1152*f,1/f)
    C=2/(pi*f)*np.cos((dist[:,:,None]+.076)*p)*np.sinc(.027*p/pi)*np.sinc(.049*p/pi)
    out=[]
    for L in Lset:
        results=np.zeros((7,2,3))
        for start in range(0,len(k),120):
            sl=slice(start,start+120)
            b=k[sl,None]**2+p**2
            z=b*L*L
            F=five(np.log(z))
            spring=(np.sqrt((z+1.25)**2-1)-z+.75)/1.5
            for i,v in enumerate([1,F,(1+F)/2,repair(np.log(z)),np.exp(-z*z),spring,1+z/(3*(1+z))]):
                results[i]+=C@(rad[sl]@(v/b))
        exact=ref+window(np.sqrt(k*k+1/L**2))@rad/3
        assert np.max(abs(results[0]/ref-1))<.00005
        assert np.max(abs(results[-1]/exact-1))<.00005
        out.append(results[:,1]/results[:,0])
    return np.array(out).transpose(1,0,2)
small=simulate(1)
rat=simulate(2)
print('largest absolute ratio change %.6f'%np.max(abs(small-rat)))
for j,name in enumerate(names):
    print(name,'central ratios',' '.join('%.5f'%x for x in rat[j,:,1]))
for i,d in [(1,0),(1,.05),(0,0),(2,0)]:
    r=rat[:,:,i]
    std=np.sqrt(.0395**2+d*d+r*r*(.0107**2+d*d))
    u=(1.7113-r*.808)/std
    prob=np.exp(-u*u/2)/std
    Z=prob.mean(axis=1)
    for j,name in enumerate(names):
        print(i,d,name,'best pull %.3f Z/Newton %.5g'%(min(abs(u[j])),Z[j]/Z[0]))
