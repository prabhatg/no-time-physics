"""One active planar Wilson spinor. Gate links; retain full fixed-charge Fock space."""
import numpy as np
from itertools import combinations
from scipy.linalg import eigh
m=.1
r=np.exp(-8*np.arcsinh(.10652/2))
occ=list(combinations(range(8),5))
ids=np.array(occ)
N=len(ids)
ns=np.eye(4,dtype=int)[ids%4].sum(axis=1)
q=ns-1
q[:,0]-=1
assert np.all(q.sum(axis=1)==0)
initial=occ.index((0,4,5,6,7))
final=occ.index((2,4,5,6,7))
assert np.all(q[initial]==0)
assert tuple(q[final])==(-1,0,1,0)

def power(angle,links):
    # Adapted from LAW-0181/square.py, with controlled spatial hops.
    B=(3+m)*np.eye(4,dtype=complex)
    C=np.zeros_like(B)
    for j,h in enumerate((1,2,3,0)):
        if j not in links: continue
        u=[1,1j,-1,-1j][j]
        z=np.exp(1j*angle) if j==3 else 1
        B[j,h]-=z/2
        B[h,j]-=z.conjugate()/2
        C[j,h]+=z*u/2
        C[h,j]-=z.conjugate()*u/2
    inv=np.linalg.inv(B)
    Q=np.block([[inv,-inv@C],[-C.conj().T@inv,B+C.conj().T@inv@C]])
    return np.linalg.det(B)*np.linalg.det(Q[ids[:,None,:,None],ids[None,:,None,:]])/1e4

def arm(links):
    P=power(0,links)
    # Tree rephasing. When link 3 is present the 2,3 component
    # carries +theta, 0,1 have angle zero.
    frame=ns[:,2:].sum(axis=1) if 3 in links else np.zeros(N,dtype=int)
    k=frame[:,None]-frame
    for theta in (.177,1.331,-2.92):
        assert np.max(abs(power(theta,links)-P*np.exp(1j*theta*k)))<1e-12
    assert np.max(abs(P-P.conj().T))<1e-13
    return P,k

def evolve(M,arm,face):
    n=np.arange(-M,M+1)
    E=q.cumsum(axis=1)[None]+n[:,None,None]
    assert np.all(E-np.roll(E,1,axis=-1)==q)
    root=r**(abs(E).sum(axis=-1).ravel()/2)
    P,k=arm
    a=n.repeat(N)
    d=abs(a[:,None]-a-np.tile(k,(len(n),)*2))
    F=np.tile(P,(len(n),)*2)*(r**d if face else d==0)
    T=F*root[:,None]*root
    assert np.max(abs(T-T.conj().T))<1e-13
    lam,V=eigh(T,driver='evd')
    assert lam.min()>0
    w=V[M*N+initial].conj()
    out=V@(w[:,None]*np.exp(1j*np.log(lam)[:,None]*[1,4]))
    assert np.max(abs(np.sum(abs(out)**2,axis=0)-1))<1e-11
    return out.T.reshape(2,len(n),N)

def score(M,face,arms,mode):
    A,B=[evolve(M,x,face) for x in arms]
    if mode=="pair":
        neg=[(P.conj(),k) for P,k in arms]
        U,V=[evolve(M,x,face) for x in neg]
        A,B=(np.stack((A,U),axis=-1)/np.sqrt(2),np.stack((B,V),axis=-1)/np.sqrt(2))
    else:
        A,B=A[...,None],B[...,None]
    for t,X,Y in zip((1,4),A,B):
        a,b=X[:,final],Y[:,final]
        p=(abs(a)**2+abs(b)**2).sum(axis=-1)/2
        g=(b*a.conj()).sum(axis=-1)
        accept=p[M]
        other=p.sum()-accept
        wrong=1-p.sum()
        if mode=="pair":
            delta=abs(np.vdot(a,a)-np.vdot(b,b))
            assert delta<1.e-7
        if M==8:print(mode,"left right",fmt(np.vdot(a,a).real,np.vdot(b,b).real))
        vis=abs(g[M])/accept
        uncond=abs(g.sum())/p.sum()
        feed=abs(g).sum()/p.sum()
        if not face:
            assert np.max(abs(np.delete(a,M,axis=0)))<1e-10
            assert np.max(abs(np.delete(b,M+1,axis=0)))<1e-10
        print('M',M,'face',int(face),'t',t,
              'n0 other wrong V0 Vall Vfeed',fmt(accept,other,wrong,vis,uncond,feed))
        if M==8:
            for phase in (1,-1):
                rows=[]
                for s in [1,-1]:
                    whole=abs(X+s*phase*Y)**2/4
                    target=whole[:,final].sum(axis=-1)
                    rows.extend((target[M],target.sum()-target[M],whole.sum()-target.sum()))
                assert abs(sum(rows)-1)<1e-10
                print('  phase',phase,'ports',fmt(*rows))
def fmt(*arr):
    return ' '.join('%.8f'%(0 if abs(v)<5e-9 else v) for v in arr)
arms=[arm([0,1]),arm([2,3])]
for M in (2,4,6,8):
    for face in (False,True): score(M,face,arms,"single")
for face in (False,True): score(8,face,arms,"pair")
null=evolve(4,arm([]),True)
assert np.max(abs(null[:,:,final]))<1e-10
print('hops off: zero arrival')
