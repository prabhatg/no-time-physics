import numpy as np
from scipy.sparse import csr_matrix
from base import geometry,sorkin,inverse
from shared import phase
def blocks(x,r,c,e):
    C=(c==0)&r
    i,j=np.where(r)
    d=(x[j,1:]-x[i,1:])/(x[j,0]-x[i,0])[:,None]
    H=sorkin(r,c,e)[i,j]
    Y=np.eye(len(x))
    g=(inverse(Y-C*np.exp(1j*phase(x*1e-7)))/np.maximum(inverse(Y-C),1))[i,j]
    W=np.array([[1+d[:,2],d[:,0]-1j*d[:,1]],[d[:,0]+1j*d[:,1],1-d[:,2]]])
    for z in [H,H*g,np.abs(H)*(1+np.linalg.norm(d,axis=1))]:
        if z.dtype==H.dtype and z is not H:
            yield csr_matrix((z,(j,i)),shape=Y.shape)
        else:
            yield csr_matrix(((W*z).ravel(),(np.broadcast_to((2*j+np.arange(2)[:,None,None]),W.shape).ravel(),np.broadcast_to((2*i+np.arange(2)[None,:,None]),W.shape).ravel())),shape=(2*len(x),2*len(x)))
def solve(L):
    T=L.conj().T
    u=np.ones(L.shape[1])
    for k in range(80):
        y=L@u
        n=np.linalg.norm(y)
        u=T@y
        u/=np.linalg.norm(u)
    return n,u
if __name__=='__main__':
    import sys
    for N in [128,256,512,1024]:
        x,r,c=geometry(N)
        for e in [1,.3,.1,.03]:
            for k,L in enumerate(list(blocks(x,r,c,e))[:2]):
                z,u=solve(L)
                if z>1:
                    v=np.rint(np.array([u.real,u.imag])*10**7).astype('int64')
                    np.save(sys.argv[1]+f'/{N}-{round(100*e)}-{k}.npy',v)
