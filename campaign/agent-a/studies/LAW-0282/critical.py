"""Two inequivalent site masses, then the 18-component large-copy quadratic test."""
import numpy as np
from scipy.optimize import root
from d4 import frames,tests
def closure(L,K):
    mult=np.array([3,1])
    powers=np.array([[4,4],[1,7],[2,2],[1,3],[0,4]])
    weights=48*np.array([8*L**2,32*L**2,96*K**2,192*K**2,192*K**2])/25
    def deriv(u):
        tree=weights*np.exp(-powers@u)
        return 4*mult*(1-np.exp(-u))-tree@powers
    u=root(deriv,[0,0],tol=1.e-12).x
    assert np.max(abs(deriv(u)))<1.e-9
    print('L K x y mean',L,K,*['%.8g'%t for t in (*np.exp(u),32*np.exp(-sum(u)))])
for g in [0,1.e-5,.001,.01,.1,1,10]:
    closure(g,g)
closure(1,0);closure(0,1)
# Orthonormal basis per 16-cell orientation. V has all nine, C has only three.
I=np.eye(4)
T=np.array([np.diag(([1]*k+[-k]+[0]*(3-k)))/np.sqrt(k*(k+1)) for k in (1,2,3)])
basis=np.array([b.T@t@b for b in np.array(frames)/2 for t in T])
assert np.allclose(basis.reshape(9,16)@basis.reshape(9,16).T,np.eye(9))
def vector(h):
    k=np.einsum('aij,ij->a',basis,h)
    return np.tile(k,2)/np.linalg.norm(k)/np.sqrt(2)
def kernel(q):
    W=[];B=np.zeros((4,24),complex)
    for a,b in enumerate(np.array(frames)/2):
        for r in np.vstack((b,-b)):
            phase=np.exp(1j*r@q)
            proj=((basis@r)@r)/2
            B[0,len(W)]=1;B[1+a,len(W)]=phase.conjugate()
            W.append(np.r_[proj,phase*proj])
    W=np.array(W)
    return W.conj().T@(640*np.eye(24)-256*B.conj().T@B)@W
for n in (4,8,16,32,64,128,256,512):
    t=2*np.pi/n
    m=kernel([0,0,0,t])
    x,h=[vector(u) for _,u in tests[:2]]
    eig=320*(1+np.cos(t/2))
    assert max(np.linalg.norm(m@x-eig*x),np.linalg.norm(m@h-640*h))<1.e-10
    assert np.linalg.eigvalsh(m)[-1]<640.0000001
    print('N, plus, cross, deficit/q^2',n,640,'%.8f'%eig,'%.7f'%((640-eig)/t**2))
for q in [[0,0,0,0],[.2,.3,.5,.7],[np.pi/3]*4,[0,0,1,2]]:
    spec=np.linalg.eigvalsh(kernel(q))
    assert spec[-1]<640.0000001
    print('q, multiplicity of 640',q,np.sum(abs(spec-640)<1.e-8))
# Jensen lower bound for trace of the auxiliary fluctuation over 18 site components.
for q in [np.array([.8,-.3,.5,.7]),np.zeros(4),np.array([0,0,2.,3.])]:
    a,b=np.cos(q[:2])
    assert abs(640-h@kernel(q)@h-160*(2-a-b)-128*(a-b)**2)<1e-9
for size in [8,16,32,64,128,256,512,1024]:
    c=np.cos(np.arange(size)*2*np.pi/size)
    gap=160*(2-c[:,None]-c)+128*(c[:,None]-c)**2
    g=(1-1/size**2)/640
    lower=1/(1-640*g+g*gap)
    while len(lower)>1:
        n=len(lower)//2
        lower=lower.reshape(2,n,2,n).mean(axis=(0,2))
    print('Jensen, N',size,'%.6f'%lower[0,0])
