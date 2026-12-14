import numpy as np,json,math
from scipy.linalg import eigh_tridiagonal
def simulate(n,b,u):
    v=np.full(2*n+1,b,dtype=float)
    v[n-1:n+2]=[np.sqrt(b*.125/2),.75,np.sqrt(b*u/2)]
    energy,U=eigh_tridiagonal(np.zeros(2*n+2),v,lapack_driver='stevd')
    outside=np.sum(U[n,np.abs(energy)>2*b]**2)
    grid=np.r_[.8,2.35,np.arange(41,65)*.05]*n/(2*b)
    state=U@(U[n,:,None]*np.exp(-1j*np.outer(energy,grid)))
    d=abs(state)**2
    assert np.max(abs(d.sum(0)-1))<1e-8
    power=2*np.real((state[1:]*state[:-1].conj()*v[:,None]).sum(0))
    assert max(abs(power))<1e-8
    skip=math.isqrt(n)
    out=np.array([d[:n-skip].sum(0),d[:n].sum(0),d[n:n+2].sum(0),d[n+2:].sum(0),d[n+2+skip:].sum(0)]).T
    return dict(N=n,J=b,u=u,trapped=outside,shots=out.tolist(),returnRise=max(out[2:,2])-out[0,2])
if __name__=='__main__':
    print(json.dumps([simulate(n,j,u) for n in [384,768] for j in [1,2,8] for u in [.125,1.5,18]],separators=(',',':')))
