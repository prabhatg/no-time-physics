"""Formal arithmetic checks. Representation and topological premises are in theorems.md."""
import z3 as z
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd
from collections import Counter

def check(label,*conditions,want=z.unsat):
    s=z.Solver()
    s.set(timeout=15000)
    s.add(*conditions)
    ans=s.check()
    print(label,ans)
    assert ans==want

d,r,k,a,b,S,j=z.Ints('d r k a b S j')
base=[d>0,d%2==1,r%6==1]
check("unbounded shifted arithmetic",*base,r!=d,3*d*d+2*r*r<29)
check("root lattice parity",(a+b)%2==0,(3*a+2*b)%2==0,z.Or(a%2!=0,b%2!=0))
check("orbit floor",a>=2,b>=2,32*(3*a*a+2*b*b)+320*(2*(a-1)**2+a*a+2*b*b)<=10*S,S<512)
check("index at AF edge",S>=152,176-24-S>0)
check("center modulo unbroken",k%4!=0,(k+4*j)%4==0)
check("rank reduction with shared sign, k=2",k==2,(k+2)%4==0,4*3*2+2*35+8+1<176,want=z.sat)
check("Majorana with compensated VEV",(1+1+0)%4==0)
check("ordinary Yukawa",(1+1+2)%4!=0)
check("two internal holonomies squared", (1*2)%4==(2*2)%4)
check("sharp charge family",j>=0,d==6*j+5,r==6*j+7,(r-d)*(d+1)!=r+d)
check("no larger difference",d>0,k>=4,k*(d+1)<=k+2*d)
check("equality at two",*base,z.Abs(r-d)==2,2*(d+1)==z.Abs(r+d),d%6!=5)
# independent finite check of spinor weights, center phases and primitive charges
samples=Counter()
for D in range(1,32,2):
    for R in range(-35,38,6):
        if gcd(R,D)!=1: continue
        mult=Counter()
        for x in product((-1,1),repeat=5):
            if sum(v<0 for v in x)%2: continue
            q=Q(2*R*sum(x[:3])+3*D*sum(x[3:]),2)
            assert q.denominator==1 and sum(x)%4==1
            mult[q]+=1
        assert mult==Counter([R]*6+[-R-3*D]*3+[-R+3*D]*3+[-3*R]*2+[3*R+3*D,3*R-3*D])
        if D!=R:
            assert D!=abs(R)
            samples["shifted"]+=1
        else:
            samples["ordinary"]+=1
print("signed spinor checks",dict(samples))
for v,expected in [((3,3,3,1,1),320),((2,)*5,32),((1,1,2,2,2),320)]:
    orbit={tuple(a*b for a,b in zip(p,s)) for p in permutations(v) for s in product([-1,1],repeat=5)}
    cost=Q(sum(sum(x*x for x in w) for w in orbit),10)
    assert len(orbit)==expected
    print("signed orbit",v,len(orbit),"index contribution",cost)
for label,c in [("center",3704),("center+ten",3705),("extra reflection+ten",79),("external+ten",13)]:
    print(label,"S",c,"b0",Q(152-c,6))
