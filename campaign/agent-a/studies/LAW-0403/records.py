"""Exact bookkeeping and synthetic dimensionless checks. No data files."""
from fractions import Fraction as Q
import z3 as z
import sympy as sp
from math import exp,sqrt,expm1
from scipy.integrate import quad

def rule(name,*bad):
    s=z.Solver()
    s.add(*bad)
    r=s.check()
    print(name,r)
    assert r==z.unsat

# L, T, M. With no length besides R, the pure acceleration monomial is unique.
u,v,w,j= z.Reals('u v w j')
rule("dimensions c^u R^v",u+v==1,-u==-2,z.Or(u!=2,v!=-1))
rule("dimensions c^u H^v",u==1,-u-v==-2,z.Or(u!=1,v!=1))
rule("dimensionless b^u c^v R^w",u+v+w==0,-2*u-v==0,z.Or(v!=-2*u,w!=u))
# extra tidal/size invariant b*r/c² survives if a radius is available
b=(1,-2,0);c=(1,-1,0);R=(1,0,0);D=(2,-1,0)
assert all(B+L==2*C and 2*C-L==B and diff+C-2*L==B for B,C,L,diff in zip(b,c,R,D))
a,A,t,h,eta,k,p,m,g,s =z.Reals('a A t h eta k p m g s')
rule("unequal kinetic factor",A>0,k>0,eta>0,p>0,a*eta*p==k*A,a*p==A,k!=eta)
rule("equal thermal readings",p>0,a/p==A/p,a!=A)
rule("temperature excess",t*t==a*a+A*A,t==s+A,a*a!=s*s+2*A*s)
rule("two-source additivity fails",u>0,v>0,w*w==u*u+v*v,w==u+v)
rule("universal versus charge",m>0,j!=0,v!=0,g*m==m*a+j*v,g==a)
rule("binding energy",m>0,h>0,h<m,a!=0,(m-h)*g==m*a,g==a)
rule("partition cancellation",p>0,m>0,p*u/(p*m)!=u/m)
rule("centroid",p>0,m>0,p*u/(p*m)!=u/m)
rule("constant Lambda",v>0,h>0,h*h*u==v*v,t>=0,t*t==h*h*u,t!=v)
# Point forced rotation would require cosh x=1 with x nonzero.
rule("KMS cosine",p>1,p+1/p==2)
# Lens Weyl combination: light sees sum, slow motion sees first.
rule("lens ambiguity",u==v,w!=j,u+w==v+j)
# Potential Phi_b=(x²+2y²)/2 at (1,1): nonzero curl if nu' != 0.
rule("curl",p>0,v!=0,(-2*v+4*v)/p==0)
rule("point EG at deep scale differs at transition",p>2,(1-p**(-1))*2==1)
print("exact locked/EG ratio for same radius = 3/pi; coefficient",Q(6,2))
x,L,r,d,q=sp.symbols("x L r d q",positive=True)
U=sp.cosh((L-r)*x)/sp.cosh(L*x)
for f in [sp.exp(-r*x),U]:
    assert sp.simplify(sp.diff(f,r,2)-x*x*f)==0
    assert f.subs(r,0)==1
assert sp.diff(U,r).subs(r,L)==0
assert sp.limit((1-U.subs(r,1))/x**2,x,0)==L-sp.Rational(1,2)
# Deep limit and the mean exposure implied by the exact Laplace law.
assert sp.limit(x/(1-sp.exp(-x)),x,0)==1
assert sp.limit((1-sp.exp(-sp.sqrt(q)))/q,q,0,dir='+')==sp.oo
print('both backward equations, reflected boundary and deep coefficients pass')
# Directly average silence against the transformed first-passage law.
from math import pi
for y in [1e-6,.01,1.]:
    x=sqrt(y)
    # u=1/(2 sqrt(exposure))
    prob=quad(lambda u:2/sqrt(pi)*exp(-u*u-y/(4*u*u)),0,1,epsabs=1e-13,epsrel=1e-13)[0]
    prob+=quad(lambda u:2/sqrt(pi)*exp(-u*u-y/(4*u*u)),1,float('inf'),epsabs=1e-13,epsrel=1e-13)[0]
    assert abs(prob-exp(-x))<1e-12
    print("y, silence, cost lower bound, exact g/a*, reflected g/a* L=2 10 100")
    def value(l):
        # 1-cosh((L-1)x)/cosh(Lx)
        return y*(1+exp(-2*l*x))/(expm1(-x)*expm1(-(2*l-1)*x))
    print(*("%.9g"%t for t in [y,prob,-expm1(-x)/y,-y/expm1(-x),*[value(l) for l in [2,10,100]]]))
print("joint no-hit for equal unit sources: pooled, independent, covariance")
print("%.8f %.8f %.8f"%(exp(-sqrt(2)),exp(-2),exp(-sqrt(2))-exp(-2)))
