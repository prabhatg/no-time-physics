"""Measured charge modulo four, determinant and independent Fock sums."""
from waves import *
from itertools import product
def config(kind,nu):
    S,Z,_,w,_=scatter(kind,nu,.05)
    r=np.exp(-mu*(nu+w*Z)/T)
    return S,Z.astype(int),r,w*mu/T
def pgf(S,Z,r,z):
    return np.prod(1-r)/np.linalg.det(np.eye(len(Z))-S.conj().T@((complex(z)**Z)[:,None]*S)*(r*complex(z)**(-Z)))
def law(a,u,v,z):
    return 1/(1+sum(t*(1-(z**k+np.exp(-k*a)*z**(-k))/(1+np.exp(-k*a))) for k,t in [(1,u),(2,v)]))
def infer(G):
    u=(1/G(-1).real-1)/2
    h=1/G(1j)
    v=(h.real-1-u)/2
    a=2*np.arctanh(-h.imag/u) if u>1e-10 else None
    return a,u,v
def states(d,n):
    if d==1:return [(n,)]
    return [(i,)+j for i in range(n+1) for j in states(d-1,n-i)]
def fock(S,Z,r,N):
    # Construct the next total number sector by applying one creation operator.
    d=len(r)
    U=np.ones((1,1),complex)
    old=[(0,)*d]
    for n in range(N+1):
        if n:
            new=states(d,n)
            idx={x:i for i,x in enumerate(new)}
            prev={x:i for i,x in enumerate(old)}
            m=np.array(new)
            col=m.argmax(axis=1)
            low=m-np.eye(d,dtype=int)[col]
            inds=[prev[tuple(x)] for x in low]
            tmp=U[:,inds]/np.sqrt(m.max(axis=1))
            U=np.zeros((len(new),len(new)),complex)
            for i in range(d):
                hi=np.array(old)+np.eye(d,dtype=int)[i]
                U[[idx[tuple(x)] for x in hi]]+=tmp*S[i,col]*np.sqrt(hi[:,i,None])
            old=new
        c=np.array(old)@Z
        P=abs(U)**2
        assert abs(P.sum(axis=0)-1).max()<1e-9
        w=np.prod(1-r)*np.prod(r**np.array(old),axis=1)
        yield c[:,None]-c,P,w
def histogram(S,Z,r,N):
    y=np.zeros(4*N+1)
    for J,P,w in fock(S,Z,r,N):
        y+=np.bincount(J.ravel()+2*N,weights=(P*w).ravel(),minlength=len(y))
    return np.arange(-2*N,2*N+1),y
def residues(G,k=4):
    return np.fft.fft([G(np.exp(2j*pi*t/k)) for t in range(k)]).real/k
def measure(kind,nu,N):
    S,Z,r,a=config(kind,nu)
    G=lambda z:pgf(S,Z,r,z)
    J,p=histogram(S,Z,r,N)
    b,u,v=infer(G)
    n=r/(1-r)
    L=S.conj().T@np.diag(Z)@S-np.diag(Z)
    M=(L.diagonal()@n).real
    V=np.sum(abs(L)**2*n[:,None]*(1+n[None,:]))
    out(kind,nu,'mod4',*np.round(residues(G),12))
    out('weights and inferred affinity',abs(round(u,10)),abs(round(v,10)),b)
    out('trace M V',round(M,10),round(V,10))
    if b is None:
        assert kind=='A'
        return
    pred=u*np.tanh(b/2)+2*v*np.tanh(b)
    assert abs(pred-M)<1.e-7 and abs(V-pred**2-u-4*v)<1.e-7 and abs(a-b)<1.e-7
    if nu==1.5:assert abs(V-M**2-M/np.tanh(a/2))<1e-7
    assert abs(J@p-M)<1.e-7 and abs((J*J)@p-M*M-V)<1.e-7 and abs(1-p.sum())<1e-10
    for t in [pi/3,pi/5]:
        z=np.exp(1j*t)
        result=law(b,u,v,z)
        assert max(abs(G(z)-result),abs(p@(z**J)-result))<1e-7
        out('held',t,result.real,result.imag)
    out('Fock cutoff',N,'P0 Pabs>=4',p[J==0][0],p[abs(J)>=4].sum())
    out('classical independent input V',abs(L.diagonal().real)@n if nu==1.5 else np.sum(abs(S)**2*(Z[:,None]-Z)**2*n))
    out('two unresolved identical modes',*infer(lambda z:G(z)**2))
if __name__=='__main__':
    measure('B',1.5,45)
    measure('B',2.5,36)
    measure('A',1.5,3)
    measure('A',2.5,3)
