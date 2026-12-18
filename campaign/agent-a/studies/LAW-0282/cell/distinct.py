from itertools import product, permutations
from fractions import Fraction as Q
import numpy as np
from cell import block,basis,eps,g,HH,ab
# four matrices at each epsilon index.
H=np.zeros((64,4,4))
for j,(e,d) in enumerate(ab):
    H[:,e,d]=np.array(HH)[:,j]
    H[:,d,e]=-H[:,e,d]
P=np.array([block(u,v) for u,v in product(basis,repeat=2)])
# 4*M gives an integer matrix
M=np.einsum('aed,aij->edij',H,P)/16
def integral(m):
    assert np.allclose(m,m.real.astype(int)+1j*m.imag.astype(int),rtol=0,atol=0)
integral(M)
C=np.einsum('abcd,bij,edjk->aecik',eps,g,M).reshape(16,4,4,4)
GG=np.array(g)
def dag(x):return x.conj().swapaxes(-2,-1)
# coeff(t4) for T^2 and T*t_i*t_j
orders=np.zeros((16,16))
orders2=np.zeros((16,16,4,4))
for a,e,b,d in product(range(4),repeat=4):
    for perm in permutations((a,e,b,d)):
        i,j,k,l=perm
        if k==l:
            orders2[4*a+e,4*b+d,i,j]+=1
            if i==j:orders[4*a+e,4*b+d]+=1
# C[A,c] W dag(C[B,h]) ≡ X2, X3=γ[c] W γ[h]
L=B=0
for c,h in product(range(4),repeat=2):
    X=(C[:,None,None,c]@P@dag(C[None,:,None,h]))
    Y=GG[c]@P@GG[h]
    L+=np.einsum("abwxy,wyx,ab->",X,dag(Y),orders,optimize=True)
    G=GG[:,None,None]@Y@GG[None,:,None]
    B+=np.einsum("abwxy,jiwyx,abij->",X,G,orders2,optimize=True)
integral(np.array([L,B]))
assert L.imag==B.imag==0
print('distinct pieces',L,B)
result=Q(4*int((L-4*B).real),64*16*120**2*30**2)
print('distinct per',result,'Z total',Q(1408,375)+30*result,'ln Z total',-Q(10112,375)+30*result)
assert result==Q(4,1875) and Q(1408,375)+30*result==Q(1432,375)
