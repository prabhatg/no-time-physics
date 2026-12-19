import numpy as np
from chains import abelian,setup
from scipy.linalg import eigh,eigvalsh,norm
def test(n,fn):
    T,V,C,N=fn(n,np.ones(n-1))
    U=np.eye(len(N))
    if C is not None:
        c,z=eigh(C.toarray())
        U=z[:,abs(c)<1e-8]
        assert max(norm(C@U),norm(C@(T@U)),norm(C@(V@U)))<1e-9
    M=U.T@((N@(.3*(-1.)**np.arange(n)))[:,None]*U)
    T=U.T@(T@U);V=U.T@(V@U)
    e,Q=eigh(T+V+M)
    r=e-e[0]
    P=Q.T@(T-V)@Q
    p=P-P[0,0]*np.eye(len(e))
    def gap(a):return np.diff(eigvalsh(T*np.exp(-a)+V*np.exp(a)+M)[:2])[0]
    h=1e-5
    dif=(gap(h)-gap(-h))/(2*h)
    assert abs(dif+p[1,1])<1e-6 and min(np.diff(e[:3]))>1e-8
    v=p[:,0]@p[:,0]
    cost=max(-eigvalsh(np.diag(r)+s*p)[0] for s in [-1,1])
    print(fn.__name__,n,len(e),'gap stress FD vacuumVar offset',r[1],p[1,1],dif,v,cost)
    assert cost>0 and v>1e-8
    m=np.argmax(abs(p[:,0]))
    print('superposition commutator magnitude',m,abs(r[m]*p[m,0]),'omitted pair shift',-.04*v)
    def calc(a,g):
        R=np.diag(a)
        B=R-g/2*(R@R+R@p+p@R)
        Y=np.diag(g*a/(1+3*g*a))
        A=np.diag(2*a/3+np.log1p(3*g*a)/(9*g))-(Y@p+p@Y)/2
        return A,B
    for d in [0,cost+1e-6]:
        a=r+d
        A,B=calc(a,.04)
        lower=eigvalsh(A-np.diag(a/3))[0]
        if d:assert lower>=-1e-9
        print('offset quadratic_min sat_min bound_margin gaps',d,eigvalsh(B)[0],eigvalsh(A)[0],lower,*[np.diff(eigvalsh(L)[:2])[0] for L in (B,A)])
    pred=-.5*r[1]**2-r[1]*p[1,1]
    for L in calc(r,1e-5):
        slope=(np.diff(eigvalsh(L)[:2])[0]-r[1])/1e-5
        print('slope exact sampled error',pred,slope,abs(pred-slope))
    return r[1]
if __name__=='__main__':
    for n in [4,6]:
        for fn in [abelian,setup]:test(n,fn)
