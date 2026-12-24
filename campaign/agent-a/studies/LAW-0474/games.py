"""Exact Z3 challenges with unrestricted real calibration, plus game controls."""
from fractions import Fraction as F
from itertools import product
import z3 as z
def check(label,expected,*args):
    solver=z.Solver()
    solver.add(*args)
    s=solver.check()
    assert s==expected,(label,s)
    print(label,s)
def R(a,b):return z.Q(a,b)
e,b,p,w=z.Reals('e b p w')
for n in range(1,13):
    planes=[2*(1+2*e)/3,R(2,3)+2*(1-2*e)/(3*(2*n-1)),4*(1-e)/3]
    # Each plane is checked against the projected feasible set.
    bound=[e>=0,e<=1,p==2*(1-e)/3-2*b,b+e>=0,(1-e)/3+b>=0,
           1+(2*n-3)*e+3*(2*n-1)*b>=0]
    check("envelope %d"%n,z.unsat,*bound,z.Or(*[p>u for u in planes],p>R(2,3)+R(1,3*n)))
    points=[(R(0,1),R(2,3)),(R(1,4*n),R(2*n+1,3*n)),(R(1,2),R(2,3)),(R(1,1),R(0,1))]
    for k in range(3):
        x,y=points[k];v,u=points[k+1]
        check("segment %d.%d"%(n,k),z.unsat,w>=0,w<=1,
              e==x*(1-w)+v*w,p==y*(1-w)+u*w,
              z.Or(p!=planes[k],*[p>t for t in planes]))
# Ternary neighbors. A flag at i can depend only on its two partners.
a=z.RealVector("a",27)
def entry(i,u):return a[9*i+3*u[(i+1)%3]+u[(i+2)%3]]
U=list(product(range(3),repeat=3))
base=[x>=0 for x in a]+[sum(entry(i,u) for i in range(3))<=1 for u in U]
obj=sum(entry(i,u) for u in U if len(set(u))==2 for i,x in enumerate(u) if u.count(x)==2)
check("ternary upper",z.unsat,*base,obj>12)
check("ternary listener",z.sat,*base,obj==12,*[a[i]==(R(1,3) if (i//3)%3!=i%3 else R(1,12)) for i in range(27)])
check("fixed calibration 1/16",z.unsat,w>=0,w<=1,R(3,4)==R(2,3)+w*(R(3,4)-R(2,3))/4)
check("ordered resource",z.sat,w==1,p==R(2,3),3*3*(p-R(2,3))!=w)
# Conditional fourth-party control is a reversible relabeling at every slot.
for n in range(1,5):
    for mask in range(2**n):
        assert sorted(x^mask for x in range(2**n))==list(range(2**n))
    print("four-party masks",2**n,"quarter score",F(2,3)+F(1,3*(2*n-1)))
# Check the cyclic one-use saturation on every deterministic local strategy.
def cyclic(u):
    out=[int(u[i-1]==1 and u[(i+1)%3]==0) for i in range(3)]
    assert sum(out)<=1
    return out
bits=list(product((0,1),repeat=3))
assert all(sum(cyclic(u)[i] for u in bits)==2 for i in range(3))
for t in product(range(4),repeat=3):
    assert sum(all(((t[i]>>f)&1)==u[i] for i,f in enumerate(cyclic(u))) for u in bits)==1
print("cyclic singleton: 64 unique fixed points")
