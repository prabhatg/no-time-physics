from collections import Counter
from itertools import product
from math import prod
from z3 import Ints, Reals, Solver, unsat
def exclude(name,*conds):
    s=Solver()
    s.add(*conds)
    assert s.check()==unsat
    print(name,'unsat')
d,s,h,k,n=Ints('d s h k n')
b6=4*(6+d)+12*h+s-66
exclude('asymptotic freedom iff', (b6<0)!=(4*d+s+12*h<42))
exclude('independent complete triplets',d==k,s==2*k,b6!=6*(k+2*h-7))
exclude('five plus one preserves filters',0<=h,h<=1,3*d<=5,3*s<=10,b6>=0)
exclude('neutral spectators needed to lose sign',n>=0,d==6+n,s==2*d,h==0,n<1,b6>=0)
exclude('all old charged fields promoted',d==64+11+6,s==64+16+2+12,h==0,b6<=0)
u,t,b=Reals('u t b')
exclude('finite zero inverse with negative beta',u>0,t>0,b<=0,u-b*t==0)
for h in (0,1):
    for k in (0,1,5,6):
        beta=4*(6+k)+12*h+2*k-66
        assert beta==6*(k+2*h-7)
        print('partners groups b',h,k,beta//6)
def distributions(row):
    return Counter(sum(z) for z in product(*(range(r//3+1) for r in row)))
D=(64,11,5,1)
S=(64,16,68,2,10,2)
for h in (0,1):
    totals=Counter()
    for d,m in distributions(D).items():
        for s,r in distributions(S).items():
            b=4*(6+d)+12*h+s-66
            totals[(b>0)-(b<0)]+=m*r
    assert sum(totals.values())==prod(q//3+1 for q in D+S)
    print('partners negative zero positive total',h,*[totals[i] for i in (-1,0,1)],sum(totals.values()))
