"""Energy-shell construction, finite-temperature identity and control on test spectra."""
import numpy as np
from scipy.integrate import quad

def check(N,dim,seed):
    rng=np.random.default_rng(seed)
    H=np.sort(rng.random(dim)*4)
    H-=H.min()
    p=np.exp(-N*H);p/=p.sum()
    d=H[:,None]-H
    def draw():
        z=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
        z=z+z.T
        return z/np.linalg.norm(z,ord=2)
    a,b=draw(),draw()
    amp=np.array([abs(a)**2,abs(b)**2,(a*b.conjugate()).real])
    def lag(t):return np.sum(amp*p*np.exp(-t*d),axis=(1,2))
    up=np.maximum(d,0)
    s=lambda x: np.exp(-x)+np.exp(-(N-1)*x)-np.exp(-N*x)
    density=lambda x:np.exp(-x)+(N-1)*np.exp(-(N-1)*x)-N*np.exp(-N*x)
    mean=1+1/(N-1)-1/N
    assert abs(quad(lambda x:density(x)*x,0,np.inf)[0]-mean)<1e-9
    assert np.max(abs(np.sum(amp*p*s(up),axis=(1,2))-lag(1)))<1e-12
    rival=np.max(abs(np.sum(amp*p*np.exp(-up),axis=(1,2))-lag(1)))
    assert rival>1e-12
    for B in (.75,6,32):
        success=np.zeros(3);w=0;reject=0;cost=0
        edges=np.unique(np.r_[H,H+B])
        for lo,hi in zip(edges[:-1],edges[1:]):
            ind=np.where((H<=lo)&(H+B>=hi))[0]
            if not ind.size:continue
            k=a[ind][:,ind]
            j=b[ind][:,ind]
            lam,U=np.linalg.eigh(np.eye(len(ind))-k.conj().T@k)
            assert min(lam)>-1.e-12
            ll=(U*np.sqrt(np.maximum(lam,0)))@U.conj().T
            assert np.max(abs(ll@ll+k.conj().T@k-np.eye(len(k))))<1e-11
            m=p[ind]*(s(lo-H[ind])-s(hi-H[ind]))/(1-s(B))
            success+=np.sum(m*np.array([abs(k)**2,abs(j)**2,(k*j.conj()).real]),axis=(1,2))
            de=d[ind][:,ind]
            w+=np.sum(abs(k)**2*m*de)
            reject+=np.sum(abs(ll)**2*m)
            cost+=np.sum(abs(ll)**2*m*de)
        assert abs(success[0]+reject-1)<1e-11 and w>=-1e-12 and cost>=-1e-12 and w+cost<=min(B,mean)
        assert np.max(abs(success-lag(1)))<=6*np.exp(-B)+1e-12
        if B==32:
            lo=np.log(lag(1)[0]/lag(2)[0])
            hi=np.log(lag(0)[0]/lag(1)[0])+2/(np.e*(N-2))
            assert lo-1e-11<=w/success[0]<=hi+1e-11
        print(N,dim,B,*('%.8g'%i for i in (*success,w,cost,rival)))
print('N dim B successA successB cross workA workReject rivalMismatch')
for n in (4,8,12):
    for d in (3,8,17):check(n,d,n+d)

# Independent internal tag, thermally occupied relative-charge sectors with degeneracy.
print('q bareReal taggedReal swapOnlyReal correctedReal')
charges=np.arange(-5,6)
rho=np.diag(np.exp(-.28*charges**2));rho/=np.trace(rho)
S=np.eye(len(charges))[::-1]
I=np.eye(len(charges))
for q in (1,2):
    ka=(charges[:,None]==charges[None,:]+q)*.6
    kb=ka*np.exp(.4j*(charges[:,None]+charges[None,:])**2)
    tagged=S@kb@S
    inner=lambda A,R:np.trace(A@R@ka.conj().T)
    bare=inner(kb,rho)
    via=inner(tagged,rho)
    swap=inner(S@tagged,rho)
    corrected=0j
    for sigma in (-1,1):
        P=(I+sigma*S)/2
        corrected+=inner(sigma*S@tagged,P@rho@P)
    assert abs(via)<1e-12 and abs(corrected-bare)<1e-12 and abs(swap-bare)>1e-3
    print(q,*('%.8g'%x.real for x in (bare,via,swap,corrected)))
