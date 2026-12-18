"""Absolute enclosure of a signed polynomial. No probability model for curvature."""
from fractions import Fraction as F
from itertools import product,combinations
from math import factorial as fac,prod
from collections import Counter
from flint import arb,ctx
ctx.prec=130
def ar(x):return arb(x.numerator)/x.denominator
pairs=list(combinations(range(4),2))
def viable(seq):
    return all(t%2==0 for t in Counter(seq).values()) and all(sum(i in p for p in seq)==2 for i in range(4))
keep=[s for s in product(pairs,repeat=4) if viable(s)]
assert len(keep)==18 and all(sorted(Counter(s).values())==[2,2] for s in keep)
print('four curvature ordered class choices',len(keep),'of',6**4)
V,R=F(24,120),F(48,30)
for tight in [False,True]:
 print('mixed radial bound',tight)
 for n,G in [(4,68319313920),(8,4126865529514466304)]:
    P=F(G,75**n)
    print('n',n,'anchor',P)
    co=Counter()
    for j in range(1,n+1):
        r=4*j
        for z in range(j+1):
            for y in range((r-4*z)//2+1):
                x=r-4*z-2*y
                if x%2:continue
                a=n-j-x//2
                o=3*n-a-x-y-z
                if min(a,o)<0:continue
                multinomial=fac(3*n)//prod(map(fac,[a,x,y,z,o]))
                facets=16**(a+x+y+3*z)
                chords=18 if j==1 else 6**r
                cost=F(4**(4*n)*multinomial*facets*chords,75**a)
                cost*=(F(16,75) if tight else V*R*2**6)**x*(R**2*2**4/2)**y*(R**4*(2**8 if j==1 else 8**4)/24)**z
                co[j]+=cost
                if j==1:print(' VV VR RR RRRR',a,x,y,z,'absolute budget',cost)
    assert set(co)==set(range(1,n+1))
    for j,c in sorted(co.items()):print(' k^',4*j,'budget',c)
    def loss(q):return sum(co[j]*F(1,2**(4*j*q)) for j in co)
    q=next(q for q in range(80) if loss(q)<P)
    assert q<=30 and loss(q-1)>=P
    u=next(u for u in range(300) if F(258048**(4*n),2**(4*u))+loss(q)<P)
    err=F(258048**(4*n),2**(4*u))+loss(q)
    assert ar(P)-ar(err)>0
    print(' q',q,'previous budget/anchor',ar(loss(q-1)/P).str(9),'new budget/anchor',ar(loss(q)/P).str(9))
    print(' limiting bounds',ar(P-loss(q)).str(12),ar(P+loss(q)).str(12))
    print(' finite t >= 2^',u,'bounds',ar(P-err).str(12),ar(P+err).str(12))
    print(' common twist costs',[(N,str(-(arb(1)).log())) for N in [4,8,16,32,64,128]])
print('line scale',(1/(arb(5)/4).log()).str(15),'strip',(1/(arb(76)/55).log()).str(15))
