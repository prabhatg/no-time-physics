"""Exact real and rational arithmetic. The analytical Gaussian envelope is an input."""
from z3 import *
from math import comb
from fractions import Fraction as F
def check(label,expected,*cs,show=()):
    s=Solver()
    s.set(timeout=15000)
    s.add(*cs)
    r=s.check()
    print(label,r,*(str(s.model().eval(x)) for x in show if r==sat))
    assert r==expected
def exact(x):return Q(x.numerator,x.denominator)
def p(d,n):
    b=comb(2*n,n)
    if d==1:return F(b,4**n)
    if d==2:return F(b*b,16**n)
    return F(sum(b*comb(n,i)**2*comb(2*i,i) for i in range(n+1)),36**n)
for d,n in [(1,3),(2,19)]:
    s=exact(sum(p(d,k) for k in range(1,n)))
    check('crossing'+str(d),unsat,Or(s>=1,s+exact(p(d,n))<1))
s=exact(sum(p(3,k) for k in range(1,33)))
t,u,v,x,y,z=Reals('t u v x y z')
check('tail-pi-below-355/113',unsat,t>=0,t*t<=16*(3*Q(355,113))**3/(4**6*32),s+t>=Q(754536,1000000))
check('stay',unsat,u>=s,3*(1+u)/2-1<=1)
check('two-reversals',unsat,x==Q(2,3),y>=x*x,x+y<1)
check('cubic-volume',unsat,1+6*x+6*x*(x-1)+8*x*(x-1)*(x-2)/6 != (4*x**3+6*x**2+8*x+3)/3)
# radial harmonic power and finite nonzero low-frequency exponent
d=Int('d')
check('radial-Green',unsat,d>=3,x==2-d,x*(x+d-2)!=0)
check('inverse-and-phase',unsat,d>=3,Or(2-d==-1,d-3==0),d!=3)
# Solve each column by Kirchhoff equations on the four-terminal witness
k=[[Real('k%d%d'%(i,j)) for j in range(4)] for i in range(4)]
g=[(0,1,10),(0,2,10),(1,3,90),(2,3,90)]
eq=[Sum([(k[i][j]-k[a+b-i][j])/r for a,b,r in g if i in (a,b)])+
    (k[i][j] if i==0 else 0)==int(i==j) for i in range(4) for j in range(4)]
obs=[k[1][2],k[1][3],k[2][3]]
a,b,c=obs
check('passive-counterexample',sat,*eq,b*c>a*(b+c),show=obs)
check('triangle',unsat,*eq,b*c<=a*(b+c))
check('log-product',unsat,x>=0,y>=0,z>=x*y,t>=0,u>=0,v>=t*u,z*v<x*t*y*u)
check('two-outlet-Gram',unsat,(x*x+y*y)*(u*u+v*v)-(x*u+y*v)**2!=(x*v-y*u)**2)
check('equal-static-other-drain',sat,x==1,y==1,u==0,v==1,x*x+u*u==1,y*y+v*v!=1,show=[x,y,u,v])
check('scalar-splitting',unsat,x>=0,y>=0,z>=0,x+y+z==1,(x+y+z)*Q(171,1000)>=1)
check('test-margin',unsat,x>=-Q(1,25),x<=Q(1,25),Or(Q(1,5)-x<Q(16,100),Q(2,5)+x-Q(1,5)<Q(16,100)))
