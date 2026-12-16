from itertools import product
from flint import arb,ctx
from fractions import Fraction as F
ctx.prec=192
def ticks(x):
    return int((10**12*x).floor().unique_fmpz())
Q=(1,)*6+(-4,)*3+(2,)*3+(-3,)*2+(6,0)
assert sum(Q)==sum(q**3 for q in Q)==0
assert sum(q**3 for q in Q[:12])==-162
assert sum(abs(q) for q in Q)*64*4*3//4<7000
assert 3*(2*F(27,48)+4*F(9,8))<20
for q,x in product(Q,range(4)):
    assert (q*((x+1)%4)-q*x-q)%4==0
for n,g in product(range(4),range(2)):
    assert sum((n+a+b)%2==g for a,b in product(range(2),repeat=2))==2
print('theta in sixths of 2pi, active doubles, ground multiplicity floor per parity, line flux, rank-two flux')
tot=0
for j in product(range(6),repeat=3):
    occ=[(q,k) for q in Q[12:-1] for k in product(range(4),repeat=3)
         if all((6*a+q*b)%24==0 for a,b in zip(k,j))]
    assert len(occ)==(3 if all(a%2==0 for a in j) else 1)
    m=sum(1 if q>0 else -1 for q,k in occ)
    print(*j,len(occ),2*4**len(occ),m,2*m)
    tot+=m
    for q,k in occ:
        # Exact signed displacement in units of 1/100 along +x in momentum
        assert abs(q*F(4,100*abs(q))/4)==F(1,100)
assert tot==162
print('total per reduced line',tot,'per fixed-parity rank two',2*tot)
a=arb(1)/100
lam=a.sin()
W=1-a.cos()
assert 1000*lam>9 and W>0 and 20000*W<1
for tag,center,b in [('single',lam,1),('neutral pair',2*lam,2)]:
    floor=1-b*(W/lam)**2-(b*1000*W)**2
    assert 100*floor>98
    print(tag,'center, conservative weight floor ticks 1e-12',ticks(center),ticks(floor))
