"""Common transverse probe. Exact reduction by incidence and square-ring harmonics."""
import numpy as np
def spectrum(k):
    # Fourier gauge centered on link midpoints, real checkerboard rows up to i.
    q=2*np.sin(k/2)
    d=q*q
    x=np.zeros((len(q),6,3))
    for i in range(3):
        a,b=(i+1)%3,(i+2)%3
        x[:,i,i]=2*np.sqrt(np.maximum(4-(d[:,a]+d[:,b])/2,0))
        x[:,3+i,a]=2*q[:,b]
        x[:,3+i,b]=2*q[:,a]
    H=np.diag([4.]*3+[16.]*3)-(x@x.transpose(0,2,1))/4
    lam,U=np.linalg.eigh(H)
    assert lam.min()>=-1e-10 and lam.max()<16.000000001
    j=np.stack((q[:,1],-q[:,0],q[:,0]*0),axis=-1)
    v=(x@j[:,:,None])[:,:,0]/np.sqrt(8.)
    g=np.einsum('nki,nk->ni',U,v)
    assert np.max(np.abs(g[lam<1.e-11]),initial=0)<1e-9
    freq=np.sqrt(np.maximum(lam,0))
    freq[lam<1e-11]=0
    return freq,g*g
def batches(L):
    # reflections have equal weights for signed transverse response to parallel squares
    n=L//2+1
    for a in range(0,n,4):
        indices=np.mgrid[a:min(n,a+4),0:n,0:n].reshape(3,-1).T
        k=indices*(2*np.pi/L)
        multiplicity=np.prod(1+((indices>0)&(indices<L//2)),axis=1)
        w,g=spectrum(k)
        yield k,w,g*multiplicity[:,None]/L**3
if __name__=='__main__':
    for L in (16,32,64,128,256,512,1024):
        for ray in ([1,0,0],[1,1,0],[1,1,1]):
            k=2*np.pi/L*np.array([ray])
            f,_=spectrum(k)
            speeds=f[0,1:3]/np.linalg.norm(k)
            print('L',L,ray,'speeds %.10f %.10f'%tuple(speeds),'max %.9f'%f.max())
            if L>=128:assert max(abs(2*speeds-1))<.01
