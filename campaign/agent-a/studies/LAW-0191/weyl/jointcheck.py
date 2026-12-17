"""Check saved gate and boost witnesses without importing their generator."""
from shared import get
import numpy as np
from fractions import Fraction as F
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from pathlib import Path
rows=[l.split() for l in Path('joint.log').read_text().splitlines()]
assert len(rows)==11
tables={}
for n,row in zip([128,256,512,1024],rows[:4]):
    size,i,a,b,j,cc,deg,cur=map(int,row[:8])
    assert size==n and len(row)==10
    X=np.rint(get(4,n,0)[0]*10**7).astype(np.int64)
    t,x,y,z=X.T
    def diff(p):return p[None,:]-p[:,None]
    R=(diff(t)>0)&(diff(t)**2>diff(x)**2+diff(y)**2+diff(z)**2)
    tables[n]=R,t-x
    assert np.array_equal(np.flatnonzero(R[i]&R[:,j]),[a,b])
    assert not (R[a,b] or R[b,a])
    assert cc==connected_components(csr_matrix(R),directed=False,return_labels=False)
    A=R.astype(np.int32)
    C=R & (A@A==0)
    H=(C|C.T).astype(np.int64)
    assert H[i].sum()==deg
    P=np.eye(n,dtype=np.int64)+np.diag(H.sum(1))-H
    assert np.all(P.sum(0)==1) and int(P[i]@P[i])==cur
    corners=[i,a,j,b]
    area=sum(int(t[q])*(int(x[corners[(idx+1)%4]])-int(x[corners[idx-1]])) for idx,q in enumerate(corners))
    assert F(row[8])==F(13*area,2*10**15)!=0
    assert F(row[9])==(1+F(3,5))/2
for row,expected in zip(rows[4:],[(128,24),(256,30),(256,32),(512,49),(512,64),(1024,85),(1024,128)]):
    n,k,l,c,count=map(int,row[:5]);assert (n,k)==expected and len(row)==7
    A,u=tables[n]
    I=np.where(A.sum(0)>=k)[0]
    J=I[np.argsort(u[I],kind='stable')[:l]]
    S=np.where(A[:,J].sum(1)>0)[0]
    assert len(J)==l and len(S)==count
    norm=sum((F(int(u[i]),10**7)-F(c,100))**2 for i in S)
    h=F(round((2*np.pi/(3*n))**.25*10**7),10**7)
    for b,goal in zip((F(2718,1000),F(7,2)),row[5:]):
        v=[F(c,100)+2*b*h-F(int(u[j]),10**7) for j in J]
        assert min(v)>0 and sum(x*x for x in v)==norm*F(goal)
        if b==F(7,2) or (n,k)!=(1024,128):assert F(goal)>1
print('Verified four common orders and seven boost witnesses')
