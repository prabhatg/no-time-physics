"""Rational static infinite-lattice magnetic curvature bracket."""
from fractions import Fraction as F
from math import factorial,comb
from itertools import product
def area(n):
    ans=0
    for i in range(n//2+1):
        for j in range(n//2+1-i):
            k=n//2-i-j
            ans+=factorial(n)//(factorial(i)*factorial(j)*factorial(k))**2*i*j
    assert ans%3==0
    return ans//3
def brute(n):
    count=0
    for path in product(range(6),repeat=n):
        r=[0]*3
        A=0
        for t in path:
            q=(-1)**t
            if t//2==1:A+=r[0]*q
            r[t//2]+=q
        if r==[0]*3: count+=A*A
    return count
for n in [4,6]:
    assert area(n)==brute(n)
    print('length',n,'area-square sum',area(n))
C=F(635,4)+F(106,27)
N=512
def I(n): return F(comb(2*n-2,n-1),2*4**(n-1))
# Through n=100, bound all omitted terms including odd, with |area|<=n²
for r in map(F,['.01','.025','.05']):
    lo=hi=C*r**4
    for n in range(6,101,2):
        w=F(area(n),n)*I(n)*r**n
        lo+=w*N
        hi+=w*(N-2+2*2**n)
    tail=N*(12*r)**101*101**3/(1-12*r*F(102,101)**3)
    print('r',float(r),'relative lower %.9f upper %.9f tail %.8g'%(lo/(C*r**4),(hi+tail)/(C*r**4),tail/(C*r**4)))
    assert tail<r**4/F(100000)
