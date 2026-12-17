"""Exact modular rank of moments. Smallest exact integer budgets shown in verifier."""
import numpy as np
from flint import nmod_mat
p=2000003
def inv(B):
    # Block triangular recursion.
    n=len(B)
    if n==1:return -np.ones((1,1))
    t=n//2
    U,V=inv(B[:t,:t]),inv(B[t:,t:])
    A=np.zeros_like(B)
    A[:t,:t]=U
    A[t:,t:]=V
    A[:t,t:]=(-((U@B[:t,t:])%p)@V)%p
    return A
def ranktest(B,v,stamp):
    n=len(B)
    B=B.astype('float64')
    U=inv(B)
    assert not np.any((B@U-np.eye(n))%p)
    A=(U-U.T)%p
    D=(B+B.T)%p
    # s_r = e_v^T D A^{2r+1} e_v from A^r e_v and A^r D e_v.
    T=np.zeros((n,2))
    T[v,0]=1
    T[:,1]=D[:,v]
    moments=[]
    for r in range(n):
        V=(A@T)%p
        moments.append((-1)**r*int(T[:,1]@V[:,0])%p)
        T=V
    from hashlib import sha256
    assert sha256(str(moments).encode()).hexdigest()==stamp
    # even moments vanish, odd blocks differ only by one shift.
    idx=np.arange(n//2)
    H=np.array(moments)[idx[:,None]+idx]
    rk=nmod_mat(H.tolist(),p).rank()
    # shifted block retains at least rk-1 by deleting the first row
    return rk,2*rk-1
