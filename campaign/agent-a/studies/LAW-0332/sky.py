"""Forward action walk. Dimensionless units based on Href. No endpoint conditioning."""
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize_scalar
from scipy.integrate import cumulative_trapezoid
h=.674;wr=4.18e-5;wb=.02236;R=wr/h**2
A=np.array([0,.0005,.001,.002,.003,.005,.007,.01,.015,.02,.03,.05,.07,.1,.15])
mass=np.arange(139,148,2)*.001
sn=np.loadtxt('sky-sn.dat');zd,bao=np.loadtxt('sky-bao.dat').T
ib=np.linalg.inv(np.loadtxt('sky-cov.dat'))
sig=np.array([.0046,.0895,.00015])
ic=np.linalg.inv(np.array([[1,.46,-.66],[.46,1,-.33],[-.66,-.33,1]])*np.outer(sig,sig))
star,drag=1089.9,1059.9
def evolve(M,amp,N,rng,drift=True,ref=1,score=True):
    # Integrate in log a. Midpoints use previous stochastic density.
    l=18/N; a=np.exp(-18); t=a/np.sqrt(R)
    # radiation conformal-time tail int_0^eta a^4 (eta-u)^k du
    J0=a**4*t/5; J1=J0*t/6; J2=J1*t*2/7; J3=J2*t*3/8
    volume=4*np.pi/3*J3
    action=rng.normal(size=M.shape)*amp*np.sqrt(ref*volume)
    lam=1-M-R if drift else 0
    d=action/volume
    E=M/a**3+R/a**4+lam+d
    live=E>0
    eta=t;rs=t/np.sqrt(3)
    dm=[];dh=[];sounds={};etas={}
    def cs(a):return 1/np.sqrt(3*(1+3*wb*a/(4*2.472e-5)))
    for i in range(N):
        x=(i-N)*l
        if score and x>=-1.4:
            dm.append(eta);dh.append(1/np.sqrt(np.maximum(E,1e-40)))
        b=np.exp(x+l/2)
        e=M/b**3+R/b**4+lam+d
        live&=e>0
        if not live.any():return live,None
        u=l/b/np.sqrt(np.where(live,e,1.))
        # Translate moments by u, add midpoint source.
        w=u*b**4
        J3=J3+u*(3*J2+u*(3*J1+u*(J0+w/8)))
        J2=J2+u*(2*J1+u*(J0+w/4))
        J1=J1+u*(J0+w/2)
        J0=J0+w
        new=4*np.pi/3*J3
        action+=rng.normal(size=M.shape)*amp*np.sqrt(ref*np.maximum(new-volume,0))
        d=action/new;volume=new
        for z in (star,drag):
            frac=(-np.log1p(z)-x)/l
            if 0<=frac<1:
                sounds[z]=rs+frac*u*cs(b);etas[z]=eta+frac*u
        rs=rs+u*cs(b);eta=eta+u
        a=np.exp(x+l)
        E=M/a**3+R/a**4+lam+d
        live&=E>0
    if not score:return live,volume
    dm.append(eta);dh.append(1/np.sqrt(np.maximum(E,1e-40)))
    X=np.arange(len(dm))*l
    DM=eta-np.asarray(dm[::-1]);DH=np.asarray(dh[::-1])
    # interpolate DM/z to avoid large fractional low-z error
    DM[1:]/=np.expm1(X[1:,None]);DM[0]=DH[0]
    def sample(Y,z):
        i=np.log1p(z)/l;k=i.astype(int)
        return Y[k]+(Y[k+1]-Y[k])*(i-k)[:,None]
    B=sample(DM,zd)*zd[:,None];rad=sample(DH,zd)
    B[0]=(zd[0]*B[0]**2*rad[0])**(1/3)
    B[[2,4,6,8,10,11]]=rad[[2,4,6,8,10,11]]
    err=B/sounds[drag]-bao[:,None]
    chi=(err*(ib@err)).sum(0)
    dc=eta-etas[star]
    err=np.array([np.sqrt(M)*dc-1.7502,np.pi*dc/sounds[star]-301.471,np.zeros_like(M)])
    cmb=(err*(ic@err)).sum(0)
    z,zh,y,s=sn.T
    v=1/s**2
    num=np.zeros_like(M);ss=np.zeros_like(M)
    for j in range(0,len(z),64):
        k=slice(j,j+64)
        diff=(y[k]-5*np.log10(z[k]*(1+zh[k]))-24)[:,None]-5*np.log10(sample(DM,z[k]))
        num+=v[k]@diff;ss+=v[k]@(diff**2)
    total=chi+ss-num**2/v.sum()
    return live,np.array([np.where(live,total,np.inf),cmb,num/v.sum(),M/E,np.log(rad[6])])
def refvol(N):
    return evolve(np.array([.143/h**2]),np.zeros(1),N,np.random.default_rng(332704),score=False)[1][0]
def screen(N,n,seed=332704):
    rng=np.random.default_rng(seed)
    V=refvol(N)
    print('mesh paths seed Vref',N,n,seed,V,flush=True)
    for a in (.7,.01):
        live,_=evolve(np.full(4096,.143/h**2),np.full(4096,a),N,rng,False,V,False)
        print('pure walk A survivors of 4096',a,live.sum(),flush=True)
    shape=len(A),len(mass),n
    M=np.broadcast_to(mass[None,:,None]/h**2,shape).ravel()
    amp=np.broadcast_to(A[:,None,None],shape).ravel()
    live,(chi,cmb,o,om,logdh)=evolve(M,amp,N,rng,True,V)
    print('survival fractions',live.reshape(shape).mean((1,2)))
    print('constant control A=0 low-z and CMB chi',chi.reshape(shape)[0,:,0],cmb.reshape(shape)[0,:,0])
    if N==1800 and n==512:
        print("z=.934 conditional logH std at wm=.143, fixed additive density",*[np.std(row[np.isfinite(row)]) for row in np.where(live,logdh,np.nan).reshape(shape)[:,2]])
        # Exploratory check after main comparison. No change to original draws.
        alive,(low,early,_,fraction,_)=evolve(np.full(4096,.143/h**2),np.full(4096,.01),N,np.random.default_rng(332705),False,V)
        print('pure A=.01 survivors, best combined, median combined chi, median matter fraction',alive.sum(),np.min(low+early),np.median((low+early)[alive]),np.median(fraction[alive]))
    s=1/np.sqrt((sn[:,-1]**-2).sum())
    for planck in (True,False):
        u=(-.5*(chi+planck*cmb)).reshape(shape)
        means=o.reshape(shape)
        for profile in (False,True):
            scores=u.copy()
            if profile:
                for i in range(len(A)):
                    for j in range(len(mass)):
                        if not np.isfinite(u[i,j]).any():continue
                        def val(t):return u[i,j]-.5*((means[i,j]-t)/s)**2
                        def f(t):return -logsumexp(val(t))
                        t=means[i,j,u[i,j].argmax()]
                        grid=t+np.arange(-30,31)*s
                        t=min(grid,key=f)
                        opt=minimize_scalar(f,bounds=(t-s,t+s),method='bounded',options={'xatol':1e-10})
                        scores[i,j]=val(opt.x)
            l=logsumexp(scores,axis=2)-np.log(n)
            I,J=np.unravel_index(l.argmax(),l.shape)
            print('Planck profile A wm wm0 deltaDev best vs A0',planck,profile,A[I],mass[J],mass[l[0].argmax()],2*(l[0].max()-l.max()))
            if planck and not profile:print('profiled-over-mass deviance change',2*(l[0].max()-l.max(1)))
            def summary(L,k):
                q=logsumexp(L,axis=(1,2))
                q=np.exp(q-q.max())*A**k
                c=cumulative_trapezoid(q,A,initial=0);c/=c[-1]
                weights=np.exp(L-L.max())*(np.diff(np.r_[A[0],(A[1:]+A[:-1])/2,A[-1]])*A**k)[:,None,None]
                weights/=weights.sum()
                return np.interp(.95,c,A),1/(weights**2).sum(),(weights*mass[None,:,None]).sum()
            for k in (0,1):
                print('prior power A95 ESS mean wm splits',k,*summary(scores,k),*[summary(b,k)[0] for b in np.split(scores,2,axis=2)],flush=True)
if __name__=='__main__':
    np.set_printoptions(precision=6,linewidth=200)
    screen(900,256)
    screen(1800,512)
    # Independent post-score rare-path check.
    screen(1800,1536,332706)
