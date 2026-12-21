"""Gaussian ground state of radial lattice. Exchange units c=hbar=a=1."""
import numpy as np
from scipy.linalg import eigh_tridiagonal as tri, cholesky, eigvalsh
from scipy.special import xlogy,ive
from scipy.optimize import brentq
from scipy.integrate import quad
from math import pi,fsum
xi0=1/6
class Sector:
    def __init__(self,n,M,l):
        r=np.arange(1.,M+1)
        lam=l*(l+1)
        d,U=tri(2+lam/r**2,-np.ones(M-1),lapack_driver='stev' if M<=128 else 'stevd')
        assert d.min()>0
        U=U[:n]
        om=np.sqrt(d)
        X=(U*(.5/om))@U.T
        P=(U*(om/2))@U.T
        # Symplectic spectrum sqrt(eig(XP)); symmetric representative
        C=cholesky(X,lower=True)
        occ=np.sqrt(eigvalsh(C.T@P@C))-.5
        assert occ.min()>-2e-10
        occ=occ.clip(min=0)
        self.entropy=sum(xlogy(1+occ,1+occ)-xlogy(occ,occ))
        self.l=l
        self.trX=np.trace(X)
        self.R=R=n+.5
        f=lambda t:(R**2-t*t)/(2*R)
        self.F=F=f(r[:n])
        edge=f(np.arange(n+1)+.5)
        self.v=edge[1:]+edge[:-1]+lam*F/r[:n]**2
        self.off=-edge[1:-1]*np.sqrt(F[1:]*F[:-1])
        self.base=F@P.diagonal()+self.v@X.diagonal()-2*edge[1:-1]@X.diagonal(1)
        self.multiplicity=2*l+1
        self.edgeX=X[-1,-1]
    def loss(self,xi,uncancelled=False):
        delta=(6*xi-1)/self.R
        v=self.v+delta
        if uncancelled:v[-1]-=2*xi
        ev,U=tri(self.F*v,self.off,lapack_driver='stev')
        if self.l==0 and xi<=0:return np.inf,np.nan
        if uncancelled and ev.min()<=0:return np.inf,np.nan
        assert ev.min()>0
        w=np.sqrt(ev)
        occ=1/np.expm1(np.minimum(2*pi*w,700))
        sigmax=self.F*((U*U)@((occ+.5)/w))
        dLogZ=(self.trX-sigmax.sum())*6/self.R
        H=self.base+delta*self.trX
        if uncancelled:
            H-=2*xi*self.edgeX
            dLogZ-=2*(self.edgeX-sigmax[-1])
        cost=pi*(H-fsum(w))-np.log(-np.expm1(-2*pi*w)).sum()-self.entropy
        assert cost>-2.e-8
        return cost,pi*dLogZ

def risk(modes,x,unc=False):
    losses=np.array([np.array(m.loss(x,unc))*m.multiplicity for m in modes])
    return losses.sum(axis=0)

def best(modes):
    b=brentq(lambda x:risk(modes,x)[1],.06,.4,xtol=1e-11)
    curvature=(risk(modes,b+1e-5)[1]-risk(modes,b-1e-5)[1])/2.e-5
    return b,curvature

def run(n,ratio=8):
    modes=[Sector(n,n*ratio,l) for l in range(n+1)]
    print('n wall',n,n*ratio)
    for end in (0,n//4,n):
        group=modes[:end+1]
        b,k=best(group)
        d=risk(group,b)[0]
        ref=risk(group,xi0)[0]
        print('lmax %2d xi %.7f curvature %.6f Dmin %.7f Dconformal %.7f'%(end,b,k,d,ref))
    print('D(0),D(.10),D(.20),D(.25)',*[format(risk(modes,t)[0],'.6f') for t in (0,.1,.2,.25)])
    print('s-wave D(1/6) omit edge compensation %.7f'%risk(modes[:1],xi0,True)[0])
    return b
def interior(j):
    # Infinite cubic lattice. Bessel/Schwinger heat kernel along a lattice axis.
    # X = (2 sqrt pi)^-1 integral t^-1/2 (exp(-tL))_0r dt.
    # P offsite = -(4 sqrt pi)^-1 integral t^-3/2 (exp(-tL))_0r dt.
    def moment(s):
        def g(z):
            t=j*j*np.exp(z)
            def heat(k):
                if t<1.e7:return ive(k,2*t)
                u=4*k*k
                return (1-(u-1)/(16*t)+(u-1)*(u-9)/(2*(16*t)**2)
                    -(u-1)*(u-9)*(u-25)/(6*(16*t)**3))/np.sqrt(4*pi*t)
            return t**s*heat(j)*heat(0)**2
        return quad(g,-35,15,epsabs=1.e-18,epsrel=1.e-10,limit=250)[0]
    # large-t Bessel leading term analytically, relative correction O(exp(-15))
    def tail(s):return (4*pi)**(-1.5)*(j*j*np.exp(15))**(s-1.5)/(1.5-s)
    y=(moment(-.5)+tail(-.5))/(moment(.5)+tail(.5))/24
    return (j*j-.25)*y,j*j*y

if __name__=='__main__':
    b=[run(n) for n in (8,16,32,64)]
    run(16,16)
    run(16,4)
    print('infinite cubic interior distance, xi_mid, xi_avg')
    for j in (1,2,4,8,16,32,64):
        print(j,'%.8f %.8f'%interior(j))
    # Infinite radial s wave via exact sine transform X, P=V X.
    for n in [8,16,32,64,128]:
        m=Sector(n,n+1,0)
        i=np.arange(1,n+2)
        j=i[:,None]
        h=np.r_[0,np.cumsum(1/(2*np.arange(2*n+2)+1))]/pi
        X=h[i+j]-h[abs(i-j)]
        P=2*X[:-1,:-1]-X[1:,:-1]-np.vstack((np.zeros(n),X[:-2,:-1]))
        assert np.allclose(P,P.T)
        m.trX=X[:-1,:-1].trace()
        # best() needs only trX for the score. Move base consistently.
        T=cholesky(X[:-1,:-1],lower=True)
        occ=(np.sqrt(eigvalsh(T.T@P@T))-.5).clip(min=0)
        m.entropy=sum(xlogy(1+occ,1+occ)-xlogy(occ,occ))
        m.base=m.F@P.diagonal()+m.v@X[:-1,:-1].diagonal()
        m.base+=2*(m.off/np.sqrt(m.F[1:]*m.F[:-1]))@X[:-1,:-1].diagonal(1)
        t,k=best([m])
        print('infinite s wave n xi Dmin',n,'%.9f %.8f'%(t,m.loss(t)[0]))
    print('W=1,-3 percentages %.7f %.7f change %.7f'%(100/(24*pi),-300/(24*pi),-400/(24*pi)))
