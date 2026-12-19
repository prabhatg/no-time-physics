"""Neutral inputs only. Fit the permitted two translation coefficients. Compare charged predictions last."""
import numpy as np
from scipy.optimize import root
from spectra import basis,gram,direct,predict
P=basis(2,0)
def moments(psi):
    G=gram(psi)(P)
    return np.array([G[0,1],G[1,2]])
def response(R,m,t,g):
    z=direct(2,6,R,m,1,t,g)[0]
    return np.array([z[0]-direct(2,6,R,m,0,t,g)[0][0],z[1]-z[0]])
err=[];refine=[];rounded=[]
for m in (1,2):
    for R in range(1,12,2):
        psi=direct(2,10,R,m,0)[1]
        G=gram(psi)
        mu=moments(psi)
        def obs(x):return moments(direct(2,6,R,m,0,*x)[1])
        def solve(y):
            r=root(lambda x:obs(x)-y,[.22,.2],tol=1e-10)
            assert max(abs(obs(r.x)-y))<1e-9
            return r.x
        fit=solve(mu);coarse=solve(np.round(mu,3))
        y=response(R,m,*fit);c=response(R,m,*coarse)
        truth=response(R,m,.5,.4)
        err.append(abs(y-truth));rounded.append(abs(c-truth))
        vals=[]
        for j in range(5,9):
            Q=basis(2,j)
            z,_=predict(G(Q),Q,R,m,1)
            vals.append(abs(np.array([z[0],z[1]-z[0]])-truth))
        refine.append(vals)
        print('R m edge loop recovered t g rounded t g predicted U gap rounded errors',R,m,*('%.10f'%x for x in [*mu,*fit,*coarse,*y,*(c-truth)]))
print('exact moment numerical max error',np.max(err,axis=0))
print('rounded max error',np.max(rounded,axis=0),'U misses',sum(a[0]>.001 for a in rounded))
print('radius 5..8 max errors',np.max(refine,axis=0))
