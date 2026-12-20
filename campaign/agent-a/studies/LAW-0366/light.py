"""Full Gaussian BAO + SN likelihood. Project nuisance intercepts. Optional direct verification."""
import numpy as np, json, sys
from scipy.optimize import minimize_scalar,brentq
from scipy.special import roots_legendre
from scipy.linalg import solve_triangular
from pathlib import Path
D=json.load(open('normal.json'))
zB=np.array(D['z'])
kind=np.array(D['kind'])
Q=np.array(D['bao'])
u,w=roots_legendre(32)
u=(u+1)/2;w=w/2
def curves(z,om,w0=-1.,wa=0.):
    def E(x):
        if w0==-1 and wa==0:return (om*(1+x)**3+1-om)**(-.5)
        return (om*(1+x)**3+(1-om)*(1+x)**(3*(1+w0+wa))*np.exp(-3*wa*x/(1+x)))**(-.5)
    s=z[...,None]*u
    v=E(s)*w
    d=v.sum(-1)
    chi=u*(E(s[...,None]*u)@w)/d[...,None]
    y=(1+z)*np.sqrt((6*chi*(1-chi)*v/(1+s)**4).sum(-1)/d)
    return d,E(z),5*np.log10(y)
def terms(om,n,w0=-1.,wa=0.):
    d,h,_=curves(zB,om,w0,wa)
    v=np.select([kind=='DM_over_rs',kind=='DH_over_rs',kind=='DV_over_rs'],
               [zB*d,h,zB*(d*d*h)**(1/3)],default=np.nan)
    assert np.all(np.isfinite(v))
    if n:
        s=np.array(D[str(n)])
        g=np.expm1(np.linspace(0,1.25,n+1))
        d,_,a=curves(g,om,w0,wa)
        X=np.vstack([np.r_[1,5*np.log10(d)],np.r_[0,a]])
        sn=X@s@X.T
        scale=-(Q[0,1:]@v)/(v@Q[1:,1:]@v)
        q=np.r_[1,scale*v]
        bao=q@Q@q
    else:
        d,_,a=curves(z,om,w0,wa)
        y=solve_triangular(L,np.column_stack([m-5*np.log10(z*(1+hel)*d),-a]),lower=True)
        y-=np.outer(one,(one@y)/(one@one))
        sn=y.T@y
        scale=(v@P@obs)/(v@P@v)
        bao=(obs-scale*v)@P@(obs-scale*v)
    return sn,bao,scale
def evaluate(om,n,alpha):
    S,B,r=terms(om,n)
    if alpha is None:alpha=-S[0,1]/S[1,1]
    q=np.array([1.,alpha])
    x=q@S@q
    return np.array([x+B,x,B,om,r,alpha,1/S[1,1]**.5])
def fit(n,alpha,free):
    if not free:return evaluate(.315,n,alpha)
    v=minimize_scalar(lambda o:evaluate(o,n,alpha)[0],bounds=(.1,.6),method='bounded',options={'xatol':1e-10})
    assert v.success
    r=evaluate(v.x,n,alpha)
    assert r[0]<=min(evaluate(o,n,alpha)[0] for o in np.linspace(.1,.6,11))+1.e-6
    return r
best=fit(128,None,True)[0]
eta=lambda x:10**(curves(np.array([1.]),x)[2][0]/5)
for a in [None,0,1]:
    r=fit(128,a,True)
    print('alpha chi delta sqrt',r[5],r[0],r[0]-best,np.sqrt(r[0]-best))
for x,y in [(best,3.841459),(fit(128,0,True)[0],2.705543)]:
    f=lambda a:fit(128,a,True)[0]-x-y
    a=brentq(f,0,1)
    om=fit(128,a,True)[3]
    print('delta, upper, conditional omega, missing',y,'%.7f'%a,'%.7f'%om,'%.8f'%(1-eta(om)**(-2*a)))
