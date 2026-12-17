"""Exact perturbative coefficients and outward rounded dimensionless ratios."""
from fractions import Fraction as F
import sympy as s
import z3

t,L,B=s.symbols("eps L B")
D=4-2*t
a=1/t+1-L+B*t
exchange=(D-1)*(D-2)/(D-3)
raw=s.series(exchange*a**2-12*a/t,t,0,1).removeO().expand()
assert raw.coeff(t,-2)==-6 and raw.coeff(t,-1)==2
ms=raw.coeff(t,0)
pole=s.expand(ms-4*(1-L)*(4-3*L))
assert ms==6*L**2-16*L+18 and pole==2+12*L-6*L**2
print("before vacuum subtraction",raw)
print("fixed pole",pole)
for sign in [-1,1]:
 root=1+sign*2*s.sqrt(3)/3
 assert s.simplify(pole.subs(L,root))==0
 assert s.simplify(pole.diff(L).subs(L,root)**2)==192
print("finite roots, derivative squared 192")
def atan(y):
 v=sum((-1)**k*y**(2*k+1)/(2*k+1) for k in range(16))
 return v,v+y**33/33
a,b=atan(F(1,5)); c,d=atan(F(1,239))
pi0=16*a-4*d; pi1=16*b-4*c
assert 3<pi0<pi1<4 and pi1-pi0<F(1,10**21)
M=511000; alpha=F(1,137); de=F(16,10**6); rho=F(25,10**12); O=F(7,10)
H=F(7,10**11); A=F(136,139*10**18)
def show(name,x,y):
 assert 0<x<=y
 n=len(str(x.numerator))-len(str(x.denominator))-6
 u=F(10)**n
 print(name,'[',x//u,',',-(-y//u),'] x 10^',n)
def ratios(pi):
 K=M**4*alpha/(32*pi**3)
 R=K/rho
 return [K,K*de,R,R*de,(R*de/2)**2,3*O*R*de**2,2/R,H/R,
         R*A/H,10**48*de/(16*pi**2*rho),alpha/(8*pi),
         R/(4*pi/(9*alpha))]
low,high=ratios(pi1),ratios(pi0)
names=['K eV4','slope eV4','K/rho','slope/rho','epsilonV (value reset)','mass^2/H^2 linear inverse alpha',
       'max d_e abs if epsilonV <=1','max A per year for unit budget (local)','rate of V/rho per H (central)',
       'TeV cutoff slope/rho proxy','abs d_l/d_e to offset at leading order','slope vs LAW163 source']
for name,x,y in zip(names,low,high):show(name,min(x,y),max(x,y))
R0,R1=low[2],high[2]
assert R0*de>10**10 and R0*3*O*de**2>1
x=A/H
for n in range(5):
 r=x**(n+1)/(1-x)
 show('residual/rho through order '+str(n),R0*r,R1*r)
 assert (R0*r>1 if n<3 else R1*r<1)
def q(f):return z3.RealVal(str(f))
R,b,c,u=z3.Reals('R b c u')
def test(name,goal,*constraints):
 s=z3.SolverFor('QF_LRA')
 s.add(R>=q(R0),R<=q(R1),*constraints)
 result=s.check()
 assert result==goal
 print(name,result)
test('no c1, absolute epsilonV slope test',z3.unsat,b==R*q(de),b<=2,b>=-2)
test('null',z3.sat,b==R*0,b==0)
test('free c1 restores zero slope',z3.sat,b==R*q(de)+c,b==0)
test('constant + c1 do not remove curvature',z3.unsat,b==R*q(de)+c,b==0,u==3*q(O*de**2)*R,u<=1)
