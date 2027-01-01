"""Free link-reflection test. Exact 12^4 certificate, then Fourier and pole/cut checks."""
from fractions import Fraction as F
from math import isqrt, sqrt, pi, sin, cos, acosh, exp
from scipy.integrate import quad
import numpy as np

# Rational closed intervals. Only isqrt rounds and both directions are enclosed.
def box(x):
    return x if isinstance(x,I) else I(x)

class I:
    def __init__(self,a,b=None):
        self.lo=F(a)
        self.hi=F(a if b is None else b)
        assert self.lo<=self.hi
    def __add__(self,y):
        y=box(y)
        return I(self.lo+y.lo,self.hi+y.hi)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return box(y)+(-self)
    def __mul__(self,y):
        y=box(y)
        vals=[x*z for x in (self.lo,self.hi) for z in (y.lo,y.hi)]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=box(y)
        assert y.lo>0
        return self*I(1/y.hi,1/y.lo)
    def root(self):
        d=2**88
        assert self.lo>=0
        return I(F(isqrt(int(d*d*self.lo)),d),F(1+isqrt(int(d*d*self.hi)),d))
    def bounds(self):
        d=10**9
        return (self.lo*d).__floor__(), (self.hi*d).__ceil__()

r2,r6=I(2).root(),I(6).root()
cs=[(r6+r2)/4,r2/2,(r6-r2)/4]
cs=cs+[-c for c in cs]
def certify(m,s):
    a,b=1+m/2,1-m/2
    C=[I(0) for i in range(3)]
    for c in cs:
        R=(2-c).root()
        H=b*(1-c*c)/((R if s else 1)*((a*a+b*b)*R+2*a*b*(F(1,2)-c)))
        C=[v+H*U/6 for v,U in zip(C,[1,2*c,4*c*c-1])]
    f,g,h=C
    det=f*h-g*g
    assert f.lo>0 and (det.hi<0 if s else det.lo>0)
    test=f/4-g+h
    if m==F(1,10) and s==1:
        assert test.hi<F(-4,1000)
    print('mass',m,'power',s,'C123',*(v.bounds() for v in C),'det',det.bounds(),'test',test.bounds())
print('12^4 rational enclosures in billionths')
for m in map(F,('0','1/10','1')):
    for power in (0,1):
        certify(m,power)

# Fourier midpoint versus independent contour with change of variable y=sqrt(z-2).
# For intermediate powers use y=t^2 to remove the endpoint half-power.
def check(m,s):
    a,b=1+m/2,1-m/2
    K=a*a+b*b
    k=2*a*b/K
    r=3*k/(1+sqrt(1+6*k*k))
    # r=k(z0-1/2), z0=2-r^2
    z0=2-r*r
    x0=exp(-acosh(z0))
    Z=b/(K*r**s*(k+.5/r))
    assert z0>1 and abs(r-k*(z0-.5))<1e-14
    def cut(t,n):
        y=t*t
        u=-k*(1.5+y*y)
        z=2+y*y
        value=(y*cos(pi*s/2)+u*sin(pi*s/2))/(u*u+y*y)
        return 4*t**(3-2*s)*b/(pi*K)*value*exp(-n*acosh(z))
    ts=pi*(2*np.arange(1024)+1)/1024
    R=np.sqrt(2-np.cos(ts))
    C=[]
    for n in range(1,12):
        c=np.mean(np.sin(ts*n)*b*np.sin(ts)/(K*R**s*(R+k*(.5-np.cos(ts)))))
        w,e=quad(cut,0,np.inf,args=(n,),epsabs=1e-14,epsrel=1e-12)
        assert abs(Z*x0**n+w-c)<3e-13
        C.append(c)
    filtered=[C[i+2]-2*x0*C[i+1]+x0*x0*C[i] for i in range(0,9,2)]
    if s==0: assert min(filtered)>0
    if s>0: assert filtered[-1]<0
    print('m',m,'power',s,'pole x %.9f'%x0,'filtered',*(format(x,'.7g') for x in filtered))
print('infinite time, filtered at offsets 0 to 4')
for m in (0.,.1,1.):
    for s in (0.,.25,.5,1.):
        check(m,s)
