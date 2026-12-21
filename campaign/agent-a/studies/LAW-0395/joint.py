"""Joint geometry, integrating the comoving future horizon directly in u=sqrt(a)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import logsumexp,ndtri
from scipy.optimize import least_squares
from scipy.stats import qmc,chi2
from pack import knots,components
from functools import lru_cache
from numpy.polynomial.legendre import leggauss
z,data=np.loadtxt('desi_mean.txt',usecols=(0,1),unpack=True)
kind=np.loadtxt('desi_mean.txt',dtype=str,usecols=2,skiprows=1)
L=np.linalg.inv(np.linalg.cholesky(np.loadtxt('desi_cov.txt')))
U,D=1/np.sqrt([1090.9,1060.9])
b=3*.02236/(4*.00002472)
def cmblike(w):
    mu,sig,corr=([1.7493,301.462,.02239],[.00465,.0895,.00015],[.47,-.66,-.34]) if w else (
                 [1.7502,301.471,.02236],[.0046,.0895,.00015],[.46,-.66,-.33])
    r,s,t=corr
    C=np.array([[1,r,s],[r,1,t],[s,t,1]])*np.outer(sig,sig)
    return np.array(mu),np.linalg.inv(np.linalg.cholesky(C))
cmb=[cmblike(w) for w in [False,True]]
nodes,weights=leggauss(24)
q=np.outer([U,D],(nodes+1)/2).ravel()
W=(np.outer([U,D],weights/2)/np.sqrt(3*(1+b*q.reshape(2,-1)**2)))
def theory(par,model,n=20,sn_z=None):
    om,h=par[:2];R=4.18e-5/h**2;de=1-om-R
    c=par[2] if model=='free' else 1.
    def root(u,r):
        dark=de*u**8 if model=='Lambda' else (u**2/(1/np.sqrt(de)+r/c))**2
        return np.sqrt(R+om*u*u+dark)
    def slope(u,r):return -2*u/root(u,r)
    zs=np.expm1(knots(n)) if sn_z is None else sn_z
    ts=1/np.sqrt(1+np.r_[z,zs])
    unique,idx=np.unique(-np.r_[ts,U,q],return_inverse=True)
    sol=solve_ivp(slope,(1,0),np.zeros_like(om),method='DOP853',rtol=2e-11,atol=1.e-13,t_eval=-unique)
    assert sol.success
    vals=sol.y.T[idx]
    dm=vals[:13]
    dh=ts[:13,None]**4/root(ts[:13,None],dm)
    dc=vals[len(ts)]
    rs,rd=(W[:,:,None]*(-slope(q[:,None],vals[-len(q):])).reshape(2,-1,len(om))).sum(axis=1)
    sn=5*np.log10(vals[13:len(ts)]/zs[:,None])
    bao=np.where(kind[:,None]=='DM_over_rs',dm,np.where(kind[:,None]=='DH_over_rs',dh,
                 np.cbrt(z[:,None]*dm**2*dh)))/rd
    return bao,np.array([np.sqrt(om)*dc,np.pi*dc/rs,.02236+0*dc]),sn
@lru_cache(None)
def factor(sample,n):
    M=np.loadtxt(f'full{n}.dat') if sample=='full' else components(sample,n)
    a,V=np.linalg.eigh(M)
    assert a.min()>-1e-7
    return np.sqrt(np.maximum(a,0))[:,None]*V.T
def residual(out,sample,n=20):
    bao,p,sn=out
    a,T=cmb[sample=='wprior']
    j=factor('full' if sample=='wprior' else sample,n)@np.vstack((np.ones(sn.shape[1]),-sn)) if sample!='none' else np.zeros((1,sn.shape[1]))
    return np.vstack((L@(bao-data[:,None]),T@(p-a[:,None]),j))
def fit(model,sample):
    init={'Lambda':[.3,.68],'sat':[.34,.63],'free':[.3,.69,.66]}[model]
    lo=np.array([.2,.55,.4][:len(init)]);hi=np.array([.4,.85,1.6][:len(init)])
    def f(p):return residual(theory(p[:,None],model),sample)[:,0]
    fit=least_squares(f,init,bounds=(lo,hi),diff_step=2e-6,ftol=5e-12)
    assert fit.success
    x=fit.x;H=fit.jac.T@fit.jac
    B=np.linalg.cholesky(np.linalg.inv(H))*1.15
    r=fit.fun
    costs=[v@v for v in [r[:13],r[13:16],r[16:]]]
    t=residual(theory(x[:,None],model,32),sample,32)[:,0]
    assert abs(t@t-r@r)<1e-4
    print(model,sample,'point',*('%.5f'%v for v in x),'chi2 %.5f'%sum(costs),
          'parts',*('%.4f'%v for v in costs))
    return x,B,lo,hi
def integrate(model,fits,k,seed):
    d=len(fits[0][0])
    zz=ndtri(qmc.Sobol(d,scramble=True,seed=seed).random_base2(k)).T
    logw=[];pts=[]
    for x,B,lo,hi in fits:
        t=x[:,None]+B@zz
        ok=((t>=lo[:,None])&(t<=hi[:,None])).all(axis=0)
        pts.append(t.clip(lo[:,None],hi[:,None]))
        logw.append(np.where(ok,np.sum(zz**2,axis=0)/2+np.log(np.diag(B)/(hi-lo)).sum()+d/2*np.log(2*np.pi),-np.inf))
    for i in range(0,2**k,1024):
        # Separate adaptation centers. Reuse the same random points.
        for j,s in enumerate(samples):
            sl=slice(i,i+1024)
            r=residual(theory(pts[j][:,sl],model),s)
            logw[j][sl]-=.5*np.sum(r*r,axis=0)
    Z=logsumexp(logw,axis=1)-k*np.log(2)
    for s,q0,v,y in zip(samples,Z,logw,pts):
        w=np.exp(v-q0)/2**k;avg=y@w
        sd=np.sqrt(((y-avg[:,None])**2)@w)
        print(model,s,seed,'logZ %.5f ESSfr %.3f'%(q0,1/(w@w*2**k)),'mean',
              *('%.5f'%v for v in avg),'sd',*('%.5f'%v for v in sd))
    return Z
samples=['full','bins','old','none','wprior']
if __name__=='__main__':
    for model in ['Lambda','sat','free']:
        fits=[fit(model,s) for s in samples]
        Z=np.stack([integrate(model,fits,k,seed) for k,seed in [(12,39501),(14,39502),(14,39503)]])
        if model=='Lambda':ref=Z
        diff=Z-ref
        for s,v in zip(samples,diff.T):
            print(model,s,'logBF %.5f spread %.5f'%(v[1:].mean(),np.ptp(v)))
        assert np.max(np.ptp(diff,axis=0))<.1
