"""Exploratory rank-one symmetric perturbation. No neutral data used."""
import numpy as np
from portal import point,PL
from data import interp
import fit
import sys
from scipy.optimize import least_squares
def newfields(z,x):
    H=np.diag(np.exp(z[:3]))
    A=np.zeros((3,3),complex)
    A[np.triu_indices(3,1)]=np.exp(z[3:6]+1j*z[6:9])
    A-=A.T.copy()
    y=(z[9:12]+1j*z[12:15])*.04
    B=A+np.outer(y,y)
    R=np.sqrt(1+x*x)
    return (H+x*B)/R,(x*H+B)/R,(x*H-3*B)/R
def resid(z,v,w,x):
    d=fit.predictions(z,x)-v
    d[9]=np.angle(np.exp(1j*d[9]))
    return d/w
def search(v,w,x):
    rng=np.random.default_rng(410)
    for j in range(24):
        a=np.loadtxt('fixed.txt')[-1]
        a[2]=np.log(v[5])
        a[6:9]=rng.uniform(-np.pi,np.pi,3)
        y=(rng.normal(size=3)+1j*rng.normal(size=3))*[.06,.25,.92]
        z=np.r_[a,y.real,y.imag]
        def fun(z):
            if np.max(abs(z[:6]))>30:return np.full(13,1e8)
            return resid(z,v,w,x)
        opt=least_squares(fun,z,x_scale='jac',max_nfev=1400,ftol=1e-13,gtol=1e-12,xtol=1e-14)
        print(' '.join('%.17g'%t for t in opt.x),flush=True)
        if j>=7 and opt.cost<1e-10:break
if __name__=='__main__':
    fit.fields=newfields
    mi,mu,*_=point()
    x=mu/PL
    v,w=interp(mi)
    if len(sys.argv)>1:search(v,w,x);sys.exit()
    for z in np.atleast_2d(np.loadtxt('repair.txt')):
        r=resid(z,v,w,x)
        # Cut off last digits for near-zero residuals
        print('chi2 %.6g rank1 norm %.6g |y| entries'%(max(1e-12,r@r),.04**2*(z[9:]@z[9:])),
              *(f'{p:.6g}' for p in .04*abs(z[9:12]+1j*z[12:15])))
