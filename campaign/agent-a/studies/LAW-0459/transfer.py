"""Hackett et al. 2310.08484 Tables III, IV and eqs.38-41. All energies GeV."""
import numpy as np
from scipy.special import ndtr
from profile import MN,M0,I0
p=np.array([.501,.510,.255,.251,-2.57,-1.30,1.262,1.477,1.399,1.62,.538,.81])
err=np.array([.027,.025,.013,.021,.84,.49,.018,.044,.049,.13,.065,.14])
zpar=np.array([[.585,-1.239,-.149],[.3197,-.591,-.27],[-.681,3.69,-6.3]])
def ff(s,p):
    s=np.atleast_1d(s)
    if p is None:
        c=4*.169**2
        u=np.sqrt(c+s)
        v=np.sqrt(c*np.sqrt(1+4/c))
        z=(u-v)/(u+v)
        return zpar@np.array([1+0*z,z,z*z])
    return (p[:6,None]/(1+s/p[6:,None]**2)**2).reshape(3,2,-1).sum(axis=1)
edges=np.array([0,.25,.5,1.])
def test(M,p,n=64):
    a,j,d=ff(0,p)[:,0]
    def norm(s):
        return ff(s,p)/np.array([a,2*j,1])[:,None]
    A,J,_=norm(edges)
    H=(8*M*M+2*edges)*A-4*edges*J
    x,w=np.polynomial.legendre.leggauss(n)
    integrals=np.array([norm(lo+(x+1)*(hi-lo)/2)@w*(hi-lo)/2 for lo,hi in zip(edges,edges[1:])])
    b=integrals[:,2]-np.diff(H)
    r=4*M*integrals[:,1]
    da=norm(1e-16j)[0,0].imag*1e16
    return b,r,b/r,b-I0*r,[d,8*M*M*da+2*M*I0,(d-8*M*M*da)/(2*M)]
def row(k,a):
    print(k,*(f'{v:.8g}' for v in a))
print('mass inputs',MN,M0,I0)
for M in (MN,M0):
    for pars in [p,None]:
        print('mass',M,'dipole' if pars is p else 'z')
        row('raw A J D',ff(0,pars)[:,0])
        b,r,eff,res,zero=test(M,pars)
        assert np.allclose(eff,test(M,pars,32)[2],rtol=1e-10)
        row('D0 measured predicted I_eff0',zero)
        row('effective',eff)
        row('residual',res)
        if pars is None:continue
        def values(q):return np.concatenate(test(M,q)[2:4])
        dy=np.array([(values(p+h*1e-4)-values(p-h*1e-4))/2e-4 for h in np.diag(err)]).T
        row('sigma_eff_res',np.linalg.norm(dy,axis=1))
        row('maxsigma_eff_res',abs(dy).sum(axis=1))
        cov=dy[3:]@dy[3:].T
        W=np.linalg.inv(cov)
        mu=r@W@b/(r@W@r)
        sd=(r@W@r)**-.5
        chi=lambda i:(b-i*r)@W@(b-i*r)
        lbf=.5*(chi(I0)-chi(mu))+np.log(np.sqrt(2*np.pi)*sd/10*(ndtr((10-mu)/sd)-ndtr(-mu/sd)))
        row('fixed_cov chi_locked best_I std chi_free lnBF_free_locked',[chi(I0),mu,sd,chi(mu),lbf])
for name,y,s in [('dipole',-3.87,.97),('z',-3.35,.58),('disp',-3.38,.35),('CLAS_proxy',-2.04,np.hypot(.14,.33))]:
    D=np.array([0,-1.14520,-2.7493654191,-2.8324718863])
    if name=='CLAS_proxy': D*=5/8
    row(name+' lnL_peak wall bag massless m=.5',-.5*((D-y)/s)**2)
