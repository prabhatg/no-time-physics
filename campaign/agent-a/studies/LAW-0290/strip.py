"""Exact tension sectors on an open R by 1 plaquette ladder with both copies."""

from fractions import Fraction as Q
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
def sector(R,odd):
    pairs=[(a,b) for a in range(-4+odd,5,2) for b in range(-4,5,2) if abs(a+b)<=4]
    paths=[()]
    for _ in range(R):
        paths=[p+v for p in paths for v in pairs if not p or all(abs(x+y)<=4 for x,y in zip(p[-2:],v))]
    def diag(p):
        H=sum(x*x+y*y+(x+y)**2 for x,y in zip(p[::2],p[1::2]))
        return H+sum((x+y)**2 for x,y in zip((0,0)+p,p+(0,0)))//2
    index={p:i for i,p in enumerate(paths)}
    E=np.array(list(map(diag,paths)))
    assert E.min()==odd*(2*R+1)
    ii=[];jj=[]
    for p,i in index.items():
        for a,x in enumerate(p):
            for step in (-2,2):
                j=index.get(p[:a]+(x+step,)+p[a+1:])
                if j is not None:
                    ii.append(i);jj.append(j)
    W=coo_matrix((np.ones(len(ii)),(ii,jj)),shape=(len(E),)*2).tocsr()
    assert (W-W.T).nnz==0
    ground=np.where(E==E.min())[0]
    assert len(ground)==1+odd
    row=W.getrow(ground[0]).indices
    assert not set(row).intersection(ground) or R==1
    # No off-diagonal contribution for R>2. For R=2 include both paths.
    second=sum((Q(-int(W[ground,j].sum()),int(E[j]-E.min())) for j in row if E[j]>E.min()),Q())
    vals=[]
    for h in (.05,.2,.5,1.,2.,5.,10.):
        H=diags(E.astype(float))-h*W
        a,v=eigsh(H,k=1,which='SA',v0=np.ones(len(E)),tol=1e-12)
        assert np.linalg.norm(H@v[:,0]-a[0]*v[:,0])<1e-8
        vals.append(a[0])
    print('R odd dim c2',R,odd,len(E),second)
    return second,np.array(vals)
last=None
for R in range(1,5):
    a,v=sector(R,0)
    b,w=sector(R,1)
    print('potential',R,*('%.7f'%x for x in w-v),'c2',b-a)
    if last is not None:print('slope',R,*('%.7f'%x for x in w-v-last),'c2',b-a-old)
    last=w-v
    old=b-a
