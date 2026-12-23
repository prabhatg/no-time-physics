"""Exact real reductions and explicit witnesses, not a continuum field proof."""
from z3 import *
def check(name,expected,*conditions):
    solver=Solver()
    solver.set(timeout=5000)
    solver.add(*conditions)
    answer=solver.check()
    assert answer==expected,(name,answer)
    print(name,answer)
a,b,d,h,k,x,y,z,p,q,u,v,r,s,L,R,t=Reals('a b d h k x y z p q u v r s L R t')
# Any coefficients pass zero overlap. A current atom tests individual gradients.
check('disjoint-free',sat,a==1,25*b==16,h==0,h*(a*p*u+b*q*v)==0,a!=b)
check('no-common-shift',unsat,a==1,25*b==16,t==a,t==b)
check('cyclic',unsat,x==y+z,y==z+x,z==x+y,Or(x!=0,y!=0,z!=0))
check('mixed-hessian',unsat,h!=0,a*h==b*h,a!=b)
# Matrices diag(16,25) and [[17,2],[2,26]] are Hess V at (0,0) and (1,1).
check('two-probes',unsat,9*d==0,2*(a-b)+9*d==0,Or(a!=b,d!=0))
check('rotated-decoupled',sat,a==1,b==1,2*d==1,a==b,d!=0)
check('curved-target',unsat,k!=0,2*d*k==0,(a-b)*k==0,Or(a!=b,d!=0))
check('common-fail-swap',unsat,k!=0,(a-b)*k==(b-a)*k,a!=b)
check('zero-total-same-pair',sat,a==1,25*b==16,a*(5-5)==b*(5-5),a!=b)
check('diagonal-unfixed',sat,a==1,b==1,2*d==1,a*b>d*d,a+b+2*d!=2)
check('no-grain',sat,L==1,R==2,L>0,R>0,3*L<4*L,3*R<4*R,L!=R)
check('gap-independent',sat,h==1,k==1,t==2,k*k<2*h*h,t*t>2*h*h)
check('wedge-current',unsat,(u+k*(u*s-v*r)*s)*r+(v-k*(u*s-v*r)*r)*s!=u*r+v*s)
check('pump-split',sat,25*k==9,v==1,25*x==16,x==1-k*v*v,0<x,x<1)
check('decision',unsat,100*b>=-3,100*b<=3,100*x>=36,Or(100*(x+b)<33,100*b>3))
check('second-harmonic',unsat,x<1,(x-1)/5==0)
check('positive-inverse',unsat,a>0,b>0,a*b>d*d,a*s*s+2*d*s*t+b*t*t<0)
