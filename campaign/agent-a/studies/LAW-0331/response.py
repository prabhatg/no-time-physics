"""Unstrained equilibrium data -> isentropic second and third derivatives.
All energies in chain units. An implicit tensor product shares a single beta."""
import numpy as np
from functools import lru_cache
from scipy.linalg import eigh,expm
from chains import setup,abelian
@lru_cache(None)
def components(col,n):
    T,V,C,N=(setup if col else abelian)(n,np.ones(n-1))
    M=np.diag(N@((-1.)**np.arange(n)))
    t,v=T.toarray(),V.toarray()
    if col:
        c,Q=eigh(C.toarray())
        P=Q[:,abs(c)<1e-8]
        assert np.max(abs(C@P))<1e-10
        for X in (t,v,M):assert np.max(abs(C@(X@P)))<1e-9
        return tuple(P.T@X@P for X in (t,v,M))
    assert np.ptp(N.sum(1))==0
    return t,v,M
def cell(col,n,m):
    T,V,M=components(col,n)
    return T,V,m*M
def spectrum(c,L):
    T,V,R=c
    return np.linalg.eigvalsh(T/L+L*V+R)
def prob(E,b):
    z=np.exp(-b*(E-E.min()))
    return z/z.sum()
def state(c,b):
    T,V,R=c
    E,Q=eigh(T+V+R)
    p=prob(E,b)
    S=-p@np.log(p)
    A=Q.T@(V-T)@Q
    U=p@E; a=p@A.diagonal()
    EC=E-U; AC=A-a*np.eye(len(E))
    # Degenerate blocks use the continuous limit of divided differences.
    gap=E[None,:]-E[:,None]
    same=abs(gap)<1e-9
    f=np.divide(p[:,None]-p[None,:],gap,out=np.zeros_like(gap),where=~same)
    W=(b*p[:,None])*same
    diag=np.sum(W*AC**2);off=np.sum(f*A**2)
    v=p@(EC**2);d=(p*EC)@AC.diagonal()
    r=p@(Q.T@R@Q).diagonal()
    assert v>0 and diag>=-1e-10 and off>=-1e-10
    return np.array([S,U,a,r,diag,off,v,d])
def expansion(c,b,q):
    # beta along the tangent is b(1+qt). Upper triangular block series.
    T,V,R=c
    H=T+V+R; A=V-T
    E,U=eigh(H)
    p=prob(E,b)
    d=len(p)
    H0=H-E[0]*np.eye(d)
    P=[-b*H0,-b*(A+q*H0),-b*(T+q*A),-b*(q-1)*T]
    G=sum(np.kron(np.eye(4,k=i),a) for i,a in enumerate(P))
    W=expm(G)[:d,:].reshape(d,4,d)
    z=np.einsum('iji->j',W)
    x,y,w=z[1:]/z[0]
    F0=p@E
    F1=-x/b-q*(F0-E[0])
    F2=-(y-x*x/2)/b-q*F1
    F3=-(w-x*y+x**3/3)/b-q*F2
    # Replace only the connected three-insertion piece with a classical
    # equal-time third moment. Lower/contact terms remain fully ordered.
    G0=G.copy()
    for i in (2,3):G0-=np.kron(np.eye(4,k=i),P[i])
    Z=expm(G0)[:d,:].reshape(d,4,d)
    x0,y0,w0=np.einsum('iji->j',Z)[1:]/z[0]
    cubic=6*(w0-x0*y0+x0**3/3)
    B=U.T@P[1]@U-x0*np.eye(d)
    naive=p@np.linalg.matrix_power(B,3).diagonal()
    return np.array([F0,F1,2*F2,6*(F2+F3),-(naive-cubic)/b])
def predict(cells,b):
    rows=np.array([state(c,b) for c in cells])
    S,U,a,r,diag,off,v,d=rows.sum(0)
    D=(a-U)/2;la=-(a+U)/2
    Kp=-r-off;Kt=Kp-diag;K=Kt+b*d*d/v
    Ksep=Kt+b*np.sum(rows[:,7]**2/rows[:,6])
    assert Kt<=K+1e-8 and K<=Ksep+1e-8 and Ksep<=Kp+1e-8
    u,w,x,J,err=sum(expansion(c,b,-d/v) for c in cells)
    assert np.max(abs(np.array([u-U,w-a,x+2*D-K])))<1e-7
    return np.array([S,D,la,Kt,K,Ksep,Kp,J,err])
def run():
    out=[]
    for n in (4,6):
        for m in (0.,.3,1.,3.):
            for b in (.5,2.):
                both=[cell(c,n,m) for c in (0,1)]
                for group,subset in enumerate((both[:1],both[1:],both)):
                    z=predict(subset,b)
                    if not m:assert z[4]<1e-9
                    print('n m beta group S D vacuum K_T K_S K_sep K_pop J naive_error',n,m,b,group,*z,flush=True)
                    out.append([n,m,b,group,*z])
    np.savetxt('pred.dat',out,fmt='%.16g')
if __name__=='__main__':run()
