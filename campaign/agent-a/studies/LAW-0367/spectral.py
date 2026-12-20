"""Independent two-level evolution, kick spectroscopy, graph and gauge checks."""
import numpy as np
from scipy.linalg import expm,block_diag
from scipy.optimize import brentq
from material import matrix,w,params
from math import pi
def regs():
    for D in [24,48]:
        P,u=matrix(D)
        W,_=params(D)
        H=np.diag([0.,D])
        rho=np.diag([1-u,u])
        def after(M,t,obs):
            E,V=np.linalg.eigh(M)
            U=(V*np.exp(-1j*t*E[:,None,:]))@V.swapaxes(1,2)
            out=U@rho@U.conj().swapaxes(1,2)
            return w@np.trace((out-rho)@obs,axis1=1,axis2=2).real
        h=.001
        for phase in [.1,pi/2,pi,2*pi]:
            f=lambda h:after(H+P*h,phase/D,P)
            drop=(f(-h)-f(h))/(2*h)
            goal=W*(1-np.cos(phase))/D**2
            print('register',D,phase,'drop,goal %.10f %.10f'%(drop,goal))
            assert abs(drop-goal)<1e-6
        for v in [.25,2]:
            pulse=after(H*(v/D)+pi*P,1,H)
            print('width',v,'kick,ideal,ratio %.9f %.9f %.9f'%(pulse,2*W,pulse/(2*W)))
def occ(L,d):
    return [np.diag((np.arange(L*d)//d==i).astype(float)) for i in range(L)]
def graph(H,sites,beta):
    rho=expm(-beta*H)
    rho/=rho.trace()
    tr=lambda x:np.trace(rho@x).real
    comm=lambda x,y:x@y-y@x
    D=np.array([[tr(comm(p,comm(H,q))) for p in sites] for q in sites])
    assert np.max(abs(D.sum(1)))<1e-10 and min(np.linalg.eigvalsh(D))>-1e-10
    return rho,D
def res(D):
    inv=np.linalg.pinv(D,rcond=1e-11,hermitian=True)
    return inv.diagonal()[None,:]+inv.diagonal()[:,None]-2*inv
def ring(d,stagger):
    L=8
    sites=occ(L,d)
    H=np.diag(np.repeat(stagger*(-1.)**np.arange(L),d)).astype(complex)
    phase=np.array([.6+.3,.6-.5,.6+.2]) if d==3 else np.array([0.])
    for i in range(L):
        j=(i+1)%L
        for u in range(d):
            H[i*d+u,j*d+u]=-np.exp(1j*phase[u]/L)
            H[j*d+u,i*d+u]=H[i*d+u,j*d+u].conjugate()
    rho,M=graph(H,sites,2)
    rng=np.random.default_rng(367111)
    gs=[]
    for i in range(L):
        q=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        gs.append(q)
    G=block_diag(*gs)
    assert np.max(abs(graph(G@H@G.conj().T,sites,2)[1]-M))<1e-10
    P=sites[0]
    W=M[0,0]
    pinched=sum(q@rho@q for q in sites)
    joint=np.trace((pinched-rho)@H).real
    assert abs(joint-np.trace(M)/2)<1e-10
    def energy(phi):
        U=np.eye(len(P))+(np.exp(-1j*phi)-1)*P
        return np.trace(H@(U@rho@U.conj().T-rho)).real
    e=[]
    for phi in [.2,pi/2,pi,2*pi]:
        pred=W*(1-np.cos(phi))
        assert abs(energy(phi)-pred)<1e-10
        e.append(energy(1.02*phi)-pred)
    t=.002
    # exact step at opposite finite fields and symmetric finite difference
    def reading(h):
        U=expm(-1j*t*(H+h*P))
        return np.trace((U@rho@U.conj().T-rho)@P).real
    observed=(reading(-.02)-reading(.02))/.02/t**2
    assert abs(W-observed)<1e-4
    print('ring',d,stagger,'W curvature joint',*['%.8f'%z for z in (W,observed,joint)],'phase mismatch',*['%.8f'%z for z in e])
    R=res(M)
    passes=0
    for i in range(L):
        for j in range(i+1,L):
            length=min(j-i,L-(j-i))
            r=R[i,j]/R[0,1]
            inferred=(L-np.sqrt(max(0,L**2-4*(L-1)*r)))/2
            passes+=int(abs(inferred/length-1)<.01)
    print('ranged',passes,28)
def triangle(c):
    return graph(np.array([[0.,-1.,c],[-1.,0.,-1.],[c,-1.,0.]]),occ(3,1),5)[1]
def gauge():
    # Z2 two sites, one background charge on the right. Physical Gauss basis
    # |L,negative X link>, |R,positive X link>. Z link flips X under hopping.
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    G=np.kron(-Z,X)
    H=-np.kron(X,Z)-.4*np.kron(np.eye(2),X)
    P=np.kron(np.diag([1.,0.]),np.eye(2))
    assert not (H@G-G@H).any() and not (P@G-G@P).any()
    g,U=np.linalg.eigh(G)
    U=U[:,g>0]
    H=U.T@H@U
    P=U.T@P@U
    rho,M=graph(H,[P,np.eye(2)-P],2)
    print('Z2 gap W','%.10f %.10f'%(np.ptp(np.linalg.eigvalsh(H)),M[0,0]))
regs()
for d in [1,3]:
    for s in [0.,.7]:ring(d,s)
M=triangle(.1)
R=res(M)
print('triangle W01 W02 R02 R01+R12',-M[0,1],-M[0,2],R[0,2],R[0,1]+R[1,2])
print('silent edge c',brentq(lambda c:triangle(c)[0,2],.1,2))
gauge()
