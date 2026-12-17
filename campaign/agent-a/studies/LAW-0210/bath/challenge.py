from risk import *
from z3 import Real, SolverFor, sat,unsat
import itertools
T=load("panel.csv")
R=[q for q in T if q['old']]
s=SolverFor('QF_NRA')
# Enforce simultaneous ideal-rate accuracy, exact common moment per row.
for j,q in enumerate(R):
    x=Real('F'+str(j));y=Real('N'+str(j))
    s.add(x>0,y>0,10**9*x>=q['lo150']*y,5*x<=11*y,5*x>=9*y)
assert s.check()==unsat
print('all old keys, any common nonnegative shape, 150 alone unsat')
x,y,h=map(Real,['x','y','h'])
s=SolverFor('QF_NRA');s.add(20*x==23,23*y==20,x*y==1,h==2*y,h<1.8)
assert s.check()==sat
print('frequency drift and changed bath witness',s.model().eval(h))
s.add(h>=1.8)
assert s.check()==unsat
print('jointly correct physical lapse unsat')
a,b=1,512
while b-a>1:
    m=(a+b)//2
    if rate(R,m)<A('.1'):b=m
    else:a=m
assert rate(R,a)>A('.1')>rate(R,b)
print('Chernoff certificate starts at',b,'x')
print('ceilings x1e9 for previous and new',ceil(rate(R,a)),ceil(rate(R,b)))
one=sum(q['far']==1 for q in R)
print('one-site rows',one,'joint cap x1e9 assuming independent rows',ceil(A('.848566704')**one))
