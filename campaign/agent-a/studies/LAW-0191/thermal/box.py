"""Electrostatic QEDL test on a periodized 1s density, not a rediagonalized finite box."""
import numpy as np
from math import exp,pi,sqrt,asinh,ceil
from scipy.optimize import brentq
from scipy.special import erfc
from scipy.signal import fftconvolve

def shell(n):
    # cubic cutoff
    h=np.bincount(np.arange(-n,n+1)**2).astype(float)
    counts=np.rint(fftconvolve(fftconvolve(h,h),h)).astype(float)
    assert counts.sum()==(2*n+1)**3 and min(counts)==0
    return np.sqrt(np.arange(1,len(counts))),counts[1:]
def ewald(lam,n):
    u,c=shell(n)
    return 2*lam/sqrt(pi)+pi/lam**2-(c@(erfc(lam*u)/u+np.exp(-(pi*u/lam)**2)/(pi*u*u)))
z=ewald(sqrt(pi),5)
assert max(abs(z-ewald(l,10)) for l in [1,2,3])<1e-12
print('Madelung magnitude %.12f'%z)
def angle(R,K=4):
    u,c=shell(K)
    u*=R
    image=c@(np.exp(-2*u)*(1+1/u))
    return 2*(z/R-2*pi/R**3+image)
def outside(R):return exp(-R)*(1+R+.5*R*R)
def neutral(R):return angle(R)-2*z/R
def direct(R,u,c):return 2*(1-c@(1/(u**2*(1+(pi*u/R)**2)**2))/(pi*R))
R0=brentq(lambda x:outside(x)-.01,6,20)
R1=brentq(lambda x:angle(x)-.01,450,750)
R2=brentq(lambda x:neutral(x)+.01,6,20)
print('R at 1%% leakage, gap shift, neutral shift %.9f %.9f %.9f'%(R0,R1,R2))
print('R tail gap neutral correctedGap')
for R in [6,8,R0,10,R2,16,32,64,128,R1,640]:
    print('%.10g %.7g %.7g %.7g %.7g'%(R,outside(R),angle(R),neutral(R),neutral(R)+4*pi/R**3))
    assert abs(angle(R)-angle(R,7))<1e-12
for n in [128,256,512]:
    u,c=shell(n)
    err=max(abs(direct(R,u,c)-angle(R)) for R in (6,10,16))
    print('cubic direct sum',n,'max error %.6g'%err)
assert err<1e-6
print('m alpha Ltail Lgap Lneutral | (at Lgap) P200/M minEvenLabel(P/M>=.5) restSensitivity')
for m in (.1,.05,.025,.0125):
    M=2*asinh(m)
    for al in (1/32,1/16,1/8):
        a=2/(al*M)
        L=ceil(a*R1)
        p=4*pi/(M*L)
        # 1% upshift in speed at exact measured rest energy
        rest=2-al**2/4
        delta=.0201*p*p/(sqrt(rest**2+p*p)+sqrt(rest**2+1.0201*p*p))
        print(m,al,ceil(a*R0),L,ceil(a*R2),'%.9g'%p,2*ceil(.5/p),'%.7g'%delta)
