"""Run python -B aperture.py > aperture.log in this directory."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad

alpha=np.pi/24
c=1/np.sqrt(6.)
def f(t):
    return np.exp(1-1/np.maximum(1e-6,1-(10*t-1)**2))
norm=quad(f,0,.2,epsabs=1e-14,epsrel=1e-14)[0]
def g(t):
    return f(.5-t)/norm

def radial(x,w,D,k):
    r=D[...,None]*x
    s=alpha*((D[...,None]**2-r*r)/(k*k))**2
    return 4*np.pi*D*np.sum(w*r*r*np.exp(-s)*(1+s*(-9+s*(8-4*s/3))),axis=-1)

def lens(x,w,a,b,k):
    # Integrate 4 pi r² times two-ball intersection times W'(s).
    D=(a+b)[...,None]
    low=abs(a-b)[...,None]
    small=np.minimum(a,b)[...,None]
    t=0.
    for inner in [True,False]:
        if inner:
            r=x*low
            vol=4*np.pi/3*small**3
            width=low
        else:
            width=2*small
            r=low+x*width
            vol=np.pi/12*(D-r)**2*(r*r+2*r*D-3*low**2)/r
        s=alpha*((D**2-r*r)/(k*k))**2
        t+=4*np.pi*np.sum(w*width*r*r*vol*np.exp(-s)*(-10+s*(25+s*(-12+4*s/3))),axis=-1)
    return t

def nodes(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2

def moments(k,n,nr):
    # The two profiles are time reversals up to normalization, so integrate z through .25.
    t,w=nodes(n)
    x,u=nodes(nr)
    z=np.r_[.2*t,.2+.05*t]
    wz=np.r_[.2*w,.05*w]
    X=.3+.2*t
    D=X[None,:]-z[:,None]
    direct=c/k**6*f(z)*(radial(x,u,D,k)@(.2*w*g(X)))
    mean=wz@direct
    correction=[]
    for r in z:
        h=min(r,.2)
        a=X[:,None]-r
        b=r-h*t[None,:]
        term=lens(x,u,a,b,k)
        correction.append(.2*h*(w*g(X))@term@(w*f(h*t)))
    correction=c/k**10*np.array(correction)
    sd=lambda a: np.sqrt(2*wz@(a*a))
    return np.array([mean,sd(direct),sd(correction),sd(direct+correction)])

def theory():
    print('k mean endpoint_SD*sqrt(rho) rank_SD*sqrt(rho) total_SD*sqrt(rho) mean/k² SD*sqrt(rho)/k² max relative refinement')
    pred={}
    for k in (.16,.20,.25,.10,.075,.05,.035):
        nr=32 if k>=.1 else int(3.5/k)
        b=moments(k,24,nr)
        a=moments(k,36,int(1.5*nr))
        change=np.max(abs((a-b)/a))
        print(k,*('%.8g'%v for v in [*a,a[0]/k**2,a[3]/k**2,change]),flush=True)
        if k==.035:
            refined=moments(k,48,180)
            print('additional check .035 relative changes',np.abs((refined-a)/refined),flush=True)
        pred[k]=a
    t,w=nodes(64)
    y=.2*t
    D=.5-y[:,None]-y[None,:]
    v=(.2*w*f(y))
    print('asymptotic mean/k² %.9g'%(c*np.pi/(16*alpha**2*norm)*(v@(D**(-5))@v)))
    return pred

def sample():
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'aperture'
        run(['g++','-O3','-std=c++17','-mpopcnt','aperture.cpp','-o',str(exe)],check=True)
        with open('aperture.dat','w') as file:
            run([str(exe),str(norm)],stdout=file,check=True)
    return np.loadtxt('aperture.dat')

def stats(d):
    _,_,_,_,total,early,oracle,probe,sq,mass=d.T
    late=total-early
    sd=lambda x: x.std(ddof=1)
    corr=lambda x,y: np.corrcoef(x,y)[1,0]
    return np.array([total.mean(),sd(total),sd(probe),np.sqrt(sq.mean()),sd(oracle),
                     corr(early,late),corr(total,oracle),mass.mean(),sd(mass),
                     sd(total)-np.sqrt(sq.mean()),sd(total)-sd(oracle),
                     *np.quantile(total,[.05,.50,.95]),probe.mean(),np.cov(early,late)[0,1],np.cov(total,oracle)[0,1]])

def report(pred,d):
    for rho in [1800,3600]:
        for k in [.16,.20,.25]:
            data=d[(d[:,0]==rho)&(d[:,3]==k)]
            a=stats(data)
            err=np.std([stats(s) for s in np.split(data,24)],axis=0,ddof=1)/np.sqrt(24)
            print('rho',rho,'k',k,'exact projection SD %.6g'%(pred[k][-1]/np.sqrt(rho)),
                  'projection fraction of observed variance %.6g'%(pred[k][-1]**2/(rho*a[1]**2)))
            fields='mean sd probe_sd iid_sd oracle_sd half_corr oracle_corr mass mass_sd sd-iid sd-oracle q05 median q95 probe_mean half_cov oracle_cov'
            print(' '.join('%s=%.6g(%.3g)'%(f,x,e) for f,x,e in zip(fields.split(),a,err)))

if __name__=='__main__':
    pred=theory()
    report(pred,sample())
