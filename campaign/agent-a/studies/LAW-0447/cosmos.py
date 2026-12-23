"""Reuses the LAW-0395 compressed distance likelihood with direct Gauss integration."""
import numpy as np
from scipy.special import logsumexp,ndtri
from scipy.stats import qmc
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
from functools import lru_cache
from numpy.polynomial.legendre import leggauss
def out(name,*v):print(name,*(f'{x:.9g}' for x in v))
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
@lru_cache(None)
def arrays(n,order,only):
    x,w=leggauss(order)
    zs=np.expm1(.6*(1+np.cos(np.pi*(np.arange(n)+.5)/n)))
    hi=np.array([U]) if only else np.r_[U,1/np.sqrt(1+z),1/np.sqrt(1+zs)]
    lo=np.r_[hi,0.,0.]
    span=np.r_[1-hi,U,D]
    q=lo[:,None]+span[:,None]*(1+x)/2
    W=span[:,None]*w*q
    W[-2:]/=np.sqrt(3*(1+b*q[-2:]**2))
    a,V=np.linalg.eigh(np.loadtxt(f'full{n}.dat'))
    assert a.min()>-1e-7
    F=np.sqrt(np.maximum(a,0))[:,None]*V.T
    return q[:,:,None],W[:,:,None],zs,F
def residual(par,f,only=False,n=20,order=48,alt=False):
    om,h=par
    R=4.18e-5/h**2
    de=1-om-R
    q,W,zs,F=arrays(n,order,only)
    def root(u):return np.sqrt(R+om*u**2+de*((1-f)*u**8+f*u**6))
    chi=np.sum(W/root(q),axis=1)
    dc,rs,rd=chi[0],chi[-2],chi[-1]
    mu,T=cmblike(alt)
    cmb=T@(np.array([np.sqrt(om)*dc,np.pi*dc/rs,.02236+0*dc])-mu[:,None])
    if only:return cmb
    t=1/np.sqrt(1+z[:,None])
    dm=chi[1:14]
    dh=t**4/root(t)
    bao=np.where(kind[:,None]=='DM_over_rs',dm,np.where(kind[:,None]=='DH_over_rs',dh,
                 np.cbrt(z[:,None]*dm**2*dh)))/rd
    sn=5*np.log10(chi[14:-2]/zs[:,None])
    return np.vstack([cmb,L@(bao-data[:,None]),F@np.vstack((np.ones_like(h),-sn))])
lo=np.array([.2,.55]);hi=np.array([.4,.85])
def fit(f,only=False,alt=False):
    def r(x):return residual(x[:,None],f,only,alt=alt)[:,0]
    opt=least_squares(r,[.315,.674],bounds=(lo,hi),ftol=1e-12,xtol=1e-13,diff_step=2e-6)
    assert opt.success
    x=opt.x
    B=np.linalg.cholesky(np.linalg.inv(opt.jac.T@opt.jac))
    v=opt.fun
    out('f,CMBonly,alternate,Om,h,chi2,CMB,BAO,SN',f,only,alt,*x,v@v,*[u@u for u in (v[:3],v[3:16],v[16:])])
    w=residual(x[:,None],f,only,32,80,alt)[:,0]
    assert abs(v@v-w@w)<1e-4, v@v-w@w
    if f==0 and not only and not alt:
        deriv=(residual(x[:,None],1e-5)-residual(x[:,None],-1e-5))[:,0]/2e-5
        p=opt.jac
        w=deriv-p@np.linalg.lstsq(p,deriv,rcond=None)[0]
        out('profile I,sigma,99pct fraction',w@w,1/np.linalg.norm(w),2*ndtri(.99)/np.linalg.norm(w))
    return x,B
def evidence(f,only,fitpar,seed,k):
    x,B=fitpar
    B=B*1.3
    zz=ndtri(qmc.Sobol(2,scramble=True,seed=seed).random_base2(k)).T
    pts=x[:,None]+B@zz
    good=((pts>=lo[:,None])&(pts<=hi[:,None])).all(axis=0)
    lw=np.where(good,.5*np.sum(zz**2,axis=0)+np.log(np.diag(B)/(hi-lo)).sum()+np.log(2*np.pi),-np.inf)
    for j in range(0,2**k,256):
        sel=slice(j,j+256)
        val=residual(pts[:,sel].clip(lo[:,None],hi[:,None]),f,only)
        lw[sel]-=.5*np.sum(val*val,axis=0)
    logZ=logsumexp(lw)-k*np.log(2)
    weight=np.exp(lw-logsumexp(lw))
    H=100*pts[1]
    mean=weight@H
    sd=np.sqrt(weight@(H-mean)**2)
    pred=logsumexp(lw-.5*((H-73.04)/1.04)**2)-logsumexp(lw)
    out('seed,logZ,ESSfrac,H0,sd,Hpull,logRelPred',seed,logZ,1/(weight@weight)/len(H),mean,sd,(mean-73.04)/np.hypot(sd,1.04),pred)
    return logZ
for only in [False,True]:
    scores=[]
    for f in [0,1]:
        arg=fit(f,only)
        scores.append([evidence(f,only,arg,seed,k) for seed,k in [(44701,12),(44702,14)]])
    v=np.subtract(*scores)
    out('logBF Lambda/wall',*v)
    assert abs(v[0]-v[1])<.15
for f in [0,1]:fit(f,False,True)
def growth(f,a0):
    om=.315
    r=4.18e-5/.674**2
    de=1-om-r
    def rhs(t,y):
        a=np.exp(t)
        m=om/a**3
        w=f*de/a
        s=r/a**4
        E=m+s+w+de*(1-f)
        return [y[1],1.5*m/E*y[0]-(2-(3*m+4*s+w)/(2*E))*y[1]]
    sol=solve_ivp(rhs,(np.log(a0),0),[a0,a0],rtol=1e-11,atol=1e-13,method='DOP853')
    assert sol.success
    return sol.y[0,-1]
for start in [.01,.005]:
    P=[]
    for f in [0,1]:
        ratio=growth(f,start)/growth(0,start)
        s=.832*ratio
        width=np.hypot(.013*ratio,.0205)
        q=(s-.782)/width
        P.append(-.5*q*q-np.log(width))
        out('initial a,f,growth ratio,S8,width,pull',start,f,ratio,s,width,q)
    out('S8 log predictive Lambda/wall',P[0]-P[1])
# Exploratory sensitivity to the Planck-only solution near a prior boundary.
hi[0]=.5
print('exploratory upper Omega_m .5')
for only in [True,False]:
    ze=[]
    for f in [0,1]:
        arg=fit(f,only)
        ze.append(evidence(f,only,arg,44703,13))
    out('wide logBF Lambda/wall',ze[0]-ze[1])
