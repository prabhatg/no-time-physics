"""Audit of nuisance sensitivity using the 285 measured amplitudes."""
from torque import model, fit, d, s, gs
import numpy as np
from scipy.optimize import minimize_scalar

L=52.324661432
A=1/3

def diag(x):
    return x.T[:,:,None]*np.eye(3)

def solve(template,kind,response,curve,y,explicit=False):
    # Cholesky reduction of the penalized run shifts. No marginal determinant.
    v=(response*gs).T
    C=diag(s**2)
    if kind=='diagonal':
        C+=diag(v.T**2)
    elif kind!='gains' and not explicit:
        C+=v[:,:,None]*v[:,None,:]
    W=np.linalg.inv(np.linalg.cholesky(C))
    X=diag(template)
    if kind=='free':
        X=np.concatenate([X,diag(curve)],axis=2)
    if kind!='gains':
        X=np.concatenate([X,.7*response.T[:,:,None]],axis=2)
    penalty=int(kind!='gains')
    if explicit:
        assert kind in ('shared','free')
        X=np.concatenate([X,v[:,:,None]*np.eye(len(gs))[:,None,:]],axis=2)
        penalty+=len(gs)
    n=X.shape[2]
    M=np.vstack([(W@X).reshape(-1,n),np.eye(n)[n-penalty:]])
    obs=np.r_[(W@y.T[:,:,None]).ravel(),np.zeros(penalty)]
    pars=np.linalg.lstsq(M,obs,rcond=None)[0]
    assert np.all(pars[:3]>0)
    resid=M@pars-obs
    return resid@resid

def study(dk,maximum,full):
    m=model(dk,maximum)
    N=m(0)
    G=fit(N)[0][:,None]
    D=G*(m(0,.01)-m(0,-.01))/.02
    K=G*(m(0,.1)+m(0,-.1)-2*N)/.01
    print('dk kmax',dk,maximum)
    print('variant um null_chi2 alpha_hat sigma logLR')
    for kind in ('gains','diagonal','shared','free'):
        passed=True
        for length,h0,e0 in ([(50,.179,.142),(56,.124,.104)] if full else [])+[(L,None,None)]:
            Y=m(1/length)
            def q(a,obs=d,explicit=False):
                return solve(N+a*Y,kind,D,K,obs,explicit)
            null=q(0)
            alt=q(A)
            r=minimize_scalar(q,method='bounded',bounds=(-1,1),options={'xatol':1e-9})
            assert r.success and abs(r.x)<.98
            step=.002
            width=step*np.sqrt(2/(q(r.x+step)+q(r.x-step)-2*r.fun))
            print(kind,length,*(f'{x:.4f}' for x in (null,r.x,width,(null-alt)/2)))
            if full:
                passed&=abs(null-275.)<=1
                if h0 is not None:
                    passed&=(abs(r.x-h0)<=e0/4 and abs(width/e0-1)<=.1)
                for a in (0,A):
                    y=(N+a*Y)*G
                    assert q(a,y)<1e-16 and q(A-a,y)>1e-5
                    if kind in ('shared','free'):
                        assert abs(q(a)-q(a,explicit=True))<1e-7
        if full:
            print('passes calibration?',bool(passed))
            assert not passed

study(2e-5,.5,True)
study(1e-5,.65,False)
