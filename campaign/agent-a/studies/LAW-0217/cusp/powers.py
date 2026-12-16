from math import gcd
from fractions import Fraction as F
from itertools import combinations
import z3 as z
from flint import arb as A,ctx
ctx.prec=150
def solve(name,*forms,target=z.unsat):
    s=z.Solver()
    s.add(*forms)
    result=s.check()
    print(name,result)
    assert result==target
# Adjoint weights from wedge^2 of the defining representation
weights=[(1,0),(0,1),(0,0),(0,0),(0,-1),(-1,0)]
ad=[(x+u,y+v) for (x,y),(u,v) in combinations(weights,2)]
pos=[a for a in ad if a>(0,0)]
print('positive roots',sorted(pos))
assert tuple(map(sum,zip(*pos)))==(4,2)
t,u,q=z.Reals('t u q')
solve('balanced wall minimal threshold',t>=u,u>=0,t+u==1,4*t+2*u<3)
solve('single line below threshold',t==1,u==0,q<4,q*(t+u)>=4*t+2*u)
solve('balanced wall endpoint',t==u,u>0,3*(t+u)!=4*t+2*u)
# At most two translates on each signed fibre of a saturated neighbor set
x,b=z.Reals('x b')
solve('three consecutive lifts fit band',b>=1,b<=2,x>=1,x+2*b<=2)
solve('two consecutive lifts fit closed band',b>=1,b<=2,x>=1,x+b<=2,target=z.sat)
solve('two consecutive lifts fit open band',b>1,b<2,x>1,x+b<2)
# Packing control. Noncollinear null neighbors in a common cone must have
# Euclidean separation at least sqrt(1/2) after chart projection.
B,C,S=z.Reals('B C S')
solve('absolute squared chord below half',B>=1,C>=1,B<=2,C<=2,S>=0,S<z.Q(1,2),B*C*S>=2)
# Balanced plane and unbalanced line controls. Integer coordinates n,m
# are sent to B=n/R,C=0,y=(m/R,m/R,0,0) on balanced control.
print('R balanced count count/R^2 N^2/R^6 N^3/R^6 unbalanced')
for R in [16,32,64,128,256,512,1024,2048]:
    s=range(5*R//4,3*R//2)
    r=range(R//8,R//4)
    N=sum(gcd(n,m)==1 for n in s for m in r)
    L=sum(gcd(n,0)==1 for n in s)
    assert L==0 and N>0
    print(R,N,*[format(float(v),".10g") for v in (F(N,R**2),F(N**2,R**6),F(N**3,R**6))],L)
# Normalized rectangle integral from the limiting primitive fraction
v=6/(32*A.pi()**2)
print('limiting count/R^2',v.str(12),'limit cubed',(v**3).str(12))
# Primitive lattice lines, even all integer lifts, are pairwise null here.
# The gcd of 2x2 minors equals the saturation index.
for R in [16,32,64]:
    V=[(n,m) for n in range(5*R//4,3*R//2) for m in range(R//8,R//4) if gcd(n,m)==1]
    V.sort(key=lambda v:F(v[1],v[0]))
    D=[sum(abs(a*d-b*c)==1 for c,d in V[:i]) for i,(a,b) in enumerate(V)]
    assert max(D)<=2
    print('R N raw_rx_sum_sq saturated_rx_sum_sq max_saturated',R,len(V),sum(i*i for i in range(len(V))),sum(i*i for i in D),max(D))
