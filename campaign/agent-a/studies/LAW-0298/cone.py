"""Conditional distances and history evidence. All quoted fits are numerical."""
import numpy as np
from scipy.special import roots_legendre, gammaln
from scipy.optimize import least_squares
from scipy.stats import chi2

m,rad,light=.143,.0000418,2997.92458
zstar,rstar,rd=1089.95,144.39,147.05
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
# x=e^(-t/2). Lower edge x=0 is the initial singularity.
def segment(n,a,b):
    from numpy.polynomial.legendre import legvander
    u,w=roots_legendre(n)
    P=legvander(u,n)
    L=np.column_stack([1+u]+[(P[:,j+1]-P[:,j-1])/(2*j+1) for j in range(1,n)])
    # primitive at each interior node
    J=L@np.linalg.inv(P[:,:n])*(b-a)/2
    x,w=quad(n,a,b)
    def integrate(lam):
        f=2*x/np.sqrt(rad+m*x*x+lam*x**8)
        tail=f@w-(f@J.T).T
        return f@w,f*x**8*w,tail.T
    return x,integrate

def model(n=16,fixed=False):
    xm,xb=np.exp(-np.array([1,.5])/2)
    x1,early=segment(n*2,0,xm)
    x2,middle=segment(n,xm,xb)
    d=4*np.pi/3
    def cone(b,X):
        lam=b**2-m-rad
        _,w1,r1=early(lam)
        v1=d*(w1*r1**3).sum(1)
        eta,w2,r2=middle(lam+(0 if fixed else X*(2+4*np.log(x2))))
        v2=d*((w1*(r1+eta[:,None])**3).sum(1)+(w2*r2**3).sum(1))
        assert np.all(v2>v1)
        return v1,v2
    ts,ws=[],[]
    for a,b in [(0,tb),(tb,.5),(.5,1),(1,np.log1p(zstar))]:
        t,w=quad(n,a,b)
        ts.extend(t);ws.extend(w*np.exp(t))
    t=np.r_[sn,tb,ts]
    m0=matter(t)-m-rad
    f1=np.maximum(0,1-np.abs(2*t-1))
    f2=np.maximum(0,1-2*t)
    def residual(x):
        b,X,Y=x.T
        h=np.sqrt(b*b+Y)
        inv=1/np.sqrt(b[:,None]**2+m0+X[:,None]*f1+Y[:,None]*f2)
        cmb=inv[:,7:]@ws
        dm=inv[:,7:7+n]@ws[:n]
        dv=light*np.cbrt(.295*dm**2*inv[:,6])/rd
        angle=100*rstar/(light*cmb)
        return np.column_stack(((inv[:,:6]*h[:,None]-obs)@whiten.T,
               (dv-7.942)/.075,(angle-1.04109)/.00030))
    return cone,residual

def valid(x):
    b,X,Y=x.T
    # M(t)+piecewise linear density is strictly convex on each segment.
    ok=(b*b+Y>0)&(matter(.5)+b*b-m-rad+X>0)&(b>=.55)&(b<=.85)
    for a,r,s in [(0,Y,2*(X-Y)),(.5,X,-2*X)]:
        def derivative(t):return 3*m*np.exp(3*t)+4*rad*np.exp(4*t)
        idx=np.where(ok & (derivative(a)<-s)&(derivative(a+.5)>-s))[0]
        if idx.size:
            v=np.log(-s[idx]/(3*m))/3
            for _ in range(4):
                v-=(derivative(v)+s[idx])/(9*m*np.exp(3*v)+16*rad*np.exp(4*v))
            ok[idx]&=matter(v)+b[idx]**2-m-rad+r[idx]+s[idx]*(v-a)>0
    return ok

def score(n,alpha,fixed=False):
    cone,f=model(n,fixed)
    def logprior(x):
        b,X,Y=x.T
        V,W=cone(b[:,None],X[:,None])
        a=X*V
        c=Y*W-a
        return -np.log(.3*2*np.pi*alpha**2)+np.log(W)+.5*np.log(V/(W-V))-.5*(a*a/V+c*c/(W-V))/alpha**2
    opt=least_squares(lambda x:f(x[None])[0],[.67,0,0],ftol=1e-13,xtol=1e-13)
    assert opt.success and valid(opt.x[None])[0]
    r=opt.fun
    print('n',n,'alpha',alpha,'fixed',fixed,'fit b,X,Y',*('%.6f'%v for v in opt.x))
    print('local chi2 SN BAO CMB total','%.5f %.5f %.5f %.5f'%(r[:6]@r[:6],r[6]**2,r[7]**2,r@r))
    # Importance sampling in density increments X and Y, not innovations.
    scale=1.3*np.linalg.cholesky(np.linalg.inv(opt.jac.T@opt.jac))
    nu=5
    const=(gammaln((nu+3)/2)-gammaln(nu/2)-1.5*np.log(nu*np.pi)
           -np.log(np.diag(scale)).sum())
    rows=[]
    rng=np.random.default_rng(298340)
    for j in range(12):
        z=rng.normal(size=(4096,3))
        z*=np.sqrt(nu/rng.chisquare(nu,size=(4096,1)))
        x=opt.x+z@scale.T
        lq=const-(nu+3)*np.log1p((z*z).sum(1)/nu)/2
        ok=valid(x)
        u=np.zeros(len(x));u[ok]=np.exp(logprior(x[ok])-lq[ok])
        q=np.full(len(x),np.inf);q[ok]=(f(x[ok])**2).sum(1)
        a=u*np.exp(-q/2)
        rows.append([a.mean(),(u*(q<=cuts[1])).mean(),(a*a).mean()])
    rows=np.array(rows)
    z,p,e2=rows.mean(0)
    sz,sp=rows.std(0,ddof=1)[:2]/np.sqrt(len(rows))
    print('Z %.6g se %.2g BF %.6g se %.2g joint %.6g se %.2g ESS %.0f'%(
        z,sz,z/z0,sz/z0,p,sp,len(rows)*4096*z*z/e2))
    return rows[:,0]/z0

def direct(n,alpha):
    rng=np.random.default_rng(298343)
    cone,f=model(n)
    rows=[]
    for _ in range(16):
        b=rng.uniform(.55,.85,4096)
        u,v=rng.normal(size=(2,len(b)))
        V,_=cone(b[:,None],np.zeros((len(b),1)))
        X=alpha*u/np.sqrt(V)
        # Check the middle segment alone before computing its volume.
        ok=(matter(.5)+b*b-m-rad+X>0)
        _,W=cone(b[ok,None],X[ok,None])
        Y=np.zeros(len(b))
        Y[ok]=(X[ok]*V[ok]+alpha*np.sqrt(W-V[ok])*v[ok])/W
        x=np.column_stack([b,X,Y])
        ok &= valid(x)
        q=np.full(len(x),np.inf);q[ok]=(f(x[ok])**2).sum(1)
        rows.append(np.column_stack((ok,q<=cuts[1],np.exp(-q/2))))
    data=np.vstack(rows)
    print('prior draws, valid, joint, Z se',len(data),int(data[:,0].sum()),int(data[:,1].sum()),
          '%.4g %.2g'%(data[:,2].mean(),data[:,2].std(ddof=1)/np.sqrt(len(data))))

if __name__=='__main__':
    from scipy.integrate import quad as integrate
    from scipy.optimize import brentq
    f=model(36)[1]
    def cost(h):
        v=f(np.array([[h,0.,0.]]))[0]
        return v@v
    gaps=np.linspace(.55,.85,301)
    hits=[brentq(lambda h:cost(h)-cuts[1],a,b) for a,b in zip(gaps[:-1],gaps[1:])
          if (cost(a)-cuts[1])*(cost(b)-cuts[1])<0]
    assert len(hits)==2
    z0=integrate(lambda h:np.exp(-cost(h)/2)/.3,.55,.85,points=hits,epsabs=1e-13)[0]
    print('LCDM quad Z %.9g joint fraction %.9g'%(z0,(hits[1]-hits[0])/.3))
    score(16,.03)
    a=score(32,.03)
    b=score(32,.03,True)
    print('paired BF difference %.6g se %.2g'%((a-b).mean(),(a-b).std(ddof=1)/np.sqrt(len(a))))
    for alpha in [.01,.09]:
        score(32,alpha)
    direct(16,.03)
    # Independent nested quadrature in x with a known kink at x=exp(-.5).
    for X in [0,.08,-.08]:
        b=.67
        V,W=model(32)[0](np.array([[b]]),np.array([[X]]))
        xm=np.exp(-.5)
        def integrand(x):
            a=b*b-m-rad+(X*(2+4*np.log(x)) if x>xm else 0)
            return 2*x/np.sqrt(rad+m*x*x+a*x**8)
        for xend,H in zip([xm,np.exp(-.25)],[V[0],W[0]]):
            def nested(x):
                return integrand(x)*x**8*integrate(integrand,x,xend,points=[xm])[0]**3
            check=4*np.pi/3*integrate(nested,0,xend,points=[xm],epsabs=1.e-13)[0]
            assert abs(H-check)<1.e-10
        print('b .67 X %.2f V W %.8f %.8f'% (X,V[0],W[0]))
