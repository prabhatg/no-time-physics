from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import chain
import sympy as S
from fractions import Fraction as F
from flint import arb as A,ctx
import z3 as z
ctx.prec=200
def show(*a):print(*(v.str(12) if isinstance(v,A) else v for v in a))
def check(name,goal,*rules):
    s=z.Solver();s.add(*rules);t=s.check()
    print(name,t);assert t==goal

# rank-one occupancy of a volume pair
M=chain.M.subs({chain.p:1,chain.q:1})
x=S.Symbol('t')
P=M.charpoly(x).as_expr()
show('M',M,'char',P)
def aa(n):
    return A(int(n.p))/int(n.q)
H=aa(M[0,0]+M[1,1])
C=aa(P.subs(x,0))
B=-aa(P.coeff(x))
def chi(y):return y**3-H*y**2-B*y+C
def diff(y):return 3*y*y-2*H*y-B
def isolate(lo,hi):
    lo=A(lo);hi=A(hi)
    a=chi(lo)
    assert a*chi(hi)<0
    for _ in range(140):
        mid=(lo+hi)/2
        out=a*chi(mid)
        if out>0:lo=mid
        else:assert out<0;hi=mid
    return lo.union(hi)
zm,zp,lam=[isolate(a,b) for a,b in [(-2,0),(0,1),(1,8)]]
b=A(8)/25;d=aa(M[1,0])
rho=b*d/diff(lam)
show('eigenvalues',zm,zp,lam,'density',rho)
roots=[zm/lam,zp/lam]
weights=[b*b*d*d/(diff(lam)*diff(t)) for t in (zm,zp)]
show('ratios',*roots,'residues',*weights)
assert weights[0]>0 and weights[1]<0 and -roots[0]>roots[1]
v={n:sum(w*r**n for w,r in zip(weights,roots)) for n in range(1,7)}
show('C1..6',*v.values())
assert (v[1]+rho**2).contains(0)
# finite trace closure of transfer, no projector formula
A0=(M*1875).applyfunc(int)
E=S.zeros(3);E[0,1]=600
N=96
den=(A0**N).trace()
r=(E*A0**(N-1)).trace()/den
errs=[abs(aa((E*A0**(n-1)*E*A0**(N-n-1)).trace()/den-r*r)-v[n]) for n in v]
assert all(e<A('1e-33') for e in errs)
print('N=96 trace absolute deviations <1e-33')
d1=v[1]*v[3]-v[2]**2
d2=v[2]*v[4]-v[3]**2
d3=v[2]*v[6]-v[4]**2
show('determinants',d1,d2,d3)
assert d1>0 and d2<0 and d3<0
for tol in ('1e-7','1e-10','1e-13','1e-16'):
    box={n:t+A(0,tol) for n,t in v.items()}
    if box[2]*box[6]-box[4]**2 <0 and box[2]*box[4]-box[3]**2 <0:
        print('both negative for independent absolute errors',tol)
        break
else:raise ArithmeticError
a,h,p,q=z.Reals('a h p q')
check('positive residues even determinant',z.unsat,a>0,h>0,p<0,q>0,-p>q,a*h*p*p*q*q*(p*p-q*q)**2<0)
check('opposite signs zero blocked determinant',z.unsat,a>0,h<0,p<0,q>0,-p>q,a*h*p*p*q*q*(p*p-q*q)**2>=0)
check('equal absolute alias',z.sat,a==1,h==-1,p==-q,q==z.Q(1,2),a*h*p*p*q*q*(p*p-q*q)**2==0)

# K=0 site occupation process. Real Markov alternatives.
def mat(g):
    return S.Matrix([[(2+g)/3,(1-g)/3],[2*(1-g)/3,(1+2*g)/3]])
u=S.Rational(1,2)
minus,plus=mat(-u),mat(u)
assert minus**2==plus**2
show('transition',minus,plus,'square',minus**2)
one=S.ones(3,3)/3
U=S.Matrix([1,-1,0]);V=S.Matrix([1,1,-2])
def triple(g):return one+g*U*U.T/2+V*V.T/24
assert triple(-u)**2==triple(u)**2 and min(triple(-u))>=0 and min(triple(u))>=0
for g in [-u,u]:
    mc=[(g**n+(u*u)**n)/2 for n in range(1,4)]
    show('control',g,*mc,'shift',mc[0]*mc[2]-mc[1]**2)
def prob(n):return F(1,9)+F(2,9)*F(-1,2)**n
err=F(1,1000)
assert all(abs(prob(j)-prob(6))>2*err for j in range(6))
assert abs(prob(6)-prob(8))>2*err
assert abs(prob(8)-F(1,9))<err
show('n=6',prob(6),'rival 8',prob(8),'difference',prob(6)-prob(8))
check('endpoints even sign',z.unsat,a*a==z.Q(1,4),a!=z.Q(1,2),a!=-z.Q(1,2))
check('silent subdivision',z.sat,a==-z.Q(1,2),h==1,a*h==a)
draws=2649160
assert 2*(-2*A(draws)/10**6).exp()<A('0.01')
print('99% Hoeffding single event budget',draws)
# Heat-bath time, both neighbors externally vacant. P(1,1)=4/9+2/9 exp(-gamma T)
target=A(17)/36
z0=-((9*(target+A(0,'0.001'))-4)/2).log()
assert abs(z0-A(8).log())<A('0.037')
show('joint',target,'gamma T',z0,'target',A(8).log(),'held fixed time',A(4)/9+A(2)/(9*64))
check('same normalized duration',z.sat,a==1,h==2,p==2,q==1,a*p==h*q)
check('independent stop',z.unsat,a>0,h==2*a,p>0,a*p==h*p)
