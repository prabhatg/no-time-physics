import numpy as np
from common import intervals
from scipy.sparse import csr_matrix as sparse
from sprinkle import paired
from collections import Counter
from csv import DictReader
old={}
for line in open('order.log'):
    a=line.split()
    if a[0].isdigit() and len(a)>9 and ':' in a[9]:
        n,r,N,reach,k2,k3,k6,one,two=map(int,a[:9]);old[n,r]=k6
stats=Counter()
print('n r N original6 sinks, first eligible cover indices, k, max k, direct indices k max')
def first(B):
    p=np.argwhere(B>=6)
    if not len(p):return [-1,-1,-1,B.max()]
    i,j=p[0]
    return [i,j,B[i,j],B.max()]
for row in DictReader(open('panel.csv')):
    if row['d']!='4' or row['mode']!='poisson':continue
    n,r=int(row['n']),int(row['r'])
    P,R,g,_=paired(4,n,r)
    assert len(P)==int(row['N'])
    I=intervals(R)
    L=sparse(R&(I==0),dtype=np.int32)
    B=(L@L).toarray()
    assert (B<=I).all()
    assert (B[0]>=6).sum()==old[n,r]
    C,T=first(B),first(I)
    for k in [C[2],T[2]]:
        if k>=6:
            assert k<=13
            assert 100*87*(3*k-6)>1024*k*(k+3)
    for q,M in [(C,L.toarray()),(T,R)]:
        i,j,k,_=q
        if k>=6:assert (M[i,:]&M[:,j]).astype(bool).sum()==k
    print(n,r,len(P),old[n,r],*C,*T)
    stats[int(r!=0)]+=np.array([1,int(old[n,r]>0),int(C[2]>=6),int(T[2]>=6)])
for key,v in sorted(stats.items()):print('summary',key,*v)
# Every selected configuration is within the finite pulse envelope.
