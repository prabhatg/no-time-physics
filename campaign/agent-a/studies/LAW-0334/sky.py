"""Gaussian covariance for a conditional late perturbation to dimensionless H²."""
import numpy as np
from scipy.linalg import block_diag,cho_solve
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.optimize import minimize
zd,bao=np.loadtxt('sky-bao.dat',unpack=True)
rad=[2,4,6,8,10,11]
wr=4.18e-5;wb=.02236;zstar=1089.9;zdrag=1059.9
sig=np.array([.0046,.0895,.00015])
cp=np.array([[1,.46,-.66],[.46,1,-.33],[-.66,-.33,1]])*np.outer(sig,sig)
def moments(x,j):
    return -np.r_[np.exp(-3*x),np.arange(1,4)*np.exp(x)*j[:3]]/np.sqrt(.30*np.exp(3*x)+.70)
cone=solve_ivp(moments,[18,0],np.zeros(4),method='DOP853',dense_output=True,rtol=1e-11,atol=1e-24,max_step=.08)
assert cone.success

def survey(name,N,planck,full=None):
    sn=np.loadtxt('sky-'+name+'.dat')
    cov=np.loadtxt('sky-'+name+'cov.dat')
    if name=='plus':
        z,zh,y,ib,w=sn.T
        ib=ib.astype(int)
        if full is not None:
            cov=full
            ib=np.arange(len(z));w=np.ones_like(z)
            name='unbinned'
    else:
        z,y,_=sn.T;zh=z;ib=np.arange(len(z));w=np.ones_like(z)
    assert max(z)<2.4 and np.allclose(np.bincount(ib,w),1)
    idx=np.arange(len(bao),len(bao)+len(cov))
    obs=np.r_[bao,np.bincount(ib,w*y)]
    C=block_diag(np.loadtxt('sky-cov.dat'),cov)
    if planck:
        obs=np.r_[obs,1.7502,301.471,wb]
        C=block_diag(C,cp)
    shift=np.zeros_like(obs);shift[idx]=1
    logdet=np.linalg.slogdet(C)[1]
    x=np.unique(np.r_[np.linspace(0,2.4,N+1),z,zd])
    iz=np.searchsorted(x,z);id=np.searchsorted(x,zd)
    v=cone.sol(np.log1p(x))[-1]
    q=v[0]/v-1
    sq=np.sqrt(np.diff(q,prepend=0))
    L=np.linspace(np.log(3.4),np.log1p(zstar),2*N+1)
    # Gauss-Legendre integration in scale factor for the two sound horizons
    g,wg=np.polynomial.legendre.leggauss(48)
    ast=1/(1+np.array([[zstar],[zdrag]]))
    a=(g+1)/2*ast
    cs=wg/2*ast/np.sqrt(3*(1+3*wb*a/(4*2.472e-5)))
    baseL=np.linalg.cholesky(C)
    def score(p,kind='flat',info=False,test=False):
        om,h=p[:2]
        R=wr/h**2
        w0,wa=p[2:] if kind=='cpl' else (-1.,0.)
        amp=p[2] if kind=='noise' else 0.
        def inv(a):
            return a*a/np.sqrt(R+om*a+(1-om-R)*a**(1-3*(w0+wa))*np.exp(3*wa*(a-1)))
        rs,rd=np.sum(cs*inv(a)/a**2,axis=1)
        dh=inv(1/(1+x))
        def prediction(dh):
            dm=cumulative_trapezoid(dh,x,initial=0)
            out=dm[id]/rd
            out[rad]=dh[id[rad]]/rd
            out[0]=(zd[0]*dm[id[0]]**2*dh[id[0]])**(1/3)/rd
            out=np.r_[out,np.bincount(ib,w*5*np.log10((1+zh)*dm[iz]))]
            if planck:
                dc=dm[-1]+np.trapezoid(inv(np.exp(-L))*np.exp(L),L)
                out=np.r_[out,np.sqrt(om)*dc,np.pi*dc/rs,wb]
            return out,dm
        pred,dm=prediction(dh)
        A=C
        if amp>0 or test:
            J=np.zeros((len(obs),len(x)))
            J[np.arange(13),id]=1/rd
            J[rad]=0
            J[0,id[0]]=2*pred[0]/(3*dm[id[0]])
            np.add.at(J,(idx[ib],iz),5*w/(np.log(10)*dm[iz]))
            if planck:J[-3:-1,-1]=[np.sqrt(om),np.pi/rs]
            # Reverse of cumulative trapezoid maps the endpoint derivatives back to integrands.
            T=np.cumsum(J[:,::-1],axis=1)[:,::-1][:,1:]*np.diff(x)/2
            J[:,0]=0;J[:,1:]=T;J[:,:-1]+=T
            J[rad,id[rad]]=1/rd
            J[0,id[0]]+=pred[0]/(3*dh[id[0]])
            J*=-dh**3/2
            B=J[:,::-1].cumsum(1)[:,::-1]*sq
            A=C+amp**2*(B@B.T)
            if test:
                e=2e-5
                dx=np.sin(x*2.43)
                delta=lambda z:prediction((dh**-2+z*dx)**-.5)[0]
                err=np.max(abs((delta(e)-delta(-e))/(2*e)-J@dx))
                assert err<2e-6
                if name=='old':assert np.allclose(J@np.minimum.outer(q,q)@J.T,B@B.T,rtol=1e-8,atol=1e-10)
                return err,float(np.max(amp*np.sqrt(q)*dh**2))
        chol=baseL if A is C else np.linalg.cholesky(A)
        d=obs-pred
        u,v=cho_solve((chol,True),np.c_[d,shift]).T
        intercept=shift@u/(shift@v)
        chi=(d-intercept*shift)@(u-intercept*v)
        dev=chi+2*np.log(chol.diagonal()).sum()-logdet
        if info:return intercept,chi,dev
        return dev
    results=[]
    for kind in ('flat','noise','cpl'):
        p=[.30,.68] if not results else results[0][0]
        bounds=[(.15,.45),(.5,.9)]
        seeds=[[]]
        cons=()
        if kind=='noise':
            bounds+=[(0,.15)];seeds=[[.005],[.05]] if full is None else [[.01]]
        if kind=='cpl':
            bounds+=[(-2,-.3),(-3,2)];seeds=[[-1.,0.],[-.8,-.6]]
            cons=({'type':'ineq','fun':lambda u:-.25-u[2]-u[3]},)
        def fit(s):
            return minimize(score,np.r_[p,s],args=(kind,),method='SLSQP',bounds=bounds,constraints=cons,options={'ftol':1e-9,'maxiter':200})
        fits=[fit(s) for s in seeds]
        win=min(fits,key=lambda f:f.fun)
        assert win.success,(kind,win)
        params=win.x
        if kind=='noise' and win.fun>=results[0][1]-1e-7:
            params=np.r_[p,0.]
        off,chi,dev=score(params,kind,info=True)
        if kind=='noise':
            err,rms=score(params,kind,test=True)
            print('max J error, max RMS fractional E²',f'{err:.3g}',f'{rms:.5g}')
        print(name,N,planck,kind,'Om h params offset cold chi dev AIC',*['%.7f'%u for u in [*params,off,params[0]*params[1]**2-wb,chi,dev,dev+2*(len(params)+1)]],flush=True)
        results.append((params,dev))
        if name=='plus' and kind=='noise' and N==600 and planck:
            # Diagnostic after the original comparison. Refit both densities at fixed A.
            for a0 in [.005,.01,.03,.07,.15]:
                f=lambda theta: score(np.r_[theta,a0],kind)
                scan=minimize(f,results[0][0],method='Nelder-Mead',bounds=bounds[:2],options={'xatol':1e-7})
                assert scan.success
                er,fr=score(np.r_[scan.x,a0],kind,test=True)
                print('profile A dDev max rms fractional E2',a0,'%.6f'%(scan.fun-results[0][1]),'%.6f'%fr)
    return np.array([v for _,v in results])

if __name__=='__main__':
    for name in ('old','plus'):
        for planck in (False,True):
            a=survey(name,300,planck)
            b=survey(name,600,planck)
            print('max deviance drift %.7f'%max(abs(a-b)))
