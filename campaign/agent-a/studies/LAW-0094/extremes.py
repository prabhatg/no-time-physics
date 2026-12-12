import numpy as np
from scipy.linalg import eigh_tridiagonal, null_space
from scipy.special import ndtr
from timed import transit
# Charge held in a stationary bound state.
x=np.arange(300)
e,U=eigh_tridiagonal(np.r_[-2.,np.zeros(299)],-np.ones(299))
assert e[0]<-2 and e[1]>-2
for d in (25,40,60):
    initial=np.exp(-1j*x*np.pi/2-(x-d)**2/100)
    initial/=np.linalg.norm(initial)
    psi=U@((U.T@initial)[:,None]*np.exp(-1j*np.outer(e,np.arange(101))))
    bound=abs(U[:,0]@psi)**2
    print('trap',d,'E',e[0],'bound initial, final, variation, endpoint peak, endpoint final',
          bound[0],bound[-1],np.ptp(bound),max(abs(psi[0])**2),abs(psi[0,-1])**2)
    assert np.ptp(bound)<1e-11 and max(abs(psi[0])**2)>.001
    if d>25: assert bound[-1]<1e-8
for K in [2,4,8,16]:
    for d in sorted({1,2,int(np.ceil(.9*K))}):
        A=np.fft.fft(np.eye(K),norm='ortho')[:d]
        p=(abs(A)**2).sum(0)
        print('K,d, mean, spread',K,d,p.mean(),np.ptp(p))
        assert abs(p.mean()-d/K)<1e-12
# Success directions (+,-) and one common failure. First two columns orthogonal.
for overlap in [0,1/9]:
    p=.9
    failure=-9*overlap
    pair=np.array([[np.sqrt(p),np.sqrt(p)*overlap],[0,np.sqrt(p*(1-overlap**2))],
                   [np.sqrt(1-p),np.sqrt(1-p)*failure],[0,np.sqrt((1-p)*(1-failure**2))]])
    U=np.column_stack([pair,null_space(pair.T)])
    assert np.linalg.norm(U.T@U-np.eye(4))<1e-13
    ph=np.array([0,np.pi/2,np.pi,3*np.pi/2])
    inc=np.array([np.ones(4),np.exp(1j*ph),np.zeros(4),np.zeros(4)])/np.sqrt(2)
    out=U@inc
    success=(abs(out[:2])**2).sum(0)
    # project the external record on the symmetric superposition of conditional states
    symmetric=pair[:2].sum(axis=1)
    selected=abs(symmetric@out[:2]/np.linalg.norm(symmetric))**2
    inverse=U.T@out
    # keep a success flag before reversal. Flag is traced, not erased.
    recover=sum(abs((inc.conj()*(U[j].T@out[j])).sum(axis=0))**2 for j in [slice(0,2),slice(2,4)])
    print('overlap',overlap,'success',success,'selected',selected,'full inverse residual',np.linalg.norm(inverse-inc),'retained flag fidelity',recover)
    assert np.allclose(success,.9*(1+overlap*np.cos(ph)))
    assert np.allclose(recover,success**2+(1-success)**2)
# Exact Gaussian factorization into total frequency W and conjugate K of separation.
# x = (1-beta) W - K, y = beta W + K. Signs irrelevant for these real envelopes.
s,r=.18,.24
sigma=np.hypot(s,r)
beta=r*r/sigma**2
def tails(n,D,L):
    dt=256/n
    tau=np.arange(-n//2,n//2)*dt
    amp=np.exp(-((tau-D)*s*r/sigma)**2)
    amp/=np.linalg.norm(amp)
    k=2*np.pi*np.fft.fftfreq(n,dt)
    if L:
        A=np.sqrt(transit(n//2+1,dt,L,0)[3:5,:-1])
    else:
        A=np.sqrt(.72)*np.array([tau>=0,tau<0])
    B=A*amp[None,:]
    power=abs(np.fft.fft(B,axis=1,norm='ortho'))**2
    assert abs(power.sum()-(abs(B)**2).sum())<1e-9
    # negative either = W below max of the two thresholds at the given K
    loss=0.
    for P,(h1,h2) in zip(power,[(3,13),(13,3)]):
        loss+=P@ndtr(np.maximum((k-h1)/(1-beta),(-k-h2)/beta)/sigma)
    return np.array([power.sum(),loss])
for D in [0,-18,18]:
    for L in [.5,.125,.03125,0]:
        arr=np.array([tails(2**n,D,L) for n in [15,16,17]])
        print('D, L',D,L,'success',arr[-1,0],'negative',arr[:,1],'delta',abs(arr[-2,1]-arr[-1,1]),'over budget',arr[-1,1]>.001)
        assert abs(arr[-2,1]-arr[-1,1])<.0001
