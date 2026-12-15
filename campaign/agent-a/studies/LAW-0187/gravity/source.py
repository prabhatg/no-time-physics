"""Two flavor scalar determinant and action-density profile in a restricted link integral."""
from itertools import product
import numpy as np
from vertices import bands,m,h,beta
from scipy.special import logsumexp
def densities(n,axis):
    # 2^4, one compact link at origin -> e_axis/2. Average axis at the end.
    V=16
    I=np.eye(V)
    z,w=np.polynomial.legendre.leggauss(n)
    if axis is None:z*=0
    phase=np.exp(-1j*np.pi*z)-1
    D=np.zeros((n,16,V,V),complex)
    D[:,0]=m*m*I
    for i,s in enumerate(bands[1:],1):
        k=s.sum()
        A=np.zeros((n,V,V),complex)
        for v in bands[np.all(bands<=s,axis=1)]:
            col=((v+bands)%2)@[8,4,2,1]
            A[:,np.arange(V),col]+=1./(2**k)
            # The origin corner and a final backward step along axis
            # traverse the fluctuating link in 1/k of the path orderings.
            if axis is not None and s[axis] and v[axis]==0:
                row=v@[8,4,2,1]
                A[:,row,0]+=phase/(k*2**k)
        D[:,i]=6*h*2**k/81*(I-A.conj().transpose(0,2,1)@A)
    H=D.sum(axis=1)
    G=np.linalg.inv(H)
    values=np.einsum('ntij,nji->nt',D,G).real/V
    assert np.max(abs(values.sum(1)-1))<1e-12
    cost=6*(1-np.cos(np.pi*z))
    def logZ(t,c=0):
        return np.log(w/2)-beta*cost-2*np.linalg.slogdet(H+t*D[:,0])[1]-V*c
    a=logZ(0)
    p=np.exp(a-logsumexp(a))
    d=p@values
    f=lambda t=0,c=0:-logsumexp(logZ(t,c))/V
    assert abs(f(c=.125)-f()-.125)<1e-12
    assert abs((f(1e-5)-f(-1e-5))/2e-5-2*d[0])<1e-8
    return np.r_[d,f()]
def density(n):return np.mean([densities(n,i) for i in range(4)],axis=0)
def weights():
    d=density(96)
    assert np.max(abs(d-density(160)))<1e-10
    w=d[:-1]
    raw=w.copy()
    raw[1:]+=1
    return {'site':np.eye(16)[0],'incidence':2.**bands.sum(1)/81,
            'free':densities(4,None)[:-1],'conditional':w,'raw':raw/16},d[-1]
if __name__=='__main__':
    w,f=weights()
    print('restricted f normalized, raw, common shift check +.125')
    print('%.9f %.9f'%(f,f+2*np.log(6*h*2.**bands[1:].sum(1)/81).sum()))
    print('source per-flavor fraction at k=0..4, active-time fraction')
    for name,x in w.items():
        assert abs(x.sum()-1)<1e-12 and abs(np.ptp(x@bands))<1e-12
        print(name,*('%.9f'%v for v in [*(x[bands.sum(1)==k].sum() for k in range(5)),x@bands[:,3]]))
