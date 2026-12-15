"""Untrusted exact-witness proposal. Entries are earlier-to-later, including for the inverse."""
from shared import get
from common import intervals
from math import comb
import numpy as np
from collections import deque
import sys,json
P=2000003
def cycle(C,I):
    adj=(C|C.T)&I[:,None]&I[None,:]
    for i,j in zip(*np.where(C&adj)):
        pred={i:None};queue=deque([i])
        while queue:
            u=queue.popleft()
            for v in np.where(adj[u])[0]:
                if (u==i and v==j) or v in pred:continue
                pred[v]=u;queue.append(v)
        if j in pred:
            cyc=[]
            while j is not None:
                cyc.append(int(j));j=pred[j]
            return cyc[::-1]
    raise ValueError
def paths(C,cyc):
    f,g=cyc[:2]
    h=np.eye(len(C),dtype='int64')
    for i in range(len(C)-1,-1,-1):
        h[i]+=h[C[i]].sum(0)%P
    r=np.outer(h[:,f],h[g])%P
    assert (h[(h!=0)|(r!=0)]!=0).all()
    a,b=np.unique(h,return_inverse=True)
    inv=np.array([pow(int(t),P-2,P) for t in a])
    return (1-2*r*inv[b.reshape(h.shape)])%P
def proposal(H,v):
    # Separate path recursion for the odd moments. Untrusted generator.
    n=len(H)
    A=H.astype(float)
    U=-np.eye(n)
    for i in range(n-2,-1,-1):
        J=np.flatnonzero(H[i])
        U[i]=(U[i]+A[i,J]@U[J])%P
    W=U-U.T
    W2=(W@W)%P
    y=W[:,v]
    x=A[:,v]+A[v]
    m=[]
    for j in range(n):
        m.append(int(x@y)%P)
        y=(W2@y)%P
    from hashlib import sha256
    return sha256(str(m).encode()).hexdigest()
def test(d,n):
    X,R=get(d,n,0)
    I=R.any(0)&R.any(1)
    U=intervals(R)
    C=R&(U==0)
    cyc=cycle(C,I)
    Z=paths(C,cyc)
    rng=np.random.default_rng([193,d,n,48])
    seeds=rng.integers(0,P,size=(n,4))
    data=[]
    for e in (100,30,10,3):
        y=e*pow(100,-1,P)%P
        w=[1,-2,1] if d==2 else [1,-9,16,-8]
        table=[(2 if d==2 else 1)*y*sum(z*comb(int(k),j)*pow(y,j,P)*pow(1-y,int(k)-j,P) for j,z in enumerate(w) if j<=k)%P for k in range(U.max()+1)]
        for t in (0,1):
            H=R*np.array(table)[U]*(Z if t else 1)%P
            x=-seeds.copy();b=-seeds.copy()
            for i in range(n-1,-1,-1):x[i]=(x[i]+H[i]@x)%P
            for i in range(n):b[i]=(b[i]+H[:,i]@b)%P
            a=(x-b)%P;y2=((H+H.T)@a)%P
            z=(a[:,:,None]*y2[:,None,:]-y2[:,:,None]*a[:,None,:])%P
            assert z[I].any((1,2)).all()
            stamp=proposal(H,np.flatnonzero(I)[I.sum()//2]) if not t else None
            data.append([e,t,int(z[I].sum()),int(a[I].sum()),stamp])
    return [d,n,cyc,seeds.tolist(),data]
out=[]
for d in (2,4):
    for n in (128,256,512,1024):out.append(test(d,n))
with open(sys.argv[1],'w') as f:json.dump(out,f,separators=(',',':'))
