import numpy as np
from math import pi,sqrt
nodes,weights=np.polynomial.legendre.leggauss(64)
def loop(k,n,d):
    r=[]
    for v in n:
        y=0j
        for sign in (1,-1):
            for leg in (0,1):
                u=d*(nodes+1)/2
                x=sign*(u if leg==0 else d-u)
                y+=sign*sign*(1-2*leg)*d/2*np.dot(weights,np.exp(-1j*k*(leg*d+u-v*x)))
        r.append(y)
    a=k*d*(1-n)/2
    b=k*d*(1+n)/2
    g=2j*k*d*d*np.exp(-1j*k*d)*np.sinc(a/pi)*np.sinc(b/pi)
    assert max(abs(g-r))<1e-11
    return np.diag(r)
print('direction k/H ranks_1_2_3_6 singular_max_3 singular_min_3 singular_min_6')
for label,n in [('z',[0,0,1]),('x',[1,0,0]),('d',[1,2,3])]:
    n=np.array(n)/np.linalg.norm(n)
    P=np.linalg.svd(n[None,:])[2][1:].T
    for k in [1,5,20,20*pi]:
        A=np.vstack([loop(k,n,d)@P for d in [.1,.1/sqrt(2)]])
        ranks=[]
        for j in [1,2,3,6]:
            B=A[:j]
            ranks.append(np.linalg.matrix_rank(B,1e-9))
            if ranks[-1]==2:
                inv=np.linalg.pinv(B)
                X=B@B.conj().T/(2*k)
                assert np.linalg.norm(2*k*inv@X@inv.conj().T-np.eye(2))<1e-9
        print(label,f'{k:.7f}',*ranks,*(f'{s:.8f}' for s in [*np.linalg.svd(A[:3],compute_uv=False),np.linalg.svd(A,compute_uv=False)[-1]]))
        assert ranks[0]<=1 and ranks[3]==2
        if k<=20:
            assert ranks[2]==2
            if label=='z':assert ranks[1]==2
            if label=='x':assert ranks[1]==1
        elif label=='z':assert ranks[2]==0
