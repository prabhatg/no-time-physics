"""Tip links on the exact common.py samples without storing a full order."""
import numpy as np
from common import relation
from scipy.integrate import quad
def draw(n,rep):
    rng=np.random.default_rng([185403,4,n,rep,0])
    N=int(rng.poisson(n))
    s=rng.random(N)**.25
    t=np.where(rng.random(N)<.5,s,2-s)
    u=rng.normal(size=(N,3))
    v=u*(s*rng.random(N)**(1/3)/np.linalg.norm(u,axis=1))[:,None]
    p=np.column_stack([t,v])[t.argsort()]
    x=(p[:,0]<=.5)
    y=(5*p[:,0]-3*p[:,1]<=2.)
    use=x|y
    link=~relation(p[use]).any(axis=0)
    return [x.sum(),y.sum(),sum(x[use]&link),sum(y[use]&link)]
def exact(n):
    L=n/16;T=.5
    def f(z):
        q=z/np.sqrt(L)
        return np.exp(-z*z)/np.sqrt(np.pi)*(T*np.sqrt(T*T-q)-q*np.arccosh(T/np.sqrt(q)))
    return quad(f,0,T*T*np.sqrt(L),epsabs=1e-13,epsrel=1e-12)[0]
def asym(n):
    L=n/16
    return .125-(.5+(np.euler_gamma+np.log(L))/4)/(2*np.sqrt(np.pi*L))+1/(8*L)
def report(n):
    rho=n/(2*np.pi/3)
    a=np.sqrt(rho/6)/(2*np.pi)
    data=np.array([draw(n,j) for j in range(48)])
    if n<=2048:
        hist.update(data[:,[0,2,1,3]].astype('<i4').tobytes())
    for j,row in enumerate(data):print(n,j,*row)
    v=data[:,2:]*a/rho
    X=np.column_stack((v,v[:,1]-v[:,0]))
    print('#',n,*('%.9g'%z for z in [exact(n),asym(n),*X.mean(0),*X.std(0,ddof=1)/np.sqrt(48)]),flush=True)
print('# N rep seen_rest seen_boost direct_rest direct_boost',flush=True)
print('# N exact asym rest boost paired_delta se_rest se_boost se_delta',flush=True)
import hashlib
hist=hashlib.sha256()
for n in [128,512,2048,8192,32768]:report(n)
# SHA256 of prior link.csv columns seen and links as little-endian int32 row pairs
assert hist.hexdigest()=='4ec8c8eebb8e845bc5a4306d36d489d1a270b2fb4759a368a9d0c2c526405505'
