"""Real Chebyshev recurrence on the field, four neutral spins in a matrix block."""
from rotor import build
import numpy as np,scipy.sparse as sp,csv
from scipy.special import jv
from scipy.integrate import simpson
from functools import reduce

def product(ds,O,Q):
    return reduce(lambda x,y:sp.kron(x,y,format='csr'),
                  [sp.csr_matrix(O[Q[i]]) if i in Q else sp.eye(d,format='csr') for i,d in enumerate(ds)])
def setup(L,K):
    ds,O,H=build(L,K,tilt=0)
    E=len(ds)-4;dim=int(np.prod(ds[:-4]))
    def spin(Q):return product(ds[-4:],O,{i-E:v for i,v in Q.items()}).toarray()
    field=[sp.csr_matrix((dim,dim)) for _ in range(2*L+1)]
    app=[np.zeros((16,16)) for _ in field];parts=[]
    contacts=[]
    for name,w,x,ops,kind in H:
        if kind=='spin':
            S=w*spin(ops[0][1]);app[x]+=S;parts.append(S)
        elif kind=='contact':
            q=ops[0][1]
            contacts.append((x,product(ds[:-4],O,{i:t for i,t in q.items() if i<E}),
                             w*spin({i:t for i,t in q.items() if i>=E}).diagonal()))
        else:
            for r,Q in ops:field[x]+=w*r*product(ds[:-4],O,Q)
    def operator(weights):
        F=sum(s*x for s,x in zip(weights,field)).tocsr()
        assert np.max(abs(F-F.T))<1e-13
        S=sum(s*x for s,x in zip(weights,app))
        R=[(r,c*weights[x]) for x,r,c in contacts if weights[x]]
        bound=np.max(abs(F).sum(1))+np.linalg.norm(S,np.inf)+sum(np.max(abs(r).sum(1))*abs(c).max() for r,c in R)
        def apply(y):
            z=F@y+y.reshape(-1,16).dot(S.T).reshape(y.shape)
            for r,c in R:z+=(r@y).reshape(-1,16).__mul__(c).reshape(y.shape)
            return z
        return apply,float(bound)
    a=np.zeros((dim,32));a[0,[0,4,8,12]]=1/np.sqrt(8)
    a[:,16:]=product(ds[:-4],O,{L+1:'T'})@a[:,:16]
    assert abs(np.sum(a*a)-1)<1e-12
    read=[spin({E:'X'}),spin({E+1:'X'}),parts[4]+parts[5],parts[6]+parts[7]]
    far=product(ds[:-4],O,{L:'C'}).diagonal()
    loop=sum(r*product(ds[:-4],O,Q) for name,w,x,B,k in H if name=='loop'+str(L-1) for r,Q in B)
    return a,operator,read,far,loop

