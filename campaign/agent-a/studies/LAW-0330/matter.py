from chains import abelian,setup
import numpy as np
from scipy.linalg import eigh,norm
from scipy.optimize import brentq
def experiment(n,fn):
    T,V,Cas,N=fn(n,np.ones(n-1))
    mask=np.eye(len(N))
    if Cas is not None:
        c,U=eigh(Cas.toarray())
        mask=U[:,abs(c)<1e-8]
        assert max(norm(Cas@mask),norm(Cas@(T@mask)),norm(Cas@(V@mask)))<1e-9
    M=mask.T@((N@((-1.)**np.arange(n)))[:,None]*mask)
    T=mask.T@(T@mask);V=mask.T@(V@mask)
    assert np.ptp(N.sum(axis=1))==0
    if Cas is not None:assert norm(Cas@((N@((-1.)**np.arange(n)))[:,None]*mask))<1e-8
    pieces=[]
    for j in range(n-1):
        e=fn(n,np.eye(n-1)[j])[1]
        pieces.append(mask.T@(e@mask))
    assert norm(sum(pieces)-V)<1e-10
    for j in range(n-1):
        for k in range(j):assert norm(pieces[j]@pieces[k]-pieces[k]@pieces[j])<1e-10
    # Divide all sites into three contiguous groups carrying all the bonds.
    groups=np.array_split(np.arange(n-1),3)
    Y=[sum(pieces[j] for j in cut) for cut in groups]
    for mass in [0,.3]:
        for g in [0.,1.]:
            H=T+g*V+mass*M
            E,U=eigh(H)
            m=E[1]-E[0]
            assert m>1e-7
            def action(t):return np.exp(-t)*T+g*np.exp(t)*V+mass*M
            trace=2*g*V+mass*M
            assert norm(H+(action(1e-5)-action(-1e-5))/2e-5-trace)<1e-7
            for b in [.8,10.]:
                w=np.exp(-b*(E-E[0])/m);w/=w.sum()
                rho=(U*w)@U.T
                def center(O):return O-np.eye(len(E))*np.trace(rho@O)
                def val(O):return np.trace(rho@O)
                # Site groups include each staggered mass term exactly once.
                A=[]
                for i,cut in enumerate(np.array_split(np.arange(n),3)):
                    Mi=mask.T@((N[:,cut]@((-1.)**cut))[:,None]*mask)
                    A.append(center(2*g*Y[i]+mass*Mi))
                assert norm(sum(A)-center(trace))<1e-9
                assert max(norm(A[i]@A[i-1]-A[i-1]@A[i]) for i in range(3))<1e-9
                pair=np.array([val(A[i]@A[i-1]) for i in range(3)])
                y=val(A[0]@A[1]@A[2])
                v=val(center(trace)@center(trace))
                print(fn.__name__,n,mass,g,b,'variance pairs third',v,*pair,y)
                if mass==g==0:assert v==y==0
if __name__=='__main__':
    for fn in (abelian,setup):
        for n in (4,6):experiment(n,fn)
