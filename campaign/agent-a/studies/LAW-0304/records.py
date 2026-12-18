import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from math import sin,cos,exp,pi,sqrt,log
def overlap(d):return (1-d)**3*(1+d)
def invert(p):return brentq(lambda d:overlap(d)-p,0,1)
results=[]
for seed in range(304000,304256):
    g=np.random.default_rng(seed)
    def sample():
        n=g.poisson(2048);a=g.random(n)**.25
        v=g.normal(size=(n,3));v*=((a*g.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
        return np.column_stack(((1-a)*g.choice([-1.,1.],n),v))
    def inside(x,s):return abs(x[:,0])+np.linalg.norm(x[:,1:]-[s,0,0],axis=1)<1
    a=sample();b=sample();b[:,1]+=.5
    X=np.vstack((a,b[~inside(b,0)]))
    A=inside(X,0);B=inside(X,.5);n=A.sum()
    def score(keep):
        d=(A&keep).sum();j=(A&B&keep).sum()
        return [d,j,(d/n)**.25,j/d,invert(j/d)]
    # Retain positive x only, giving the same expected total in A.
    y=score(True)+score(g.random(len(X))<.5)+score(X[:,1]>0)
    print(seed,*['%.10g'%s for s in y]);results.append(y)
r=np.asarray(results)
for v in [r.mean(0),r.std(0,ddof=1)/16]:print('mean or SE',*['%.7g'%s for s in v])
print('paired diffs and SE')
for k in [8,9,13,14]:
    delta=r[:,k]-r[:,k%5]
    print(k,'%.7g %.7g'%(delta.mean(),delta.std(ddof=1)/16))
assert abs(r[:,7].mean()-2**(-.25))<.01 and abs((r[:,8]-r[:,3]).mean())<.01
for eps in [.2,.4]:
    for d,t in [(0,0),(.4,1),(1.5,1),(3,3)]:
        def fun(p):return exp(-eps*p)*cos(p*t)*(sin(p*d)/d if d else p)
        val=quad(fun,0,300,epsabs=1e-11,epsrel=1e-11,limit=500)[0]
        assert abs(val-(1/(d*d+(eps+1j*t)**2)).real)<1e-8
print('on-shell controls passed')
A=np.array([[1.,1.],[1.,0.]])
s,V=np.linalg.eigh(A)
for cut in [False,True]:
    z=s.copy()
    if cut:z[0]=0
    X=(V*z)@V.T
    K=(V*abs(z))@V.T
    lam=(1+np.array([-1,1])*K[0,0]/X[0,0])/2
    print('cut, leak, roots, S',cut,'%.9g %.9g %.9g %.9g'%(X[1,1],*lam,sum(w*log(abs(w)) for w in lam if abs(w)>1e-12)))
