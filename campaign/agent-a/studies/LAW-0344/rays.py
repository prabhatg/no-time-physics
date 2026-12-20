"""Null-line Jacobian, rooted resource bound and echo clocks/rulers, no bulk counts."""
import numpy as np
from math import cos, cosh, pi, exp, sqrt
from flint import arb,ctx
from scipy.integrate import quad
from scipy.optimize import brentq
ctx.prec=320
def fmt(*v):return ' '.join('%.10g'%x for x in v)
for g in ('.6','2','26'):
    C=arb(g).cosh();S=arb(g).sinh()
    for mu in (-1,0,1):
        D=C-mu*S
        ja=(C*D+(C*mu-S)*S)/(D**2)
        jz=C*(1+mu*S/D)-S*S/D
        assert abs(ja*jz*D**3-1)<arb('1e-37')
        print('rapidity mu coordinate_factor',g,mu,(ja*jz).str(10))
for u in [1,5,20]:
    print('parameter vertices',u,fmt(cosh(u)))
def integral(f):return quad(f,0,1,epsabs=1e-13,epsrel=1e-13)[0]
def F(b):
    z=.75*b
    series=1+z/3+z*z/12+z**3/60+z**4/360
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.exp(-b/4)*np.where(abs(z)<.001,series,2*(np.expm1(z)-z)/z**2)
def reader(N,kappa):
    b=np.log((N[:,2]+.5)/(N[:,0]+.5))/2
    L=np.sqrt(2*N[:,1]/kappa/F(b))
    z=b/4
    D=2*L*np.sinc(1j*z/pi).real
    return np.column_stack([D,L])
def W(x,B):return 1+.3*(cos(2*pi*x)-3/pi**2)+B*(cos(4*pi*x)-3/(4*pi**2))
B=brentq(lambda y:integral(lambda x:W(x,y)**.75)-W(0,y)**.25,-.4684,-.4682)
D=2*integral(lambda x:W(x,B)**.25);L=W(0,B)**.25
print('rival B D L flat duration and length errors',fmt(B,D,L,2/D-1,1/L-1))
assert 1/L-1>.065 and abs(2/D-1)<.05
rng=np.random.default_rng(34432)
for b in [0.,1.,-1.,2.,-2.,3.,None]:
    f=(lambda x:W(x,B)) if b is None else (lambda x:exp(b*x))
    q=np.array([2*integral(lambda x:(1-x)*f(k+x)**.75)/f(k+1)**.25 for k in (-2,0,2)])
    if b is not None:
        assert abs(q-F(np.array(b))*np.exp(b*np.array([-1,0,1]))).max()<1e-11
    else:assert abs(q-1).max()<1e-11
    truth=np.array([integral(lambda x:f(x)**.25+f(-x)**.25),f(0)**.25])
    N=rng.poisson(2048*q,(8192,3))
    v=reader(N,4096)
    e=v/truth-1
    rms=np.mean(e*e,axis=0)**.5
    ci=1.96*np.std(e*e,axis=0,ddof=1)/(2*np.sqrt(len(e))*rms)
    print('b gates D L rms ci95 p95 fails',b,fmt(*q,*truth,*rms,*ci,*np.quantile(abs(e),.95,axis=0)),*(abs(e)>.05).sum(0))
