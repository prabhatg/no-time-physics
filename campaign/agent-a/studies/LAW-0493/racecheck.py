"""Independent integer enumeration. No imports from the study."""
from itertools import product
from math import comb
from fractions import Fraction as Q
from collections import Counter


def four(period):
    # Pad all router words to length nine. Eight contacts would suffice
    # unless both contact counts are odd, in which case a ninth can be needed.
    routes=list(product((0,1),repeat=9))
    schedules=[tuple(t for i in range(4) for t in (1-x[i%period],x[i%period]))
               for x in product((0,1),repeat=period)]
    c=Counter()
    for a,b in product(schedules,repeat=2):
        for route in routes:
            h=[0,0]
            w=''
            for side in route:
                if (a,b)[side][h[side]]: w+=str(side)
                h[side]+=1
                if len(w)==4: break
            assert len(w)==4
            c[w]+=1
    return {w:Q(v,sum(c.values())) for w,v in c.items()}


def rare(k,repeat):
    # A B A^k. Condition on A's first, second, last thresholds and B's first two.
    out=Q()
    for z1,z2,zf,u1,u2 in product((0,1),repeat=5):
        t=2*k+1+(z1 if repeat else zf)
        a1,a2,b1,b2=1+z1,3+z2,1+u1,3+u2
        for x in range(a1,a2):
            for j in range(b2-b1):
                out+=Q(comb(x+b1-1,x)*comb(t-x+j-1,j),2**(t+b1+j+5))
    return out

p,q=four(4),four(2)
for n in range(1,5):
    total=0
    for w in product('01',repeat=n):
        a,b=[sum(v for k,v in model.items() if k.startswith(''.join(w))) for model in (p,q)]
        total+=abs(a-b)
    print('Length',n,'TV',total/2)
    assert total/2==(Q(39,2048) if n==4 else 0)
assert p['0101']==Q(811,8192) and q['0101']==Q(193,2048)
assert rare(2,False)==p['0100'] and rare(2,True)==q['0100']
for k in (2,7):
    print('A B A^%d fresh %s repeat %s'%(k,rare(k,False),rare(k,True)))
for num,den in [(8719485,16777216),(57435,131072)]:
    def tail(c):
        return Q(sum(comb(500,i)*num**i*(den-num)**(500-i) for i in range(c,501)),den**500)
    print('cutoff 245 %.8g, cutoff 244 %.8g'%(float(tail(245)),float(tail(244))))
    if num==57435: assert tail(245)<Q(1,80)<tail(244)
