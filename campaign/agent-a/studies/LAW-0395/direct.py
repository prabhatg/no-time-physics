"""Independent cross-check for the unbinned Pantheon+ variant. Inputs beside this file."""
import numpy as np
from scipy.linalg import block_diag
from scipy.special import expit,logsumexp
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from numpy.polynomial.hermite_e import hermegauss

zb,db=np.loadtxt("desi_mean.txt",usecols=(0,1),unpack=True)
kind=np.loadtxt("desi_mean.txt",usecols=2,dtype=str,skiprows=1)
zs,zh,ys,index,w=np.loadtxt('sky-plus.dat',unpack=True)
sel=np.loadtxt('sky-selected.dat',dtype=int)
cov=np.loadtxt(__import__('sys').argv[1],skiprows=1).reshape(1701,1701)
cov=cov[np.ix_(sel,sel)]
print('symmetry',np.max(abs(cov-cov.T)))
cov=(cov+cov.T)/2
sig=np.array([.0046,.0895,.00015])
corr=np.array([[1.,.46,-.66],[.46,1.,-.33],[-.66,-.33,1.]])
C=block_diag(np.loadtxt('desi_cov.txt'),cov,corr*np.outer(sig,sig))
whiten=np.linalg.inv(np.linalg.cholesky(C))
shift=whiten@np.r_[np.zeros(len(zb)),np.ones(len(zs)),np.zeros(3)]
Q=whiten-np.outer(shift,shift@whiten)/(shift@shift)
data=np.r_[db,ys,1.7502,301.471,.02236]
xb=np.log1p(zb)
xs=np.log1p(zs)
last,drag=np.log1p([1089.9,1059.9])
baryon=3*.02236/(4*.00002472)
# Work in x=log(1+z). Integrate logit(Omega_de), comoving
# distance and the accumulated sound integral to deep radiation.
def residual(par,model):
    om,h=par[:2]
    rad=4.18e-5/h**2
    c=par[2] if model=='free' else 1.
    def ode(x,y):
        y=y.reshape(3,-1)
        a=np.exp(-x)
        bg=om+rad/a
        rate=(3. if model=='L' else 1+2*np.sqrt(expit(y[0]))/c)
        d=np.sqrt(a*expit(-y[0])/bg)
        return np.array([-rate-rad/a/bg,d,d/np.sqrt(3*(1+baryon*a))]).ravel()
    y0=np.array([np.log((1-om-rad)/(om+rad)),om*0,om*0])
    result=solve_ivp(ode,(0,37.),y0.ravel(),method='DOP853',dense_output=True,
                     atol=1e-13,rtol=5e-12)
    assert result.success
    def evalat(x):return result.sol(x).reshape(3,len(om),-1)
    _,dist,sound=evalat([last,drag,37.])
    rs,rd=(sound[:,2:3]-sound[:,:2]+np.exp(-37)/np.sqrt(3*rad[:,None])).T
    ds=dist[:,0]
    prior=np.array([np.sqrt(om)*ds,np.pi*ds/rs,0*h+.02236])
    sn=(5*np.log10((1+zh)*evalat(xs)[1])).T
    l,d,_=evalat(xb)
    H=np.sqrt(expit(-l)/((1+zb)**3*(om[:,None]+rad[:,None]*(1+zb))))
    pred=np.where(kind=='DM_over_rs',d,np.where(kind=='DH_over_rs',H,np.cbrt(d*d*zb*H)))
    return Q@(np.vstack([pred.T/rd,sn,prior])-data[:,None])

def fit(model):
    lo=np.array([.2,.55,.4][:3 if model=='free' else 2])
    hi=np.array([.4,.85,1.6][:len(lo)])
    f=lambda p:residual(p[:,None],model).ravel()
    sol=least_squares(f,(hi+lo)/2,bounds=(lo,hi),ftol=1e-11,xtol=1e-11)
    assert sol.success
    J=sol.jac.T@sol.jac
    print(model,*['%.8g'%v for v in [*sol.x,2*sol.cost]])
    return sol.x,J,lo,hi
def evidence(model,p,J,lo,hi,n):
    # Local Fisher whitening only chooses nodes. Evaluate the full
    # residual at each one, cancel the normal density, then include
    # the volume Jacobian and normalized uniform prior.
    x,w=hermegauss(n)
    d=len(p)
    U=np.array(np.meshgrid(*[x]*d)).reshape(d,-1)
    weight=np.log(np.array(np.meshgrid(*[w]*d))).reshape(d,-1).sum(0)
    T=np.linalg.cholesky(np.linalg.inv(J))
    P=p[:,None]+T@U
    ok=((P>lo[:,None]) & (P<hi[:,None])).all(0)
    vals=np.empty(U.shape[1])
    vals.fill(-np.inf)
    I=np.flatnonzero(ok)
    for j in range(0,len(I),200):
        i=I[j:j+200]
        vals[i]=-np.sum(residual(P[:,i],model)**2,axis=0)/2
    return logsumexp(vals+weight+(U**2).sum(0)/2)+np.log(np.diag(T)/(hi-lo)).sum()
if __name__=='__main__':
    for model in ('L','fixed','free'):
        settings=fit(model)
        for n in [13,21]:
            print('n, logZ',n,'%.6f'%evidence(model,*settings,n))
