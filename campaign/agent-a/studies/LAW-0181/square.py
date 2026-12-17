"""Physical four-site gauge and Wilson transfer. Both irreducible plane spinors."""
import numpy as np
from itertools import combinations
from scipy.sparse.linalg import eigsh, LinearOperator
from functools import lru_cache
m=.1
r=np.exp(-8*np.arcsinh(m/2))
def blocks(t,sign):
    # cycle x,y,-x,-y; two inequivalent Clifford representations
    B=(3+m)*np.eye(4,dtype=complex)
    C=np.zeros_like(B)
    for j,u in enumerate([1,1j*sign,-1,-1j*sign]):
        z=np.exp(1j*t) if j==3 else 1
        h=(j+1)%4
        B[j,h]-=z/2
        B[h,j]-=z.conjugate()/2
        C[j,h]+=z*u/2
        C[h,j]-=z.conjugate()*u/2
    # D_4 psi_t = [B C; -C* B] psi_t - [upper_{t-1};lower_{t+1}]
    inv=np.linalg.inv(B)
    Q=np.block([[inv,-inv@C],[-C.conj().T@inv,B+C.conj().T@inv@C]])
    return B,C,Q
def determinant():
    for angles in [[.13,.24,-.82,1.4],[1.3,-1.5,.4]]:
        for sign in (1,-1):
            A=np.zeros((8*len(angles),)*2,complex)
            P=np.eye(8)
            f=1
            for j,t in enumerate(angles):
                B,C,Q=blocks(t,sign)
                s=8*j
                A[s:s+8,s:s+8]=np.block([[B,C],[-C.conj().T,B]])
                n=8*((j+1)%len(angles))
                Z=(1 if n==0 else -1)*np.eye(4)
                A[n:n+4,s:s+4]=Z
                A[s+4:s+8,n+4:n+8]=Z
                P=Q@P
                f*=np.linalg.det(B)
                assert np.linalg.eigvalsh(Q).min()>0
            ratio=f*np.linalg.det(np.eye(8)+P)/np.linalg.det(A)
            print('determinant',len(angles),sign,round(abs(ratio),10))
            assert abs(ratio-1)<1e-9
@lru_cache(None)
def occupation(q):
    ids=np.array(list(combinations(range(8),q)),dtype=int)
    n=np.eye(4,dtype=int)[ids%4].sum(axis=1)
    return ids,n
@lru_cache(None)
def exterior(J,q,sign):
    ids,_=occupation(q)
    t=2*np.pi*np.arange(J)/J
    out=[]
    for theta in t:
        B,C,Q=blocks(theta,sign)
        compound=np.linalg.det(Q[ids[:,None,:,None],ids[None,:,None,:]])
        out.append(np.linalg.det(B)*compound)
    f=np.array(out)
    assert np.max(abs(f-np.swapaxes(f.conj(),-1,-2)))<1e-7
    assert np.max(abs(np.fft.fft(f,axis=0)[2:-1]))<1.e-8
    return f/1.e4
def physical(M,extra=0,J=None):
    J=J or 4*M+12
    a,b=4+extra,4
    na,nb=occupation(a)[1],occupation(b)[1]
    q=na[:,None,:]+nb[None,:,:]-2
    q[:,:,0]-=extra
    assert np.max(abs(q.sum(axis=2)))==0
    # E_i-E_{i-1}=q_i. Last edge factor in forward hop is exp(-i theta).
    E=q.cumsum(axis=2)[None]+np.arange(-M,M+1)[:,None,None,None]
    root=r**(abs(E).sum(axis=-1)/2)
    plus=exterior(J,a,1)
    minus=exterior(J,b,-1).transpose(0,2,1).copy()
    t=2*np.pi*np.arange(J)/J
    # spatial weight normalized by its maximum
    L=2*M+4
    W=(1-r)/(1+r)*(1+2*sum(r**i*np.cos(i*t) for i in range(1,L+1)))
    def apply(v,power=0):
        z=v.reshape(root.shape)*root
        Z=np.fft.ifft(z,n=J,axis=0)
        Z=(plus@Z@minus)*(W*np.sin(t)**power)[:,None,None]
        return (root*np.fft.fft(Z,axis=0)[:len(root)]).ravel()
    return root,q,apply
def probe(M,extra=0,J=None):
    root,q,apply=physical(M,extra,J)
    H=LinearOperator((root.size,)*2,matvec=apply,dtype=complex)
    z=np.zeros_like(root,dtype=complex)
    z[M]=np.eye(root.shape[1],root.shape[2])
    # arbitrary nonzero deterministic seed
    z+=np.random.default_rng(181).standard_normal(z.shape)*.01
    lam,U=eigsh(H,k=2,which='LA',v0=z.ravel(),tol=2e-9,ncv=12)
    i=np.argmax(lam)
    l=lam[i]
    v=U[:,i]
    if M==18:assert np.linalg.norm(apply(v)-l*v)<1e-12
    err=max(np.linalg.norm(apply(w)-p*w)/l for p,w in zip(lam,U.T))
    assert err<1e-7
    p=abs(v.reshape(root.shape))**2
    f=apply(v,1)/l
    mu=np.vdot(v,f)
    f-=mu*v
    c0=(np.vdot(v,apply(v,2))/l-abs(mu)**2).real
    c1=np.vdot(f,f).real
    c2=np.vdot(f,apply(f)).real/l
    assert c0>c1>c2>0
    rho=q[:,:,2]
    g=(rho-(rho*p).sum()).ravel()
    g=(v.reshape(root.shape)*g.reshape(q.shape[:2])).ravel()
    d0=np.vdot(g,g).real
    d1=np.vdot(g,apply(g)).real/l
    print('cut',M,'extra',extra,'J',J or 4*M+12,'dim',root.size,'lambda %.10g gap %.9g sin %.9g %.9g %.9g density %.9g %.9g edge %.3g'%(l,np.log(l/lam[1-i]),c0,c1,c2,d0,d1,p[[0,-1]].sum()),flush=True)
    assert d0>d1>0
    x=c1/c0
    var=c2/c0-x*x
    assert var>0
    a,b=.5*x,1.5*x
    eta=var/(.5*x)**2
    y=min(np.sin(-.5*np.log([a,b])))
    floor=2*c0*((1-eta)*y-eta)
    print('x %.9f variance %.10g escape %.8g retarded lower %.8g'%(x,var,eta,floor),flush=True)
    assert floor>0 or extra==1
    return l
if __name__=='__main__':
    determinant()
    for M in (2,4,6,9):
        g=probe(M)
        h=probe(M,1)
        print('charged sector excess %.9g'%np.log(g/h),flush=True)
    probe(18)
    probe(18,1)
