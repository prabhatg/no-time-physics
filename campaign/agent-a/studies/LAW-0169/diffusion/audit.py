"""Arb intervals for the benchmarks, real-polynomial challenges for the full search."""
from flint import arb as A, ctx
from z3 import Reals, SolverFor, unsat
ctx.prec=196
def show(name,*numbers):
 print(name,*[x.str(9) for x in numbers])
M=A('2.435e18'); hb=A('6.582119569e-25'); H=A('2.2e-18')
c=A(299792458); ell=1/M; m0=A('.9314941'); e=A('.00051099895')
nu=A('1e-11'); km=A('1e-61')
for m in (nu,nu*5):
 k=H*hb*m**2*(m/A('1e-13'))**(A(3)/2)
 show('KM m, k20, heating rate at k20, heating rate at k21',m,k,3*k/(hb*m**2),3*km/(hb*m**2))
for xi in (A('4.3e-35'),A('1.2453e-34')):
 k0=xi*hb*m0**2/3
 k1=xi*hb*nu**2/3
 show('xi, axis SI, k0, k0/k21, kNu, kNu/k21',xi,2*c*c*xi/3,k0,k0/km,k1,k1/km)
 assert k1<km<k0
# Full-search conditional example, x=ln2, y=ln(3/2)
t=A(1)/3; s=A(1)/4; cy=A(13)/12; sy=A(5)/12
z=(t*t+s*s+2*t*s*cy).sqrt()
cap=A(5)/3*s*sy/(t+s*cy+z)
show('combined time, cap depth parameter, conditional mean cosine',z,cap,(1-cap)/2)
assert z<1 and cap<1
# annulus
eta=A(62)/75
factor=(A(5)/3).gamma()*(16/(5*A.pi()))**(A(2)/3)/(6*eta)
show('coefficient for k, coefficient for heating, ell s',factor,3*factor,hb*ell)
for m in (nu,5*nu,e,m0):
 k=factor*m**3*(m/M)**(A(8)/3)
 xi=3*k/(hb*m*m)
 show('m GeV, k annulus at T=1/m, xi, axis SI',m,k,xi,2*c*c*xi/3)
for m,k in ((nu,km),(m0,A('1e-44')),(m0,m0**2*hb*A('1.2453e-34')/3)):
 ratio=(factor*m**2*M/k)**(A(3)/11)
 show('target m,k, leading minimum T/ell, T seconds',m,k,ratio,ratio*hb*ell)
# one-step large rapidity control
r=A(1)/2
show('P(rapidity > .5) at T=ell',(-A.pi()*15/64*((2*r).sinh()-2*r)).exp())
def check(name,*bad):
 sol=SolverFor('QF_NRA')
 sol.add(*bad)
 res=sol.check()
 print(name,res)
 assert res==unsat
a,b,x,y,C,S,R,Q,mu,v,U,V,K=Reals('a b x y C S R Q mu v U V K')
check('annulus disjoint',a>=1/2,b>=1/2,C>=1,x>0,x*x==a*a+b*b+2*a*b*C,x<1)
check('cap rationalization',x*x==a*a+b*b+2*a*b*C,C*C-S*S==1,(a+b*C-x)*(a+b*C+x)!=b*b*S*S)
check('no forward void',R>0,Q>0,mu>=0,b>0,S>0,a+b*C>x,R*(a+b*C)+Q*b*S*mu<R*x)
check('surviving directions',v>0,v<1,2*y==1-v,y<=0)
check('same k and rate',a>b,b>0,K>0,U>0,a*a*U==K,b*b*U==K)
check('positive energy',a>0,K>0,a*U==3*K,U<=0)
check('mean step',v>0,5*v*15*32==4*31*16,75*v!=62)
