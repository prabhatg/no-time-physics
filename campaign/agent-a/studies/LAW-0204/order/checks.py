from itertools import combinations
from z3 import Reals, Or, SolverFor, unsat, sat
x,y,a,b,c,d,h,j,t,q,m,p,L=Reals('x y a b c d h j t q m p L')
def check(name,*hyps,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*hyps)
    assert s.check()==expect
    print(name,expect)
# Coupled boosts preserve the order for strict timelike separations.
check('hyperbolic metric',c*c-d*d==1,(c*t+d*x)**2-(d*t+c*x)**2!=t*t-x*x)
check('time orientation',c>0,c*c-d*d==1,t*t>x*x,t>0,c*t+d*x<=0)
# Normalized occupancies h,j = joint past+future fractions.
for e in (2,4):
    check('radius unique '+str(e),x>=0,x<=1,y>=0,y<=1,
          (1-x*x)**(e//2)==(1-y*y)**(e//2),x!=y)
    check('normalized chain '+str(e),a>0,b>0,h>0,j>0,q>0,q**e*h==j,
          ((a*q)**e<=2**(e//2)*b**e)!=(a**e*j<=2**(e//2)*b**e*h))
    check('Poisson mean '+str(e),m>0,p>0,L>0,m*p**e==1,(p**e*L)*m!=L)
# Equal radial data do not determine angular separation without labels.
check('opposite directions',x>0,y>x,y<1,y-x!=y+x,expect=sat)
# Interior chain quantization for equally sized roles: a/b, b=1.
for k in [1]:
    assert all(not (162*k*k<=100*i*i<=242*k*k) for i in range(1,100))
    assert 100*100*100>242*k*k
print('no equally sized roles pass if denominator chain = 1')
