from math import *
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
def logratio(y,s,q):
    return -.5*((y-q)/s)**2
def structure(name,y,s,q,lo,hi):
    # Exact fixed and properly normalized uniform against the maximum likelihood.
    flexible=s*sqrt(2*pi)*(norm.cdf((hi-y)/s)-norm.cdf((lo-y)/s))/(hi-lo)
    print(name,"prediction pull logL_vs_peak logBF_vs_uniform",q,(q-y)/s,logratio(y,s,q),logratio(y,s,q)-log(flexible))
x=1.
s=hypot(1,x)
mr=s+.5/s
r=mr*197.3269804/938.27209
print("s MR radius, lambda y rms R",s,mr,r,64*pi*s/3*1000,sqrt(32*pi*s/3*1000),sqrt(s/sqrt(8-2/s**2)))
structure("axial",1.2754,.0013,1/3,0,2)
structure("radius",.84075,.00064,r,0,2)
structure("deuterium",.46,.22,.6*r*r,0,1)
structure("2026lattice",.312,.037,.6*r*r,0,1)
print("fit charge instead x rA2",brentq(lambda t:hypot(1,t)+.5/hypot(1,t)-.84075*938.27209/197.3269804,0,10),.6*.84075**2)
structure("electron g/2",1.00115965218059,1.3e-13,5/6,0,2)
d=3.86159268e-11/12
sigma=hypot(2.,.6)*1.e-30
print("electron EDM magnitude, limit multiple, best sign logLR, BF scaling",d,d/4.1e-30,
      logratio(-1.3e-30,sigma,-d)-logratio(-1.3e-30,sigma,0),sqrt(2*pi)*sigma/(4*d)*exp(.5*(1.3e-30/sigma)**2))
print("direct neutron trial e cm if d=e/12M and limit ratio",197.32698/939.565/12*1e-13,197.32698/939.565/12*1e-13/1.8e-26)
print("canonical R/width 10 range fm",r/20)
# Finite Euclidean paired determinant control. Anti-Hermitian hopping anticommutes with gamma5.
rng=np.random.default_rng(457)
for rep in range(32):
    a=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
    b=np.diag(np.linspace(-2,2,6))
    def D(p):return np.block([[b+1j*p*np.eye(6),a],[-a.conj().T,b-1j*p*np.eye(6)]])
    product=np.linalg.det(D(1))*np.linalg.det(D(-1))
    assert product.real>0 and abs(np.angle(product))<1e-12
print("32 paired determinants positive")
# Integrated orbital angular momentum and axial weight on analytic winding profiles.
from scipy.integrate import simpson
z=np.linspace(-8,8,4001)
rho=np.linspace(0,8,2001)
for n in [0,1,2]:
    U=np.exp(-z*z+.4*z)
    V=rho**(2*n)*np.exp(-rho*rho)
    area=2*pi*simpson(rho*V,x=rho)
    Q=area*simpson(U,x=z)
    J=area*simpson(n*U,x=z)
    assert abs(J-n*Q)<1e-10
    for a in [0,1,2]:
        h=.01
        weight=np.exp(-a*h*z)*U
        k=simpson((.2-z)*weight,x=z)/(2*h*simpson(weight,x=z))
        assert abs(k-a/4)<1e-10
        print("n Q J a k",n,Q,J,a,round(k+1e-14,8))
