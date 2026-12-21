"""Li future horizon. Whitened contrasts and a normalized integral over scale."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit, ndtr
from scipy.optimize import minimize_scalar
from scipy.stats import chi2
from numpy.polynomial.legendre import leggauss
from contrast import H,L,m,rows
z,ix=np.unique(rows[:,0].astype(float),return_inverse=True)
X=np.log1p(z)
_,s,V=np.linalg.svd(H@L,full_matrices=False)
assert H.shape==(36,13) and (s>1e-9).sum()==11 and s[11]<1e-12
Ps=[V[:11]@np.linalg.inv(L),np.linalg.inv(L)]
def curve(a,c):
    a=np.atleast_1d(a)
    def derivative(x,state):
        u=expit(state[:len(a)])
        return np.r_[-3+0*u if c is None else -1-2*np.sqrt(u)/c,
                     np.exp(-x/2)*np.sqrt((1-u)/a)]
    sol=solve_ivp(derivative,(0,X[-1]),np.r_[np.log((1-a)/a),0*a],
                  method="DOP853",t_eval=X,atol=2e-14,rtol=3e-13)
    assert sol.success
    u=expit(sol.y[:len(a)])
    dm=sol.y[len(a):,ix]
    dh=(np.exp(-1.5*X)*np.sqrt((1-u)/a[:,None]))[:,ix]
    t=np.where(rows[:,2]=='DM_over_rs',dm,np.where(rows[:,2]=='DH_over_rs',dh,
                np.cbrt(z[ix]*dm**2*dh)))
    return t
def score(P,t):
    y=P@m
    r=t@P.T
    d=np.linalg.norm(r,axis=1)
    k=(r@y)/d**2
    res=lambda k:np.sum((y-k[:,None]*r)**2,axis=1)
    lo,hi=(22-k)*d,(38-k)*d
    mass=np.where(lo>0,ndtr(-lo)-ndtr(-hi),ndtr(hi)-ndtr(lo))
    return np.exp(-res(k)/2)*np.sqrt(2*np.pi)*mass/(16*d),k,res(k.clip(22,38))
def fmt(label,*xs):print(label,*['%.7g'%x for x in xs])
for P in Ps:
    for c in (None,1):
        v,k,r=score(P,curve(.315,c))
        fmt(f'rank {len(P)} c {c} Z K chi2 p',v[0],k[0],r[0],chi2.sf(r[0],len(P)-1))
    fit=minimize_scalar(lambda c:score(P,curve(.315,c))[2][0],bounds=(.4,1.6),method="bounded")
    fmt('profile c chi2',round(fit.x,5),fit.fun)
for n in (32,64):
    u,w=leggauss(n);w/=2
    for marginal in (False,True):
        a,p=(.3+.1*u,w) if marginal else (np.array([.315]),np.ones(1))
        base,sat=curve(a,None),curve(a,1.)
        c=np.tile(np.r_[.7+.3*u,1.3+.3*u],len(a))
        free=curve(np.repeat(a,2*n),c)
        for P in Ps:
            B=score(P,base)[0]@p
            F=score(P,sat)[0]@p
            J=score(P,free)[0]*np.kron(p,np.tile(w,2))/2
            h=J[c>=1].sum()
            fmt(f'{n} {len(P)} marginal={marginal} Z0 fixed/L free/L high/L low/L P_low',
                B,F/B,J.sum()/B,2*h/B,2*(J.sum()-h)/B,1-h/J.sum())
for c in (1.,.72942):
    fmt('c w0 w(z=.51) w(2.33)',c,*[-(1+2*np.sqrt(v)/c)/3 for v in
        [.685,*solve_ivp(lambda x,y:-y*(1-y)*(1+2*np.sqrt(y)/c),
        (0,X[-1]),[.685],rtol=1e-11,atol=1e-13,t_eval=X[[1,-1]]).y[0]]])
