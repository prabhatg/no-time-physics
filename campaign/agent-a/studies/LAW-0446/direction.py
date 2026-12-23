"""Exploratory tensor extension. Pair numerators per affine line parameter."""
import numpy as np
from math import sqrt
eta=np.diag([-1.,1.,1.,1.])
def boost(v):
    v=np.array(v)
    g=1/sqrt(1-v@v)
    B=np.eye(4)
    B[0,0]=g
    B[0,1:]=B[1:,0]=g*v
    B[1:,1:]+=(g*g/(1+g))*np.outer(v,v)
    assert np.allclose(B@eta@B.T,eta)
    return B
def kernels(p,q):
    a,b=np.outer(p,p),np.outer(q,q)
    i,j=a[1:,1:],b[1:,1:]
    scalar=a.trace()*b.trace()
    flow=scalar-4*(a[0,1:]@b[0,1:])
    full=flow+2*(np.sum(i*j)-i.trace()*j.trace())
    assert abs(full-(2*(p@eta@q)**2-(p@eta@p)*(q@eta@q)))<2e-12
    return np.array([scalar,flow,full])
def report(label,K):print(label,*(f'{x:.9g}' for x in K))
p=np.array([1.,1,0,0])
for z in [1.,0.,-1.]:
    q=np.array([1.,z,sqrt(1-z*z),0])
    report('null cosine '+str(z),kernels(p,q))
B=boost([0,.6,0])
for q in [np.array([1.,0,0,0]),np.array([1.,1,0,0])]:
    report('rest to moving '+str(q[1]),kernels(B@p,B@q))
rng=np.random.default_rng(446)
diff=[]
for _ in range(256):
    v=rng.normal(size=3)
    B=boost(.6*v/np.linalg.norm(v))
    P=rng.normal(size=(2,3))
    p,q=np.column_stack((np.sqrt(1+np.sum(P*P,axis=1)),P))
    diff.append(abs(kernels(B@p,B@q)-kernels(p,q)))
hits=np.sum(np.array(diff)<1e-9,axis=0)
assert list(hits)==[0,0,256]
report('boost passes',hits)
