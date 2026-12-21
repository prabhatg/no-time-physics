"""Independent DESI check. Run beside the two unmodified BAO text files.
Uses the comoving future horizon and a precision-matrix nuisance projection.
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import ndtr
from scipy.stats import chi2
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss

z,data=np.loadtxt("desi_mean.txt",usecols=(0,1),unpack=True)
kind=np.loadtxt("desi_mean.txt",usecols=(2,),dtype=str,skiprows=1)
cov=np.loadtxt("desi_cov.txt")
zobs,indices=np.unique(z,return_inverse=True)
# Anisotropic coasting has DM=log(1+z), DH=1/(1+z).
# All 36 differences cancel this vector, and omit DV.
coast=np.where(kind=='DM_over_rs',np.log1p(z),1/(1+z))
blind=np.column_stack([coast,kind=='DV_over_rs'])
raw=np.linalg.inv(cov)
shape=raw-raw@blind@np.linalg.solve(blind.T@raw@blind,blind.T@raw)
assert np.max(abs(shape@blind))<1e-10 and np.linalg.matrix_rank(shape)==11

def theory(om,c=None):
    # H0 L/a = c/sqrt(1-om) + chi(z); c_light = 1.
    # Starting at the present, integrate chi alone. Includes c=1/2.
    def invE(t,chi):
        dark=1-om if c is None else ((1+t)/(1/np.sqrt(1-om)+chi/c))**2
        return 1/np.sqrt(om*(1+t)**3+dark)
    sol=solve_ivp(invE,(0,zobs[-1]),np.zeros_like(om),method='DOP853',
                  t_eval=zobs,atol=2e-14,rtol=2e-13)
    assert sol.success
    dm=sol.y[:,indices]
    om=om[:,None]
    if isinstance(c,np.ndarray): c=c[:,None]
    dh=invE(z[None,:],dm)
    return np.where(kind=='DH_over_rs',dh,np.where(kind=='DM_over_rs',dm,np.cbrt(z*dm**2*dh)))

def statistic(P,curves):
    def pair(a,b):return ((a@P)*b).sum(axis=1)
    A=pair(curves,curves)
    sigma=1/np.sqrt(A)
    K=pair(curves,data)/A
    def chi(k):
        v=data-curves*k[:,None]
        return pair(v,v)
    lo=(22-K)/sigma
    hi=(38-K)/sigma
    norm=np.where(lo>0,ndtr(-lo)-ndtr(-hi),ndtr(hi)-ndtr(lo))
    Z=np.exp(-.5*chi(K))*np.sqrt(2*np.pi)*sigma*norm/16
    return Z,K,chi(np.clip(K,22,38)),sigma

def grid(n,a,b):
    x,w=leggauss(n)
    return a+(x+1)*(b-a)/2,w/2

def show(label,*numbers):
    print(label,*(f'{float(x):.6g}' for x in numbers))

def run(rank,P):
    print('rank',rank,'model K sigmaK chi2 boundedK p(fixed, scale fitted) Z')
    for s,c in [('Lambda',None),('saturation',1.)]:
        t=theory(np.array([.315]),c)
        Z,k,loss,width=[x[0] for x in statistic(P,t)]
        show(s,k,width,loss,chi2.sf(loss,rank-1),Z)
        if c is None:ref=Z
        # Independently check the truncated K likelihood integral.
        def like(x):
            r=data-x*t[0]
            return np.exp(-.5*r@P@r)/16
        integ=quad(like,22,38,points=[k],epsabs=1.e-30,epsrel=5.e-12)[0]
        assert np.isclose(Z,integ,rtol=5e-10,atol=1e-40)
    def fit(x):return statistic(P,theory(np.array([.315]),x))[2][0]
    sol=minimize_scalar(fit,method='bounded',bounds=(.4,1.6))
    show('best c,chi2',sol.x,sol.fun)
    for n in (32,64):
        for matter in [False,True]:
            a,w=grid(n,.2,.4) if matter else (np.array([.315]),np.array([1.]))
            def integral(c):
                return w@statistic(P,theory(a,c))[0]
            ref=integral(None)
            fixed=integral(1.)
            def over(lo,hi):
                c,weights=grid(n,lo,hi)
                q=np.tile(c,len(a))
                W=np.kron(w,weights)
                values=statistic(P,theory(np.repeat(a,n),q))[0]*W
                total=values.sum()
                return total,(values@q)/total
            bot,_=over(.4,1.)
            top,_=over(1.,1.6)
            total,mean=over(.4,1.6)
            show(f'n={n} OmFree={matter} Z_L BF_fixed/L BF_free/L BF_c>=1/L P(c<1) mean_c splitcheck',
                 ref,fixed/ref,total/ref,top/ref,bot/(bot+top),mean,(bot+top)/(2*total))

if __name__=='__main__':
    run(11,shape)
    run(13,raw)
