import numpy as np
from itertools import permutations,product
def adj(x):return x.conj().swapaxes(-1,-2)
def subgroup():
    roots=np.exp(2j*np.pi*np.arange(3)/3)
    H=[]
    for order in permutations(range(3)):
        P=np.eye(3)[list(order)]
        for i,j in product(range(3),repeat=2):
            H.append(np.diag([roots[i],roots[j],roots[(-i-j)%3]])@P*np.linalg.det(P))
    H=np.array(H)
    assert np.max(abs(np.linalg.det(H)-1))<1e-12
    assert np.max(abs(H@adj(H)-np.eye(3)))<1e-12
    return H
H=subgroup()
def time_hits(U,plus,minus,c):
    x=np.r_[c,plus[-1,c]]
    y=plus[-1,x]
    B=0
    for i in range(len(U)-1):
        a,b=minus[i,x],minus[i,y]
        B+=U[i,x]@U[-1,plus[i,x]]@adj(U[i,y])+adj(U[i,a])@U[-1,a]@U[i,b]
    # W(A) is the Wilson-conditional mean over V=h A for h in H.
    def W(A):
        b=(A@adj(B)).transpose(0,2,1).reshape(len(x),9)
        wt=np.exp(2/3*(b@H.reshape(len(H),9).T).real)
        wt/=wt.sum(1,keepdims=True)
        return (wt@H.reshape(len(H),9)).reshape(-1,3,3)@A
    V=W(U[-1,x])
    assert np.max(abs(V-W(H[np.arange(len(x))%len(H)]@U[-1,x])))<1e-11
    return V[:len(c)]@V[len(c):]
