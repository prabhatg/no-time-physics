"""Integer Clifford identities, exact Casimir bounds and hopping certificate."""
import numpy as np
from itertools import combinations_with_replacement
from fractions import Fraction as F
from functools import reduce
from math import factorial

I=np.eye(32,dtype=np.int64)
gamma=[]
for j in range(5):
    a=np.zeros_like(I)
    for k in range(32):
        if (k>>j)&1==0:a[k|1<<j,k]=(-1)**((k&((1<<j)-1)).bit_count())
    gamma.extend([a+a.T,a-a.T])
# odd indices carry a suppressed factor i
C=reduce(np.matmul,gamma[1::2])
ix=[j for j in range(32) if j.bit_count()%2==0]
G=[]
for j,A in enumerate(gamma):
    M=(C@A)[np.ix_(ix,ix)]
    assert np.array_equal(M,M.T)
    Z=np.zeros_like(M)
    G.append(np.block([[Z,M],[(-1)**j*M.T,Z]]))
for j,A in enumerate(G):
    assert np.array_equal(A,(-1)**j*A.T)
    for i,B in enumerate(G):
        assert np.array_equal(A@B+B@A,2*(-1)**j*(i==j)*I)
print('Hermitian Clifford generators',len(G),'relations',len(G)**2)
# doubled weights, four times Casimir
def cas(n,w):
    return sum(a*(a+2*(n-2*j)) for j,a in enumerate(w,1))
f0=cas(11,[16,0,0,0,0])
vals=[(f0-cas(11,[16,0,0,0,0])+cas(10,[a,0,0,0,0]))//4 for a in range(0,17,2)]
print('extremal energy',-f0//4,'gaps in top irrep',vals)
others=[]
for r in range(2):
    for a in combinations_with_replacement(range(r,16,2),5):
        w=a[::-1]; u=w[1:]+(r,)
        b=cas(11,w)-cas(10,u)
        assert b==w[0]*(w[0]+18)-2*sum(w[1:])-r
        others.append(b)
assert f0==544 and min(vals[1:])==9 and max(others)==486
print('outer dominant weights',len(others),'other gap lower bound',F(f0-max(others),4))
# exp(2/5) upper bound by geometric remainder
x=F(2,5)
upper=sum(x**i/factorial(i) for i in range(4))+x**4/factorial(4)/(1-x/5)
assert upper<F(3,2)
eta=F(1,10)
K=6*32*F(1,1024)*F(3,2)*(1+2*eta)
assert 2*K/9<=eta
print('ratio t/g',F(1,1024),'weighted K/g',K,'ball image',2*K/9)
for V in (1,2,4,8,16,64,512):
    print('volume, atomic gap/g, moving gap/g lower',V,9,9-4*K)
