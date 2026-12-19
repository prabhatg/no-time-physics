"""Finite switching on the central inertial worldline. Derivative coupling."""
from chains import setup,abelian,graph
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import xlogy
import numpy as np
pi=np.pi
def pulse(y):
    return (6*np.sinc(y/pi)+4*(np.sinc(y/pi-1)+np.sinc(y/pi+1))+np.sinc(y/pi-2)+np.sinc(y/pi+2))/8
def detector(E,T,M):
    def F(g):
        return quad(lambda k:k*pulse(T*(k+g))**2*T*T,0,M,epsabs=1e-11,epsrel=1e-10)[0]
    return F(E)/F(-E)
for T in [1.,.5]:
    for gap in [1.,2.]:
        a=detector(gap,T,160)
        assert abs(a-detector(gap,T,80))<1e-6
        print('T gap finite thermal',T,gap,a,np.exp(-pi*gap))
def state(s,n):
    T,V,C,N=(setup if s else abelian)(n,np.ones(n-1),unit=True)
    T=T.toarray()*n/(2*np.sqrt(2))
    V=V.toarray()*2*np.sqrt(2)/n
    M=np.diag(N@((-1.)**np.arange(n)))*(.75 if s else 1)
    H=T+V+M
    if s:
        c,Q=eigh(C.toarray())
        P=Q[:,abs(c)<1.e-8]
        e,Z=eigh(P.T@H@P)
        psi=P@Z[:,0]
    else:
        e,Z=eigh(H)
        psi=Z[:,0]
        L=graph(n,0,0)[1]
        # J_l = -i[H,N_{<=l}] is outward current.
        def profile(h,p):
            j=[-1j*(h*l[None,:]-l[:,None]*h) for l in L.T]
            z=np.zeros_like(h)
            for i,Q in enumerate(N.T):
                assert np.max(abs(1j*(h*Q[None,:]-Q[:,None]*h)-((j[i-1] if i else z)-(j[i] if i<n-1 else z))))<1e-12
            b=np.stack([J@p for J in j])
            return (b@b.T.conj()-np.outer(b@p,(b@p).conj())).real
        A=profile(H,psi); B=profile(H-V,eigh(H-V)[1][:,0])
        print('current n relative deviation',n,np.linalg.norm(A-B)/np.linalg.norm(B))
    assert e[1]-e[0]>1e-8
    ent=[]
    for l in range(n-1):
        if s:
            w=np.eye(n-1)[l];V=setup(n,w,unit=True)[1]
            c,U=eigh(V.toarray()*4)
            labels=np.rint(np.sqrt(1+4*c)).astype(int)
            assert np.max(abs(labels**2-1-4*c))<1e-8
            weights=(U.T@psi)**2
        else: labels=L[:,l];weights=psi**2
        pp=np.array([weights[labels==q].sum() for q in np.unique(labels)])
        sh=-xlogy(pp,pp).sum()
        rep=pp@np.log(np.unique(labels)) if s else 0.
        ent.append(rep if s else sh)
        print('color n cut Shannon rep',s,n,l+1,sh,rep)
    if n==6:assert abs(ent[n//2-1]-(.247 if s else .490))<.002
    print('center covers',s,n,max(abs(np.array(ent)/ent[n//2-1]-1))<.05)
for n in [4,6]:
    for s in [0,1]:state(s,n)
