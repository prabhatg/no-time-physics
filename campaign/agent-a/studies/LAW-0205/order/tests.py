from z3 import Reals, SolverFor, unsat, sat
from sympy import symbols, integrate, Rational as R
def check(name,*args,expect=unsat):
    z=SolverFor('QF_NRA')
    z.add(*args)
    assert z.check()==expect
    print(name,expect)
t,x,m,L,v,r,o,b,h,k=Reals('t x m L v r o b h k')
check('threshold',t>0,x>0,o>0, (4*x<=t)!=(4*x/o**2<=t/o**2))
check('beta',t>0,x>0,o>0, 4*x/t!=4*(x/o**2)/(t/o**2))
check('exponent',t>0,L>0,o>0,t/L**2!=(t/o**2)/(L/o)**2)
check('rate-volume',t>0,o>0,v>0,r>0,(t/o**2)*r/o**2*v*o**4!=t*r*v)
check('fixed-probe',o**4>=2,v>0,r>0,h<=11,k>=9,v*r*h>=v*r*k*o**4)
check('free-probe',o>1,k>0,r>0,r==o**4*k,expect=sat)
check('positive cut',b>=0,b<=1,b**3*(5-2*b*b)<0)
# Rindler masks fit within the diamond. |t|<1.25/sqrt(15), x+.75<5/sqrt(15)
check('rindler',t>=0,t*t*15<=25/16,x>=-.5,(x+.75)**2*15<=25,x*x+.125>=(1-t)**2)
# Cross-section at axial coordinate x, lower tip at t=0.
x,t=symbols('x t')
a,d=R(74,100),R(98,100)
def lens(x0,x1,u,B):
    # base cone t^2-x^2, tag cone (1-t)^2-(x-B)^2
    cross=(1+2*B*x-B**2)/2
    area=integrate(t*t-x*x,(t,u,cross))+integrate((1-t)**2-(x-B)**2,(t,cross,1-(B-x) if B==d else 1-x+B))
    return 3*integrate(area,(x,x0,x1))
p=lens((d-1)/2,0,-x,d)+lens(0,(a+d)/2,x,d)+lens((a+d)/2,(1+a)/2,x,a)
A,B=[(1-v**2)**2/8 for v in (a,d)]
assert 0<p<B<A<1
print('A B both',A,B,p)
