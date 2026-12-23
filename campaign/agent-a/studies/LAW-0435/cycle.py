"""Two layers of a specified charged reference on a cycle. Direct finite checks."""
from itertools import product
from math import sqrt,prod,comb,fsum
from collections import Counter
import numpy as np
def law(m,n):
    H=Counter()
    for f in product(range(n+1),repeat=m):
        H[tuple(f[j-1]-f[j] for j in range(m))]+=prod(comb(n,t) for t in f)
    assert sum(H.values())==2**(n*m)
    return H
def exact(H,m,l,k):
    d=[0]*m;d[0]=-k;d[l]=k
    return fsum(sqrt(a*H[tuple(t+h for t,h in zip(q,d))]) for q,a in H.items())/sum(H.values())
def limits(m,n,l,k):
    def v(h):
        h=abs(h)
        return fsum(sqrt(comb(n,j)*comb(n,j+h)) for j in range(n-h+1))/2**n
    val=[v(c+k)**l*v(c)**(m-l) for c in range(-n,n+1)]
    return max(val),min(fsum(val),1.)
for m,n in [(5,1),(5,2),(5,3),(7,2),(9,2)]:
    H=law(m,n)
    for l in range(1,1+m//2):
        for k in [1,2]:
            lo,hi=limits(m,n,l,k)
            val=exact(H,m,l,k)
            assert lo-1e-11<=val<=hi+1e-11
            if k==2:print('exact m n L',m,n,l,'lower %.9f exact %.9f upper %.9f'%(lo,val,hi))
m=19
C=(2*np.eye(m)-np.roll(np.eye(m),1,0)-np.roll(np.eye(m),-1,0))/4
K=np.linalg.pinv(C,hermitian=True)
H=law(m,1)
for l in range(1,10):
    s=K[0,0]+K[l,l]-2*K[0,l]
    assert abs(s-4*l*(m-l)/m)<1.e-10
    # At one layer k=2 has only c=-1.
    lo,hi=limits(m,1,l,2)
    assert lo==hi==2**-19
    if l in (1,7):assert abs(exact(H,m,l,2)-lo)<1.e-12
    print('19 two layers L',l,'lower %.10f upper %.10f d2 %.8f'%(*limits(m,2,l,2),s))
assert limits(19,2,1,2)[0]>170*limits(19,2,7,2)[1]
print('ratio certified %.6f'%(limits(19,2,1,2)[0]/limits(19,2,7,2)[1]))
