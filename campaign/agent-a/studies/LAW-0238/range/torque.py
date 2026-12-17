"""Conditional independent fit. Lee thesis, Tables 4.3, 11.3, 11.4 and A.1."""
import numpy as np
from scipy.special import j0, j1, jv
from scipy.integrate import quad
from functools import lru_cache
data=np.loadtxt("runs.csv",delimiter=',',skiprows=1,usecols=range(1,9))
assert data.shape==(95,8) and np.isfinite(data).all()
gap,gs=data.T[:2]
d,s=data[:,2::2].T,data[:,3::2].T
assert min(gap)>0 and s.min()>0
p=.0086543123993
r=1-2*p
a=2*np.array([1,r])/(3*p)
hc=197.3269804593025
print('runs',len(gap),'gap',gap.min(),gap.max(),'gap sigma',gs.min(),gs.max())
def radial(n,x):
    # integral of y J_n(y) dy from 0 to x for even n
    high=x>=n
    y=np.maximum(x,n)
    j,k=j0(y),j1(y)
    z=1-j
    for l in range(1,n+1):
        j,k=k,2*l/y*k-j
        if l%2:z-=2*k
    out=y*k+n*z
    b=x[~high]
    out[~high]=b*jv(n+1,b)+n*(1-j0(b)-2*sum(jv(l,b) for l in range(2,n+1,2)))
    return out
for n in (120,18,54):
    for x in [n*.9,n*1.2,200.]:
        q=quad(lambda t:t*jv(n,t),0,x,epsabs=1e-10,epsrel=1e-12,limit=200)[0]
        assert abs(radial(n,np.array([x]))[0]-q)<1e-9
print('radial recurrence vs quadrature ok')
def model(dk,kmax):
    k=np.arange(dk/2,kmax,dk)
    kernels=[]
    for n in (120,18,54):
        ri,ro,ta,tp=(13004,22998,98.58,54.33) if n==120 else (23505,25999,98.62,54.13)
        I=(radial(n,ro*k)-radial(n,ri*k))/k**2
        # reference density contrast 20 g/cc, fitted by one independent gain per harmonic
        K=8*n*6.67430e-11*(2e4)**2*1e-15*I**2*k*dk/(9 if n==54 else 1)
        kernels.append([K,ta,tp])
    # round duplicate gaps before matrix exponentiation
    dg,index=np.unique(gap,return_inverse=True)
    @lru_cache(maxsize=8)
    def Q(mu):
        z=np.sqrt(k*k+mu*mu)
        mat=np.exp(-dg[:,None]*z)
        W=np.array([K*(-np.expm1(-ta*z))*(-np.expm1(-tp*z))/z**3 for K,ta,tp in kernels])
        return z,mat,W
    def torque(mu,delta=0):
        z,mat,W=Q(mu)
        return ((W*np.exp(-z*delta))@mat.T)[:,index]
    return torque
def fit(F):
    f=F/s
    g=np.sum(f*d/s,axis=1)/np.sum(f*f,axis=1)
    res=d/s-g[:,None]*f
    return g,np.sum(res**2,axis=1),res
def proj(F,X):
    f=F/s
    return ((X/s)-f*(np.sum(f*X/s,axis=1)/np.sum(f*f,axis=1))[:,None]).ravel()
def info(F,derivs):
    gains=fit(F)[0]
    return np.array([proj(F,gains[:,None]*X) for X in derivs]).T
def fmt(x):return ' '.join('%.8g'%v for v in np.ravel(x))
for step,limit in [(4e-5,.40),(2e-5,.50)]:
    f=model(step,limit)
    F=f(0)
    print('step',step,'Newton fNm at min gap',fmt(F[:,gap.argmin()]))
    if step==4e-5:
        coarse=np.array([f(mu) for mu in [0,1/14,20/hc]])
        continue
    fine=np.array([f(mu) for mu in [0,1/14,20/hc]])
    err=np.max(abs(coarse-fine)/fine.max(axis=2)[:,:,None])
    print('max normalized error',fmt(err))
    assert err<1e-3
for delta in [0,-1,1]:
    F=f(0,delta)
    g,chi,res=fit(F)
    print('offset',delta,'Newton gains',fmt(g),'chi2',fmt(chi),fmt(chi.sum()))
    for L in [14,16]:
        u=info(F,[f(1/L,delta)])[:,0]
        print('single',L,'linear best sigma',fmt([res.ravel()@u/(u@u),1/np.linalg.norm(u)]))
    for m in [6.3,13.4,20.]:
        def pair(m):
            return np.array([f(t,delta) for t in [m/hc,m/hc/np.sqrt(r)]])
        Y=pair(m)
        def total(m):return np.einsum('i,ijk->jk',a,pair(m))
        M=F+total(m)
        gain,ch,rr=fit(M)
        U=info(F,Y)
        corr=U.T@U
        rho=corr[0,1]/np.sqrt(corr[0,0]*corr[1,1])
        print('m',m,'tree gains',fmt(gain),'delta chi2',fmt((ch-chi).sum()),'rho at Newton',fmt(rho))
        if delta:continue
        J=[]
        for h in [1e-4,1e-5]:
            deriv=(total(m*np.exp(h))-total(m*np.exp(-h)))/(2*h)
            J.append(info(M,[deriv,*Y]))
        assert np.linalg.norm(J[0]-J[1])<1e-6*np.linalg.norm(J[1])
        j=J[1]
        print('F upper',fmt((j.T@j)[np.triu_indices(3)]),'sv',fmt(np.linalg.svd(j,compute_uv=False)))
# Sensitivity to gap errors and the discrepancy in smallest separation
from scipy.optimize import least_squares
def fitgap(M,S,mask):
    def residual(g):
        return ((d-g[:,None]*M)/np.hypot(s,g[:,None]*S*gs))[:,mask].ravel()
    sol=least_squares(residual,fit(M)[0],ftol=1e-12,xtol=1e-12,gtol=1e-12)
    assert sol.success
    return sol.x,2*sol.cost
for delta,minimum in [(0,0),(0,52),(5.8,0)]:
    mask=gap>=minimum
    def val(mu):
        h=.001
        return np.array([f(mu,delta),(f(mu,delta+h)-f(mu,delta-h))/(2*h)])
    X=val(0)
    gn,c0=fitgap(*X,mask)
    print('gap propagated shift cut n',delta,minimum,sum(mask),'chi2',fmt(c0))
    for L in [14,16]:
        Y=val(1/L)
        def fun(x):
            M,S=X+x[-1]*Y
            g=x[:3,None]
            return ((d-g*M)/np.hypot(s,gs*g*S))[:,mask].ravel()
        sol=least_squares(fun,np.r_[gn,0.],x_scale='jac',ftol=1e-11,xtol=1e-11)
        assert sol.success
        print('L best local jacobian sigma',L,fmt([sol.x[-1],np.sqrt(np.linalg.inv(sol.jac.T@sol.jac)[-1,-1])]))
    for m in [6.3,13.4,20]:
        Y=a[0]*val(m/hc)+a[1]*val(m/hc/np.sqrt(r))
        gt,ct=fitgap(*(X+Y),mask)
        print('m delta chi2',m,fmt(ct-c0))
# The nearest fitted single mode can only do better than this explicit rival.
for m in [6.3,13.4,20]:
    mus=m/hc/np.sqrt([1,r])
    pair=a[0]*f(mus[0])+a[1]*f(mus[1])
    single=sum(a)*f(np.average(mus,weights=a))
    print('m fixed-gain two vs one difference norm in torque errors',m,fmt(np.linalg.norm((pair-single)/s)))
