from fractions import Fraction as F
from math import comb,prod
from flint import arb as A,ctx
from z3 import Solver,Reals,sat,unsat

ctx.prec=270
def dual(n):
    z=[F(1)+F(i,n-1) if n>1 else F(1) for i in range(n)]
    def p(x):return sum(comb(2*n,2*j)*(-x/2)**j for j in range(n+1))
    def Q(x):return prod(1+x/b for b in z)
    d=F(-1,2)**n*prod(z)
    a=[b*p(-b)*prod(u/(u-b) for u in z if u!=b) for b in z]
    # Degree n identity at n+1 distinct nonnegative points.
    for x in map(F,range(n+1)):
        assert p(x)/Q(x)==d+sum(u/(x+b) for b,u in zip(z,a))
    D=sum(u/b**2 for b,u in zip(z,a))
    B=sum(abs(u)/b**2 for b,u in zip(z,a))
    assert D==n*n-F(n,2)+sum(1/b for b in z)
    assert n*n<=D and B<=48**n
    return D,B,n
def nodes(n):
    ts=[A(0)]+[(1-(A(j)/n).cos_pi())/2 for j in range(1,n+1)]
    cs=[sum(1/t for t in ts[1:])]+[(-1)**j*(1 if j==n else 2)/ts[j] for j in range(1,n+1)]
    return ts,cs
def inside(ts,cs,tau):
    return -sum(c*t*2*(t.sqrt()*tau).bessel_j(1)/(t.sqrt()*tau) for t,c in zip(ts[1:],cs[1:]))
def run():
    cases=[dual(i) for i in range(1,22)]
    print('powers, witness degree, dual floor, upper degree, cost, two-pole floor, band error, timelike errors 1 and 8')
    for p in (2,4,8,16):
        e=F(1,10**p)
        floor,k=max((D-e*B,i) for D,B,i in cases)
        for n in range(1,101):
            t,c=nodes(n)
            error=prod(s/(1+s) for s in t[1:])
            if error < A(10)**(-p): break
        assert sum(abs(u) for u in c).contains(2*n*n) and sum(c).contains(0)
        assert (sum(s*u for s,u in zip(t,c))+1).contains(0)
        for z in (A(1),A(2),A(100)):
            actual=1-z**2*sum(u/(z+s) for s,u in zip(t,c))
            assert (actual-prod(s/(z+s) for s in t[1:])).contains(0)
        print(p,k,'%.8f'%floor,n,2*n*n,2*(10**p-1),error.str(10),*((1-inside(t,c,a)).str(10) for a in (1,8)))
    x,y,a=Reals('x y a')
    def check(name,*cond,expected=unsat):
        s=Solver();s.add(*cond);s.set(timeout=2000)
        status=s.check();print(name,status);assert status==expected
    # unit response at high frequency, both masses free, 1% relative at z=1
    check('two-field cost below 198',x>=0,y>x,a*(y-x)==1,100>=99*(1+x)*(1+y),2*a<198)
    check('two-field boundary',x==0,y>x,a*(y-x)==1,100>=99*(1+x)*(1+y),2*a==198,expected=sat)
    check('opposite readout sign',x>=0,y>x,a*(y-x)==1,a<0)
    check('one matched sample, held-out x10%',x==0,y==1,a*(y-x)==(1+x)*(1+y),
          40*a*(y-x)>11*(2+x)*(2+y),expected=sat)
    check('exact two matched samples',x>=0,y>x,a*(y-x)==(1+x)*(1+y),4*a*(y-x)==(2+x)*(2+y))
    check('self-channel zero wavefront nontrivial',x*x+y*y==0,x*x+y*y>0)
if __name__=='__main__':run()
