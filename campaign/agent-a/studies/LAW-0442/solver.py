"""Exact polynomial coefficients. Variables are real, independent wave-vector monomials."""
from itertools import product
from z3 import *
def check(name,result,*claims,show=()):
    sl=Solver();sl.set(timeout=12000)
    sl.add(*claims)
    r=sl.check()
    print(name,r,*(sl.model().eval(x) for x in show if r==sat))
    assert r==result
a,b,l,x,y,z,g,d,e=Reals('a b l x y z g d e')
check('kinetic-closure',unsat,a>0,2*a*(2*l-1)==0,2*l!=1)
check('source-closure',unsat,g-d==0,e-2*a*d==0,e!=2*a*g)
check('connected',unsat,x==y,y==z,x!=z)
check('separate-charge',sat,x==1,y==2,z==0,(x-y)*z==0,show=[x,y])
check('faster-tensor',sat,a==1,b==4,l==Q(1,2),a*b>1,show=[a,b,l])
check('alpha-if-silent',unsat,2-4*x==0,2*x!=1)
check('trace-active',unsat,g>0,-2*g>=0)
# F_ij = a k^2 J_ij + b k^2 Iij tr J + d Iij kJk + e kikj tr J + g (ki Jjk+kj Jik)
trans=[a+g==0,b+e==0,d+g==0]
trace=[a+3*b+e==0,3*d+2*g==0]
check('quadratic-TT',unsat,*trans,*trace,a!=0)
# Self-adjoint implies d=e. The transverse trace eigenvalue a+2b must then be -a.
check('quadratic-passive',unsat,*trans,d==e,a>0,a+2*b>=0)
def monos(n):
    return [m for m in product(range(n+1),repeat=3) if sum(m)==n]
for n in range(4):
    h={(i,j,m):Real('h%d%d%s'%(i,j,m)) for i in range(3) for j in range(i,3) for m in monos(n)}
    constraints=[sum(h[i,i,m] for i in range(3))==0 for m in monos(n)]
    for j in range(3):
        for m in monos(n+1):
            constraints.append(sum(h[min(i,j),max(i,j),tuple(a-int(t==i) for t,a in enumerate(m))]
                                  for i in range(3) if m[i])==0)
    check('TT-row-degree-%d'%n,unsat if n<3 else sat,*constraints,Or(*[v!=0 for v in h.values()]))
check('minimal-degree-for-factor',unsat,Int('degree')>=3,2*Int('degree')<6)
check('front',unsat,x>0,y>0,y*y==1+x,y<=1)
check('cut',unsat,b>=-Q(1,20),x>=Q(3,10),x+b<Q(1,4))
check('odds',unsat,y>0,x>100*y,x/y<=100)
# u=x, B=b, rho=y, tr stress=z, current squared=d, sigma:sigma=e
check('instantaneous-cancellation',unsat,
      e-z*z/2+x*(y*z-2*d)+x*x*y*y/2+(b-x)*(y*z-2*d+(x+b)*y*y/2)
      !=e-z*z/2+b*(y*z-2*d)+b*b*y*y/2)
