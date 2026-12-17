"""Candidate generation only. Fixed rational witnesses are checked separately."""
import numpy as np
from scipy.optimize import minimize, root
import json
z=1e-4
def df(x):
    q=np.exp(-x)
    g=T=1.
    grad=np.empty(len(q))
    for i in reversed(range(len(q))):
        grad[i]=-q[i]*g
        g=q[i]*g+z*T
        T+=g
    a,b=0.,1.
    for i,r in enumerate(q):
        grad[i]*=a+b
        a,b=(a+b)*r,b+z*(a+b)
    return T,grad
def solve(n):
    lo,hi=0.,40.
    x=np.zeros(n)
    x[-1]=hi
    for _ in range(28):
        W=(hi+lo)/2
        res=minimize(df,W*x/x.sum(),jac=True,constraints={'type':'eq','fun':lambda y:y.sum()-W,'jac':lambda y:np.ones(n)},bounds=[(0,None)]*n,method='SLSQP',options={'ftol':1e-14,'maxiter':1000})
        if not res.success:print(res.message)
        x=np.maximum(res.x,0)
        if df(x)[0] < 100/99: hi=W
        else: lo=W
    mask=x>1e-4
    def eq(t):
        x[mask]=t
        d,v=df(x)
        return np.r_[d-100/99,v[mask][:-1]-v[-1]]
    x[~mask]=0
    x[mask]=root(eq,x[mask],tol=1e-12).x
    assert x.min()>=0
    a=(x*1e10).round().astype('int64').tolist()
    b=np.array(a)/1e10
    d,v=df(b)
    print(n,lo,hi,d,v.min(),v@b-b.sum()*v.min(),b)
    return a
data={n:solve(n) for n in [1,8,32]}
with open('witness.json','w') as f:json.dump(data,f,indent=2)
