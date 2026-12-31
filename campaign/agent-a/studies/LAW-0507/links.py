"""One overlap species, r=rho=1. Dense exact signs and importance samples."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from itertools import combinations
from scipy.linalg import eigh,svdvals
pauli=[np.array(x,complex) for x in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
g=np.array([np.kron(pauli[0],x) for x in pauli]+[np.kron(pauli[1],np.eye(2))])
ch=np.diag(g[0]@g[1]@g[2]@g[3]).real
assert np.allclose(ch,[-1,-1,1,1])
def geom(L):
    sites=np.arange(L**4).reshape((L,)*4)
    x=np.array(np.unravel_index(sites.ravel(),sites.shape)).T
    nxt=np.array([np.roll(sites,-1,i).ravel() for i in range(4)]).T
    return x,nxt
def phases(L,flux=0.):
    x,nxt=geom(L)
    return np.exp(1j*flux*(np.cumsum(x,axis=1)-x))*np.where(x==L-1,-1.,1.)
def kernel(U,nxt):
    V=len(U)
    B=np.zeros((V,4,V,4),complex)
    s=np.arange(V)
    for j in range(4):
        t=nxt[:,j]
        B[s,:,t,:]-=U[:,j,None,None]*((np.eye(4)-g[j])/2)
        B[t,:,s,:]-=U[:,j,None,None].conj()*((np.eye(4)+g[j])/2)
    return B.reshape(4*V,4*V)+3*np.eye(4*V)
def plaquette(U,nxt):
    return np.array([U[:,i]*U[nxt[:,i],j]*np.conj(U[:,j]*U[nxt[:,j],i]) for i,j in combinations(range(4),2)])
def evaluate(U,L):
    x,nxt=geom(L)
    B=kernel(U,nxt)
    V=len(U)
    p=plaquette(U,nxt)
    G=np.tile(ch,V)
    H=G[:,None]*B
    w,S=eigh(H,driver='evd',overwrite_a=True,check_finite=False)
    i=np.argmin(abs(w))
    assert abs(w[i])>1e-10
    band=abs(abs(w)-abs(w[i]))<1e-9
    f=(abs(S[:,band])**2).sum(axis=1).reshape(V,4).sum(axis=1)/band.sum()
    # Average sin plaquette structure factors at a smallest nonzero axial momentum.
    power=[[],[]]
    for k in range(4):
        z=np.exp(2j*np.pi*x[:,k]/L)
        for field,ij in zip(p.imag,combinations(range(4),2)):
            power[int(k in ij)].append(abs(z@field)**2/V)
    response=[np.mean(b) for b in power]
    response=[z if z>1e-20 else 0. for z in response]
    index=int(np.sign(w).sum())//2
    Q=(G[:,None]*S*np.sign(w))@S.T.conj()
    E=np.eye(4*V)
    assert np.max(abs(G[:,None]*Q-Q.T.conj()*G))<1e-9
    assert np.max(abs(Q@Q.T.conj()-E))<1e-9
    d=svdvals(E+Q)
    logs=[]
    for m in [0.,.1]:
        if not m and index:
            logs.append(-1.e6)
            continue
        logs.append(.5*np.log(m*m+(1-m*m/4)*d**2).sum())
    if index:assert d[-1]<1e-9
    dd=abs(x[:,None,:]-x)
    mask=np.minimum(dd,L-dd).sum(axis=2)>=L
    prob=np.sum(abs(Q.reshape(V,4,V,4))**2,axis=(1,3))/(4*V)
    assert abs(prob.sum()-1)<1e-10
    if prob[mask].sum()<1e-20:prob[mask]=0.
    return [p.real.mean(),(abs(1-p)>=1/30).mean(),abs(w[i]),1/(V*(f@f)),index,0. if index else d[-1],prob[mask].sum(),*response,np.log(abs(w)).sum(),*logs]
def sample(L,n):
    rng=np.random.default_rng(507000+L)
    print('# L sample plaquette rough minH modeFraction signedHalfTrace minD tail perp parallel logabsB logdet0 logdet01')
    for label,U in [('flat',phases(L)),('smooth',phases(L)*np.exp(.002j*rng.uniform(-1,1,(L**4,4))))]+([('pi',phases(L,np.pi))] if L%2==0 else []):
        print(L,label,*('%.9g'%a for a in evaluate(U,L)),flush=True)
    rng=np.random.default_rng(507000+L)
    for i in range(n):
        U=np.exp(2j*np.pi*rng.random((L**4,4)))
        print(L,i,*('%.9g'%a for a in evaluate(U,L)),flush=True)
if __name__=='__main__':
    for L,n in [(2,128),(3,64),(4,32)]:sample(L,n)
