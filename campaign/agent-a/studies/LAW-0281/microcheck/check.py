from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import factorial, comb
from fractions import Fraction as F
from runpy import run_path
with redirect_stdout(StringIO()):
    block=run_path('../simplex/cell.py')
sign=block['sign']

# Each anchor has degree four and each leaf degree one. Thus the only
# matching second monomial uses the rest of the root and exact conjugate leaf bits.
for curved in [False,True]:
    V=block['action'](block['links'](curved))[0]
    result=[]
    for root in range(5):
        anchor=255<<(8*root)
        total=0
        for m,c in V.items():
            if (m&anchor).bit_count()!=4:continue
            n=anchor^(m&anchor)
            for i in range(5):
                if i==root:continue
                bitmask=(m>>(8*i))&255
                assert bitmask.bit_count()==1
                n|=((bitmask>>4)|((bitmask&15)<<4))<<(8*i)
            d=V.get(n,0)
            v=c*d*sign(m,n)
            mask=m|n
            for i in range(5):
                for j in range(4):
                    mass=17<<(8*i+j)
                    if mass&mask:continue
                    v*=sign(mask,mass)
                    mask|=mass
            assert mask==(1<<40)-1
            total+=v
        assert total.imag==0
        result.append(F(int(total.real),2*2880**2))
    print('curved',curved,'5 roots b',*result)
    assert all(v==F(8,25) for v in result)
# Signed basis cubature. In the real quaternion sum q_i appears at most
# quadratically after using |q_i|=1. Fix the first orientation by Haar rotation.
def times(a,b):
    out=Counter()
    for i,c in a.items():
        for j,d in b.items():
            k=tuple(x+y for x,y in zip(i,j))
            if max(k)<=2:out[k]+=c*d
    return out
tot=Counter()
for tail in product([1,2,3,4,-1,-2,-3,-4],repeat=3):
    dirs=(1,)+tail
    p=Counter({(0,0,0,0):1})
    for i,d in enumerate(dirs):
        for j,e in enumerate(dirs):
            if abs(d)==abs(e):
                p[tuple(int(k==i)+int(k==j) for k in range(4))]-=1 if d==e else -1
    tot.update(times(p,p))
sq=times(tot,tot)
coeff=[F(sq[(2,)*j+(0,)*(4-j)],512**2) for j in range(5)]
print('cubature square-free coefficients',*coeff)
r=[sum(comb(k,j)*coeff[j]*factorial(4-j)**2 for j in range(k+1))/factorial(4)**2 for k in range(5)]
print('five overlaps',*r)
assert r==[1,F(3,4),F(43,72),F(23,48),F(41,96)]
