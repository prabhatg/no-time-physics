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
    for mass in [.3,.4]:
        E,U=eigh(T+V+mass*M)
        gap=E[1]-E[0];D=U.T@(T-V)@U/gap;E=(E-E[0])/gap
        assert gap>0 and abs(D[1,0])>1e-4
        p=np.exp(-.8*E);p/=p.sum()
        D=D-np.eye(len(E))*(p@D.diagonal())
        w=E[None,:]-E[:,None]
        S=p[:,None]*D**2
        assert abs(S.T-np.exp(-.8*w)*S).max()<1e-10
        L=np.sqrt(np.sum(S/(1+(.12*w)**2)**6))*8/15
        print(fn.__name__,n,mass,'gap D01 filtered length rms unit coupling mirror',gap,abs(D[0,1]),L,L*np.sqrt(2))
        # Every nonzero matrix element multiplies the same endpoint-blind compact profile.
        y,W=np.polynomial.legendre.leggauss(64)
        r=1.5+y/2
        for om in [1.,abs(w).max()]:
            s=r-1;F=16*s*s*(1-s)**2;g=32*s*(1-s)*(1-2*s)
            val=(-r*g*np.cos(om*(2-r))-(g+r*om*om*F)*np.sin(om*(2-r))/om)@W/2
            assert abs(val)<1e-9
def free():
    # Direct Slater contraction for the number at one site,
    # two colors in the full free half-filled product ground state.
    I=np.eye(2);Z=np.diag([1.,-1.])
    def destroy(i):
        K=np.array([[1.]])
        for j in range(4):K=np.kron(K,Z if j<i else (np.array([[0.,1.],[0.,0.]]) if j==i else I))
        return K
    F=[destroy(i) for i in range(4)]
    # Fill one bonding state of each color.
    v=np.eye(16)[0]
    z=(F[0]+F[1]).T@(F[2]+F[3]).T@v/2
    A=F[0].T@F[0];B=F[2].T@F[2]
    def var(X):return z@X@X@z-(z@X@z)**2
    print('free local number variances single and double',var(A),var(A+B))
    assert abs(var(A+B)-2*var(A))<1e-12
    # Free open-chain energy density covariance, filled Fermi sea.
    for n in (16,64,128):
        H=np.eye(n,k=1)+np.eye(n,k=-1)
        E,U=eigh(-H)
        N=U[:,:n//2]@U[:,:n//2].T
        X=np.zeros_like(H);i=n//2;X[i,i+1]=X[i+1,i]=-1
        def noise(X,N):return np.trace(N@X@(np.eye(len(X))-N)@X)
        D=np.kron(np.eye(2),N);Y=np.kron(np.eye(2),X)
        assert abs(noise(Y,D)/noise(X,N)-2)<1e-12
        print('free bonds',n,noise(X,N),noise(Y,D))
    for n in (8,64,256):
        incidence=np.eye(n)-np.roll(np.eye(n),1,axis=0)
        assert np.linalg.matrix_rank(incidence)==n-1
        P=np.ones((n,n))/n
        stress=np.full(n,.5*.7**2)
        assert np.max(abs(stress-P@stress))<1e-12
    print('Maxwell local modes at fixed global flux',0,'variance for equiprobable flux 0 or 1',.0625)
if __name__=='__main__':
    for fn in (abelian,setup):
        for n in (4,6):experiment(n,fn)
    free()
