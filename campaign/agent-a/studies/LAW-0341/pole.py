"""Acb proof of an unstable simple zero, with a uniform positive mass interval."""
from flint import arb, acb, ctx
from math import factorial,comb
ctx.prec=240
pi=arb.pi()
alpha=pi/24
N=120
J=20
c=acb(arb('-25.38404131011269985394345897913829248821954'),
      arb('3.79522481694363568539899736725116107310300'))
assert c.imag>1 and abs(c)+1<28 and abs(c)>24
def weight(n):
    x=arb(n+2)/2
    return pi/2*x.gamma()/(alpha**x*4**n*factorial(n)*factorial(n+1))
def term(n):
    x=arb(n+2)/2
    P=-arb(n+1)*n*(n-1)/6
    dP=-arb((n+1)*n+n*(n-1)+(n+1)*(n-1))/3
    a=(dP+(x.digamma()-alpha.log())*P)/4-(arb(2).log()+(arb(n+1).digamma()+arb(n+2).digamma())/2)*P
    v=weight(n)
    return a*v,P*v/2
def major(n):
    return weight(n)*28**n*10*(n+2)**4
# The analytic two-step ratio of this majorant is <1/1000 for n>=120.
assert 49*2/alpha/(N+1)**3<arb('0.001')
tail=(major(N)+major(N+1))*1000/999
a=[acb(0) for _ in range(J+1)]
b=[acb(0) for _ in range(J+1)]
large=arb(1)+tail
for n in range(N):
    v,w=term(n)
    large+=(abs(v)+8*abs(w))*28**n
    for j in range(min(n,J)+1):
        z=comb(n,j)*c**(n-j)
        a[j]+=v*z;b[j]+=w*z
L=[c.log()]+[(-1)**(n+1)/(n*c**n) for n in range(1,J+1)]
A=[int(n==0)-a[n]-sum(b[j]*L[n-j] for j in range(n+1)) for n in range(J+1)]
print('tail on unit disk',tail.str(9),'sup denominator',large.str(9))
print('truncated A0',A[0].str(8),'truncated A1',A[1].str(18))
assert tail<arb('1e-80')
# Use truncated linear term as Rouche comparator, all other contributions in the remainder.
for rr,MM in [('1e-32','0'),('.05','.008')]:
    r=arb(rr)
    resid=abs(A[0])+arb(MM)+sum(abs(A[j])*r**j for j in range(2,J+1))+tail/(1-r)+large*r**(J+1)/(1-r)
    linear=abs(A[1])*r
    assert resid<linear
    print('radius',rr,'mass shift at most',MM,'residual bound',resid.str(10),'linear',linear.str(10))
    root=acb(c.real+arb(0,r),c.imag+arb(0,r))
    delta=r/(2*(abs(c)-r).sqrt())
    p=c.sqrt()+acb(arb(0,delta),arb(0,delta))
    assert p.real>arb('.3') and p.imag>4
    print('root rectangle',root.str(27),'Laplace pole',p.str(27))
