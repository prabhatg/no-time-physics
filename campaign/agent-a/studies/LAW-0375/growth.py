"""Exact attempted-parent histories, their closure and a calibrated mark adversary."""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
p=Q(1,3)
def law(n,r):
    E=list((j,i) for i in range(n) for j in range(i))
    out=Counter()
    for seq in product([0,1],repeat=len(E)):
        anc=[0]*n
        for z,(j,i) in zip(seq,E):
            if z:anc[i]|=anc[j]|(1<<j)
        out[tuple(anc)]+=r**sum(seq)*(1-r)**(len(E)-sum(seq))
    assert sum(out.values())==1
    return out
def frac(d):
    n=len(next(iter(d)))
    return sum(sum(x.bit_count() for x in a)*v for a,v in d.items())/Q(n*(n-1),2)
def edges(a):
    return {(x,y):(p if x else 1-p)*(1+a*y*(x-p))/2 for x in (0,1) for y in (-1,1)}
for n in range(2,6):
    base=law(n,p)
    print(n,len(base),'baseline',frac(base))
    for a in [Q(0),Q(1,2),Q(1),Q(3,2)]:
        z=edges(a)
        assert min(z.values())>=0 and sum(z.values())==1
        r=sum(x*v for (x,y),v in z.items())
        assert r==p and sum(y*v for (x,y),v in z.items())==0
        assert law(n,r)==base
        cov=sum(x*y*v for (x,y),v in z.items())
        assert cov==a*p*(1-p)
        tilted=sum(x*(1+y*Q(1,2))*v for (x,y),v in z.items())
        assert tilted==p+cov/2
        ratio=frac(law(n,tilted))
        assert ratio>=frac(base)
        print('a',a,'cov',cov,'tilted p',tilted,'fraction',ratio,'R2',cov**2/(p*(1-p)))
assert min(edges(Q(151,100)).values())<0
# Orthogonal history tags preserve the bare path norm for all angles.
# Two arms, same roots of unity. Calibrate at zero source, intervene at one.
for k in (0,1,2):
    # U=diag(1,i^k) on two growth branches, measure return to |+>.
    amp=(1+1j**k)/2
    print('phase',k,'bare weights .5 .5, return',amp.real**2+amp.imag**2)
