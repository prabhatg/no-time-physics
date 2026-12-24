from search import *
from scipy.sparse import hstack,vstack,csr_matrix,eye
def blend(kind,own,mode='adaptive',matched=True):
    V=np.array(vertices(mode=='adaptive'))
    H=np.eye(4,dtype=int)[V].reshape(-1,32)
    F0=np.eye(4,dtype=int)[[label(u) for u in U]].reshape(32,1)
    A,b=problem(kind,own)
    if not matched:
        offset=8 if own else 20
        keep=np.r_[0:offset,offset+12:A.shape[0]]
        A,b=A[keep],b[keep]
    M=vstack([hstack([A,csr_matrix((len(b),len(V)+1))]),hstack([csr_matrix((32,1024)),eye(32),-csr_matrix(H.T),-csr_matrix(F0)])]).tocsr()
    d=np.r_[b,np.zeros(32,dtype=int)]
    c=np.r_[np.zeros(M.shape[1]-1),-1]
    r=linprog(c,A_eq=M,b_eq=d,method='highs-ipm' if kind=='strong' else 'highs', options={'presolve':kind!='strong'})
    assert r.success
    return M,d,r,V
def power(own,Vset=None):
    V=np.array(vertices(True) if Vset is None else Vset)
    H=np.eye(4,dtype=int)[V].reshape(-1,32)
    F0=np.eye(4,dtype=int)[[label(u) for u in U]].reshape(32,1)
    A,b=problem('local',own)
    end=20 if own else 32
    R=np.zeros((16,32),int)
    for t in range(16):R[t,8*(t//4)+t%4]=1;R[t,8*(t//4)+t%4+4]=-1
    T=vstack([A[:end,1024:],csr_matrix(R)]).tocsr()
    M=hstack([T@csr_matrix(H.T),T@csr_matrix(F0)]).tocsr()
    d=np.r_[b[:end],np.zeros(16,dtype=int)]
    r=linprog(np.r_[np.zeros(len(V)),-1],A_eq=M,b_eq=d,method="highs")
    assert r.success
    return M,d,r,V
