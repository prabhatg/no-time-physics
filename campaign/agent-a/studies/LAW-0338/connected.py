"""Connected pole and a rational shift outside the dyadic spectrum."""
from order import pairs,Q
from flint import fmpz_mat
import numpy as np

def matrix(p,mu):
    n=len(p)
    D=(1<<n)*mu.denominator
    A=fmpz_mat(n,n)
    for i in range(n):
        A[i,i]=int((-Q(1,2)-mu)*D)
        for j in range(i):
            if p[j]<p[i]:
                k=sum(p[j]<p[t]<p[i] for t in range(j+1,i))
                A[i,j]=A[j,i]=(D>>(k+2))*(1-2*k+k*(k-1)//2)
    return A,D

block=[*range(8,-1,-1),11,10,9,*range(20,11,-1)]
for n in [43,50,80,85,127]:
    r=(n-1)//21
    p=[t+n-1-21*(i+1) for i in range(r) for t in block]+list(range(n-2-21*r,-1,-1))+[n-1]
    assert sorted(p)==list(range(n)) and all(p[k]<p[-1] for k in range(n-1))
    for mu in (Q(1,16),Q(1,15)):
        A,D=matrix(p,mu)
        delta=Q(1,16)-mu
        V=fmpz_mat(n,r-1)
        for i in range(r-1):
            for j,x in enumerate([1]*9+[0]*3+[-1]*9):
                V[j,i]=x;V[j+(i+1)*21,i]=-x
        assert V.rank()==r-1 and A*V==int(delta*D)*V
        z=n-A.rank()
        assert z>=r-1 if delta==0 else z==0
        near=min(abs(np.linalg.eigvalsh(np.array(A.tolist(),dtype=float)/float(D))))
        print(n,mu,'guaranteed multiplicity',r-1,'at',delta,'nullity',z,'nearest abs %.8g'%(near if near>1e-12 else 0))
for x,y in pairs:
    d1,d2=[int(matrix(list(map(int,p)),Q(1,15))[0].det()) for p in [x,y]]
    assert d1*d2
    ratio=abs(Q(d2,d1))
    print(x,y,ratio,'%.10g'%float(ratio))
ref=Q(1838533,3907035)
print('closer to primary than damping?',abs(ratio-ref)<abs(Q(92577,100000)-ref))
