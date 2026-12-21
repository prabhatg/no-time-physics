from math import exp,log,sqrt,pi
from flint import arb as R,ctx
ctx.prec=128
rows={int(x):(a,s,h) for x,a,s,h in (map(float,l.split()) for l in open('lee.tsv').readlines()[1:])}
for x,(a,s,h) in rows.items():
    print(x,'exclude',h<1/3,'LR %.7g'%exp((2*a-1/3)/6/s**2))
for i in [-1,0,1]:
    a=rows[56][2]+i*.0005;b=rows[63][2]+i*.0005
    for r in [56+7*(a-1/3)/(a-b),56*exp(log(63/56)*log(3*a)/log(a/b))]:
        print('sign contour',i,'pole %.6f half %.6f'%(r,r/2))
print('Kapner recasts %.5f %.5f'%(2400/5.7**2,.19732698/.0027))
import numpy as np
from scipy.special import jv,roots_legendre
def A(k):
    def prim(x):
        integral=1-jv(0,x)-2*jv(np.arange(2,121,2)[:,None],x).sum(axis=0)
        return x*jv(121,x)+120*integral
    return (prim(23*k)-prim(13*k))/k**2
from scipy.optimize import brentq
from scipy.special import roots_chebyu
from scipy.interpolate import PchipInterpolator
u,v,w=.562002588989,1.57077962955,.565813461845
mean=.96768751126
def calculate(f):
    k=np.arange(2,110*f,.0625/f)
    rad=k*A(k)**2*.0625/f*(2/(23**2-13**2))**2
    dist=np.array([.1647,.0521])[:,None]+np.array([0,.014,.028])[None,:]
    def analytic(m):
        z=np.sqrt(m*m+k*k)
        return (np.exp(-dist[:,:,None]*z)*np.expm1(-.054*z)*np.expm1(-.098*z)/(.054*.098*z**3))@rad
    y0=analytic(0)
    # Numerical table in physical mass, interpolated for speed
    x=np.arange(0,100.01,.08/f)
    W=PchipInterpolator(x,np.array([analytic(t) for t in x]))
    points,weights=roots_chebyu(60*f)
    masses=np.sqrt(1.25-points)
    ww=2*weights/(3*pi*masses**2)
    assert abs(sum(ww)-1/3)<1.e-13
    def band(L):return np.einsum('i,ijk->jk',ww,W(masses/L))
    def measure(T):
        q=T[1,1]/y0[0,1]
        return (.808*q-1.7113)/sqrt(.0395**2+(.0107*q)**2)
    def added(L):
        return W(1/L)/3,band(L),W(.5/L)/3
    for L in [.025,.05,.1,.2,.4]:
        vals=[t[1,1]/y0[1,1] for t in added(L)]
        assert vals[0]<vals[1]<vals[2]
        print('bracket %.0f'% (L*1000),*(f'{x:.7f}' for x in vals))
    for i in range(3):
        crossing=brentq(lambda L:measure(y0+added(L)[i])-1.96,.025,.4)
        print('anchor diagnostic um %.3f'%(crossing*1000))
    # Direct point force, independent of the annulus model
    for R0 in (10,20,40):
        def kernel(t):return (1+t*R0)*np.exp(-t*R0)
        old=(w*kernel(sqrt(u))+(1-w)*kernel(sqrt(v)))/3
        extra=.00031626706671594
        light=old*(1-3*extra)+extra*kernel(.5)
        print('R',R0,'band pair extra','%.8g %.8g %.8g'%(ww@kernel(masses),old,light))
for f in [1,2]:calculate(f)
