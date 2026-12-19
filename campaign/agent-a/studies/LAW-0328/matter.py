from chains import abelian,setup
from source import *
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
    H=T+V+.3*M
    E,U=eigh(H)
    d=E[1]-E[0];P=U.T@(T-V)@U
    assert min(np.diff(E[:3]))>1e-7 and abs(P[1,0])>1e-9
    spacing=(E[2]-E[1])/d
    coupling=abs(P[1,2]/P[1,0])
    print(fn.__name__,n,len(E),'gap spacing coupling higher share',d,spacing,coupling,(P[2:,0]@P[2:,0])/(P[1:,0]@P[1:,0]))
    print('passes',bool(abs(spacing-1)<.01),bool(abs(coupling/np.sqrt(3)-1)<.01))
    for ratio in [1.,1.25]:
        def drive(L,step):
            w=d*ratio/L
            def rhs(t,y):return -1j*((E-E[0])*y-.01*np.sin(w*t)*(P@y))/L
            res=solve_ivp(rhs,(0,8*pi/w),np.eye(1,len(E),dtype=complex)[0],method='DOP853',atol=1e-13,rtol=1e-11,max_step=step/w)
            assert res.success
            y=abs(res.y[:,-1])**2
            assert abs(sum(y)-1)<1e-9
            return y
        y=drive(1.,.1)
        err=max(abs(y-drive(2.,.05)))
        assert err<1e-9
        print('drive ratio P1 P2+ scaled error',ratio,y[1],sum(y[2:]),err)
if __name__=='__main__':
    for fn in (abelian,setup):
        for n in (4,6):experiment(n,fn)
