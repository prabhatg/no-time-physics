from flint import arb as A,ctx
from z3 import Reals,SolverFor,And,Or,Not,unsat,sat
import numpy as np
from scipy.integrate import quad
from math import sqrt,exp,log
import sympy as s
ctx.prec=160
def z(label,p,expect=unsat):
    q=SolverFor('QF_NRA')
    q.add(p)
    assert q.check()==expect
    print(label,expect)
a,b,r,w,x,y,t,g,j,k=Reals('a b r w x y t g j k')
z('unit shell calibration',And(a>0,b>0,a*a==2,b*(a-1)==1,b!=1+a))
z('same endpoints under projective gauge',And(a>0,b>0,r>0,w>0,x==a*r,y*r==b,x*y!=a*b))
z('ratio threshold',And(x>0,y>0,1000*y>=1021*x,99<=100*k*x,100*k*y<=101))
z('no fixed one-percent fit',And(x>0,y>0,x*x==5*y*y,99<=100*k*y,100*k*x<=101))
z('projective ambiguity',And(x>0,y>0,r==2,x==r*y,x!=y),sat)
z('cdf gap',And(x>0,x<1,t>0,t<1,g>0,j==2*t*t*(1-t)*g,
                  x*(1-x)*2*t*k==j,k<=0))
z('empirical inverse stability',And(t>0,j>=t,k>=t,g>=0,-g<=j-k,j-k<=g,
       Or(t*t*(j-k)>g*j*k,t*t*(k-j)>g*j*k)))
z('count-noise window',And(a>=0,a<=1,b>=0,b<=1,x>0,(a-b)**2<=x*x,
       y>=0,r>=0,y*y==a,r*r==b,(y-r)**2>x))
# Kernel determinant for rows 2..5. E Z^2k and n^k are common row factors.
from math import factorial
M=s.Matrix([[s.Rational((-1)**(i-j),factorial(i-j)*factorial(j)) if i>=j else 0 for j in range(4)] for i in range(2,6)])
print('analytic determinant',M.det())
assert M.det()!=0
# Integrated weak normalization in flat space, not a Monte Carlo
for m in [2,8,32,128,512]:
    v=sum((A(i)+A(1)/2).gamma()/A(i).fac() for i in range(m,2*m))/(2*(A(2).sqrt()-1)*A(m).sqrt())
    print('flat radial m factor and passes 1%',m,v.str(13),abs(v-1)<A(1)/100)
# Checks in the smooth model. x is known to the evaluator. Form J
# from two independent cumulative integrals. Use a nonsingular high
# precision direct substitution for endpoint factors.
import mpmath as mp
mp.mp.dps=44
for profile in ('linear','perturbed'):
 for D in [.25,.5,.75]:
    def h(x):
        v=D*x
        return (1+v)**4 if profile=='linear' else ((1+v*v/2)/(1+v))**4
    def R(f):return mp.quad(f,[0,1])
    W=R(lambda t:6*t*(1-t)*h(t))
    F=lambda x:x**2*R(lambda t:6*t*(1-t)*h(x*t))/W
    G=lambda x:R(lambda t:6*x*x*t*(1-x*t)*h(x*t))/W
    def diff(x):
        u=mp.sqrt(F(x))
        du=(G(x)-u*u)/(2*u*x*(1-x))
        return 1/(x*(1-x))-du/(u*(1-u))
    # Fixed Gauss panel with refinement
    def I(n):
        t,w=np.polynomial.legendre.leggauss(n)
        return sum(mp.mpf(float(v))/2*diff((mp.mpf(float(u))+1)/2) for u,v in zip(t,w))
    i=I(20);ii=I(40)
    assert abs(ii-i)<1e-11
    # Tail T(t) evaluated directly in x with the true F
    d=mp.mpf('1e-6')
    cutoff=mp.findroot(lambda x:F(x)-(1-d)**2,(1-d,1))
    K=mp.quad(lambda x:6*x*(1-x)*h(x)/W*(1-(1-d)/mp.sqrt(F(x)))**2,[cutoff,1])/d**4
    estimate=(2*K*mp.exp(2*ii))**mp.mpf('.25')
    target=(h(0)*h(mp.mpf(1))/W**2)**mp.mpf('.25')
    assert abs(estimate/target-1)<1e-4
    print(profile,D,'target, reconstruction, error',*(mp.nstr(x,11) for x in [target,estimate,estimate/target-1]))
