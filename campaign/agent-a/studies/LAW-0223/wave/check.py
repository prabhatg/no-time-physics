from z3 import Reals, SolverFor, unsat
from flint import arb as A
import sympy as s
def check(name,*clauses):
    u=SolverFor('QF_NRA')
    u.add(*clauses)
    r=u.check()
    assert r==unsat
    print(name,r)
u,q,v,f,j,d,h,m,r,z,R=Reals("u q v f j d h m r z R")
check('deficit',u>0,2*u<=1,(3-2*u)**2*100>9*(10-u)**2*(1-u))
check('no joint match',j>0,m*2>3*j,2*j==1,m==3*j*j)
check('gain exceeds one',j>0,2*j<=1,m*2>3*j,m==3*j*j*d,d<=1)
check('positive ramp',d>1,d*(1-r)==1, (r<=0)|(r>=1))
check('causal rational identity',d>1,d*(1-r)==1,
      d*((1-r*z)-r*(1-z))!=1)
check('overshoot',j>0,v>j,v*R==1,(1-R*j)<=0)
check('stationary density ambiguity with unknown rate',q>0,r>0,h>0,v>0,q*h**4==v,
    q*(h*r)**4!=v*r**4)
# Formula for f and derivative of A(u)
u=s.Symbol('u',positive=True)
f=(1-u*u+2*u*s.log(u))/(1-u)**2
assert s.simplify(s.diff(f/(1-u),u)-(5-4*u-u*u+2*(1+2*u)*s.log(u))/(1-u)**4)==0
for k in range(1,5):
    d=s.Symbol('D')
    p=s.expand(d-(d-1)*(1-u)**k)
    assert p.subs(u,0)==1 and p.subs(u,1)==d
    print('filter',k,s.expand((p-d).cancel()/(1-u)).cancel())
print('q=.001 J lower', (A(3)/(A(2)*A.pi()*A('.001'))).sqrt()/(6*A.pi().sqrt()))
# Uniform common-vertex second-moment majorant on oracle and fitted panels
slope=A('1.161')
c=slope/(A.pi()*A(600).sqrt())
b=slope*A(2).sqrt()*8/15
assert c<A('.0151') and b<A('.876')
for q,minK in [(100,'66.3671875'),(400,'139.703125'),(1600,'288.734375')]:
    assert A.pi()*A(6*q).sqrt()/A(minK)<slope
check('common vertices denominator',z>=0,z*1000<=876,r>=0,r*10000<=151,500*((1-z)**2-r*z)<=1)
print('maximum c and cR',c,b)
