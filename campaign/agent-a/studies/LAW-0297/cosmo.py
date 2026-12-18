"""Conditional distances and history evidence. All quoted fits are numerical."""
import numpy as np
from scipy.special import roots_legendre, gammaln
from scipy.optimize import least_squares
from scipy.stats import chi2

m,rad,light=.143,.0000418,2997.92458
zstar,rstar,rd=1089.95,144.39,147.05
nodes=np.array([0.,.5,1.])
sn=np.log1p([.07,.20,.35,.55,.9,1.5])
obs=np.array([1.003,.901,.887,.732,.656,.342])
err=np.array([.023,.017,.029,.033,.052,.079])
corr=np.array([[1,0,0,0,0,0],[.39,1,0,0,0,0],[.53,-.14,1,0,0,0],
               [.37,.37,-.16,1,0,0],[.01,-.08,.17,-.39,1,0],
               [-.02,-.08,-.07,.15,-.19,1]])
whiten=np.linalg.inv(np.linalg.cholesky((corr+corr.T-np.eye(6))*np.outer(err,err)))
tb=np.log1p(.295)
cuts=chi2.ppf(.95,[6,8])
def quad(n,a,b):
    z,w=roots_legendre(n)
    return (a+b)/2+(b-a)*z/2, w*(b-a)/2
def matter(t):
    return m*np.exp(3*t)+rad*np.exp(4*t)
def model(mu,width=1,n=18):
    low,wl=quad(n,0,1)
    high,wh=quad(n,1,np.log1p(zstar))
    bao,wb=quad(n,0,tb)
    t=np.r_[sn,tb,1.,bao,low]
    T=matter(t)
    if mu:
        def K(a,b):
            return np.exp(-mu*(a[:,None]-b[None,:])**2/2)
        L=np.linalg.cholesky(K(nodes,nodes))
        basis=np.linalg.solve(L,K(nodes,t))
        assert np.allclose(np.linalg.solve(L,K(nodes,nodes)),L.T)
    def residual(samples):
        h=samples[:,:1]
        if mu:
            x0=np.arctanh(1-(m+rad)/h**2)
            X=np.hstack((x0,samples[:,1:]))@basis
            # (1-tanh X)^(-1)=(1+exp(2X))/2
            lam=T[7:8]*np.expm1(2*X[:,7:8])/2
            inv=np.sqrt((1-np.tanh(X))/T)
        else:
            lam=h*h-m-rad
            inv=1/np.sqrt(T+lam)
        cmb=(inv[:,8+n:]@(wl*np.exp(low))
             +(1/np.sqrt(matter(high)+lam))@(wh*np.exp(high)))
        dm=inv[:,8:8+n]@(wb*np.exp(bao))
        dv=light*np.cbrt(.295*dm**2*inv[:,6])/rd
        angle=100*rstar/(light*cmb)
        return np.column_stack(((inv[:,:6]*h-obs)@whiten.T,
                  (dv-7.942)/.075,(angle-1.04109)/(.00030*width)))
    return residual

def score(mu,width=1,n=18):
    f=model(mu,width,n)
    dim=3 if mu else 1
    seed=297601+500*mu+width
    rng=np.random.default_rng(seed)
    def likelihood(y):
        return f(y[None,:])[0]
    def full(y):
        return np.r_[likelihood(y),y[1:]]
    start=np.zeros(dim);start[0]=.67
    fits=[least_squares(fun,start,bounds=([.55]+[-7]*(dim-1),[.85]+[7]*(dim-1)),
                        ftol=1.e-12,xtol=1.e-12) for fun in (likelihood,full)]
    assert all(r.success for r in fits)
    values=likelihood(fits[0].x)
    mode=fits[1]
    # A normalized Student proposal centered on the posterior mode. In exact
    # arithmetic J.T@J is positive definite for the supplied parameters.
    scale=1.2*np.linalg.cholesky(np.linalg.inv(mode.jac.T@mode.jac))
    nu=6
    const=(gammaln((nu+dim)/2)-gammaln(nu/2)-dim*np.log(nu*np.pi)/2
           -np.log(np.diag(scale)).sum())
    rows=[]
    for j in range(8):
        z=rng.normal(size=(4096,dim))
        z*=np.sqrt(nu/rng.chisquare(nu,size=(4096,1)))
        x=mode.x+z@scale.T
        lp=-np.log(.30)-.5*((x[:,1:]**2).sum(1)+(dim-1)*np.log(2*np.pi))
        lq=const-(nu+dim)*np.log1p((z*z).sum(1)/nu)/2
        ok=(x[:,0]>=.55)&(x[:,0]<=.85)
        u=np.zeros(len(x));u[ok]=np.exp(lp[ok]-lq[ok])
        q=np.full(len(x),np.inf);q[ok]=(f(x[ok])**2).sum(1)
        a=u*np.exp(-q/2)
        rows.append([a.mean(),(u*(q<=cuts[1])).mean(),(a*a).mean()])
    rows=np.array(rows)
    z,p,e2=rows.mean(0)
    sz,sp=rows.std(0,ddof=1)[:2]/np.sqrt(len(rows))
    print('mu=%d width=%d nodes=%d optimum h=%.6f local chi2 SN BAO CMB total'%(
        mu,width,n,fits[0].x[0]),'%.4f %.4f %.4f %.4f'%(
        values[:6]@values[:6],values[6]**2,values[7]**2,values@values))
    print('Z %.5g se %.2g joint fraction %.5g se %.2g ESS %.0f'%(
        z,sz,p,sp,32768*z*z/e2))
    assert z*z/e2>.05
    return z,sz,p,sp
def direct(mu):
    rng=np.random.default_rng(297903+mu)
    f=model(mu)
    rows=[]
    N=131072
    for _ in range(N//4096):
        x=rng.normal(size=(4096,3 if mu else 1));x[:,0]=rng.uniform(.55,.85,len(x))
        chi=f(x)**2
        q=chi.sum(1)
        rows.append(np.column_stack((chi[:,:6].sum(1)<=cuts[0],q<=cuts[1],np.exp(-q/2))))
    data=np.vstack(rows)
    print('prior mu=%d N=%d hits SN joint'% (mu,N),*(int(a) for a in data[:,:2].sum(0)))
    print('fractions SN joint and mean Z','%.5g %.5g %.5g'%tuple(data.mean(0)),
          'se','%.3g %.3g %.3g'%tuple(data.std(0,ddof=1)/np.sqrt(N)))
    return data
if __name__=='__main__':
    print('95 percent thresholds SN joint %.6f %.6f'%tuple(cuts))
    for mu in [0,3]:
        direct(mu)
    for w,n,models in [(1,18,[0,3,1,9]),(2,18,[0,3]),(1,36,[0,3])]:
        for mu in models:
            z,sz,p,sp=score(mu,w,n)
            if not mu:z0,s0=z,sz
            else:
                print('BF(E/L) %.6g se %.2g'% (z/z0,z/z0*np.hypot(sz/z,s0/z0)))
    # Use direct scalar quadrature in the one-dimensional reference as a control.
    from scipy.integrate import quad as integrate
    from scipy.optimize import brentq
    f=model(0,n=36)
    def cost(h):
        v=f(np.array([[h]]))[0]
        return v@v
    gaps=np.linspace(.55,.85,301)
    hits=[brentq(lambda h:cost(h)-cuts[1],a,b) for a,b in zip(gaps[:-1],gaps[1:])
          if (cost(a)-cuts[1])*(cost(b)-cuts[1])<0]
    assert len(hits)==2
    Z=integrate(lambda h:np.exp(-cost(h)/2)/.3,.55,.85,
                points=hits,epsabs=1e-13)[0]
    print('control LCDM quad Z %.9g joint fraction %.9g'%(Z,(hits[1]-hits[0])/.3))
    assert abs(Z-z0)<5*s0
