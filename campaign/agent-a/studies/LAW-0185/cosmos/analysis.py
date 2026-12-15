"""Distance-ratio constraints on homogeneous backgrounds, no fit to h r_d in primary test."""
import numpy as np
from scipy.constants import parsec,physical_constants
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
from scipy.linalg import block_diag
from scipy.stats import chi2

A=3*(1-.315)
om=.315
with open('desi.dat') as f:
    zd,dv,var=map(float,next(f).split())
    z,M,H,u,w,v=np.loadtxt(f).T
y=np.r_[dv,np.stack([M,H],axis=1).ravel()]
C=block_diag([[var]],*[[[a,b],[b,c]] for a,b,c in zip(u,w,v)])
assert np.linalg.eigvalsh(C).min()>0
P=np.linalg.inv(C)
Z=np.r_[zd,z]
gate=chi2.ppf(.99,6)
def pull(F):return (M-H*F)/np.sqrt(u-2*w*F+v*F*F)
def fmt(*args):return " ".join(a if isinstance(a,str) else '%.8g'%a for a in args)
def scale(d,h):
    # [...,7] -> [...,13]
    b=np.stack([d[...,1:],h[...,1:]],axis=-1)
    x=np.concatenate([((zd*d[...,:1]**2*h[...,:1])**(1/3)),b.reshape(*b.shape[:-2],12)],axis=-1)
    px=x@P
    a=(px@y)/(px*x).sum(-1)
    r=x*a[...,None]-y
    return a,((r@P)*r).sum(-1)
def power(q):
    d=np.log1p(Z) if q==1 else np.expm1((1-q)*np.log1p(Z))/(1-q)
    return d,(1+Z)**(-q)
def vac(m):
    h=lambda t:(m*(1+t)**3+1-m)**(-.5)
    return np.array([quad(h,0,z,epsabs=1e-12)[0] for z in Z]),h(Z)
def test(model,p,k=6):
    d,h=model(p)
    r=pull(d[1:]/h[1:])
    return r[:k]@r[:k]
def fit(model,k):
    return minimize_scalar(lambda p:test(model,p,k),bounds=(0,1 if model==vac else 1.5),method='bounded',options={'xatol':1e-12}).x
def show(label,model,p):
    d,h=model(p)
    r=pull(d[1:]/h[1:])
    print(fmt(label,p,'A',A if label=='dust' else (3*(1-p) if model==vac else 3-2*p),'chi6',r@r,'scale chi13',*scale(d,h)))
    print(fmt('F',*list(d[1:]/h[1:])))
    print(fmt('r',*r))
    return d,h,r
if __name__=='__main__':
    hp=(67.4*1000/(parsec*1e6))*physical_constants["Planck time"][0]
    print(fmt('N 1/sqrtN LambdaPlanck A',hp**-4,hp**2,A*hp**2,A))
    print(fmt('AP data',*(M/H),'gate',gate))
    d,h,r=show('dust',power,1.5)
    d,h,r=show('exchange',power,(3-A)/2)
    d,h,r=show('constant',vac,om)
    for m in [power,vac]:
        q=fit(m,6);t=fit(m,5)
        show(m.__name__+' profiled AP',m,q)
        d,h,r=show(m.__name__+' trained first 5',m,t)
        # Last-bin conditional residual, then whiten using local fit curvature
        delta=1e-5
        curv=(test(m,t+delta,5)+test(m,t-delta,5)-2*test(m,t,5))/delta**2
        F=lambda p:m(p)[0][-1]/m(p)[1][-1]
        sdF=abs(F(t+delta)-F(t-delta))/(2*delta)*np.sqrt(2/curv)
        p=F(t)
        print(fmt('last F sigma and pull with delta-method fit error',p,sdF,(M[-1]-p*H[-1])/np.sqrt(u[-1]-2*p*w[-1]+p*p*v[-1]+(H[-1]*sdF)**2)))
        q=minimize_scalar(lambda p:scale(*m(p))[1],bounds=(0,1 if m==vac else 1.5),method='bounded').x
        show(m.__name__+' profiled 13',m,q)
    # A floating-point lower bound for any power on [0,1.5] using monotonic F(q).
    # F(z) = integral over s of [(1+z)/(1+s)]^q. The standardized contrast decreases strictly.
    l=np.linspace(0,1.5,1501)
    b=np.stack([pull(d[1:]/h[1:]) for d,h in map(power,l)])
    assert (np.diff(b,axis=0)<0).all()
    floor=(np.clip(b[1:],0,None)**2+np.clip(b[:-1],None,0)**2).sum(1)
    print(fmt('q grid lower bound',floor.min(),'interval',l[floor.argmin()]))
