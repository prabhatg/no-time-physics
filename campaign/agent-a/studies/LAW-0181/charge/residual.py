import numpy as np
from scipy.linalg import cholesky,svd
from math import pi,exp,acosh,sqrt
r=exp(-4*acosh(1+.1**2/2))
R=sqrt(r)
def bound(L,phi):
    J=4*L
    n=np.arange(-J,J+1)
    D=R**abs(n)
    g=.25
    def F(k):
        return np.where(k%4==0,r**(abs(k)/4),0.)
    k=n[:,None]-n[None,:]
    K=F(k)+g*(np.exp(1j*phi/4)*F(k-1)+np.exp(-1j*phi/4)*F(k+1))
    T=D[:,None]*K*D
    A=cholesky(K,lower=True)
    V,z,_=svd(D[:,None]*A,lapack_driver='gesvd')
    lam=z*z
    residual=np.linalg.norm(T@V-V*lam,axis=0)
    # absolute bound on transfer row elements, for any j or n outside box
    outer=(1+2*g)*r**(-.25)*sqrt(2*R**(3*(J+1))/(1-R**3)*(1+R)/(1-R))
    terr=2*outer
    I=(n%4==0)
    T0=D[I,None]*F(k[I][:,I])*D[None,I]
    w,O=np.linalg.eigh(T0)
    gap=w[-1]-w[-2]
    assert gap>2*terr
    init=2*(terr+np.linalg.norm(T0@O[:,-1]-w[-1]*O[:,-1]))/(gap-terr)
    for sharp in [False,True]:
        psi=np.zeros(len(n))
        if sharp:psi[J]=1
        else:psi[I]=O[:,-1]
        a=V.conj().T@psi
        keep=lam>1e-6
        # all omitted components are handled by norm, no logarithmic Lipschitz assumption.
        lost=2*np.linalg.norm(a[~keep])
        res=8*np.sum(abs(a[keep])*(outer+residual[keep])/lam[keep])
        prob=2*(res+lost+(0 if sharp else init))
        vec=V@(a*np.exp(4j*np.log(lam)))
        p=np.linalg.norm(vec[n%4==2])**2
        print(L,phi/pi,int(sharp),'outer %.2e gap %.6f lost %.2e retained %.2e P2 %.10f radius %.2e'%(outer,gap,lost,res,p,prob))
for M in [20,32]:
    for phi in [0,pi/2,pi]:bound(M,phi)
