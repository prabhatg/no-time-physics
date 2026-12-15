"""B check of the layered dimension mimic and the four-chain discriminator."""
import sympy as sp, numpy as np
t=sp.symbols('t');roots=sp.Poly(t**3-t**2+t/4-sp.Rational(1,84),t).nroots(n=30)
u,v,w=[sp.re(r) for r in roots]
print('layer fractions',[sp.N(x,12) for x in (u,v,w)],'all positive',all(x>0 for x in (u,v,w)))
print('pair fraction 2(uv+vw+wu)/5 =',sp.nsimplify(sp.N(2*(u*v+v*w+w*u)/5,25)),'; chain-triple 6uvw/25 =',sp.nsimplify(sp.N(6*u*v*w/25,25)),'; 4-chain fraction 0 (only three layers)')
d=sp.symbols('d',positive=True)
def EV(k,dd):return (dd-1)*sp.gamma(1+k*sp.Rational(dd,2))*sp.gamma(dd-1)/sp.gamma(k*sp.Rational(dd,2)+dd)/(1+k)
for dd in (2,3,4,5):
    P=[1];
    for m in range(2,6):P.append(m*EV(m-1,dd)*P[-1])
    print(f' d={dd}: P2..P5 =',[sp.nsimplify(x) for x in P[1:]])
# Monte Carlo of P4 in a 3+1 diamond (null coords from future tip), chains among 4 uniform points
rng=np.random.default_rng(1774)
def sample(n):
    # uniform in unit 3+1 diamond |x|<= min(t,1-t), t in [0,1]
    out=np.empty((0,4))
    while len(out)<n:
        x=rng.uniform([-0,-.5,-.5,-.5],[1,.5,.5,.5],(4*n,4))
        r=np.linalg.norm(x[:,1:],axis=1);ok=r<=np.minimum(x[:,0],1-x[:,0]);out=np.vstack([out,x[ok]])
    return out[:n]
def prec(a,b):
    dt=b[...,0]-a[...,0];dr=np.linalg.norm(b[...,1:]-a[...,1:],axis=-1);return dt>dr
n=4_000_000;X=sample(4*n).reshape(n,4,4)
Y=X.copy()  # unsorted: points 0,1 form a random pair, 0,1,2 a random triple
c2=(prec(Y[:,0],Y[:,1])|prec(Y[:,1],Y[:,0])).mean()
T=np.take_along_axis(Y[:,:3],np.argsort(Y[:,:3,0],axis=1)[:,:,None],axis=1)
ch3=prec(T[:,0],T[:,1])&prec(T[:,1],T[:,2])
X=np.take_along_axis(X,np.argsort(X[:,:,0],axis=1)[:,:,None],axis=1)
ch=prec(X[:,0],X[:,1])&prec(X[:,1],X[:,2])&prec(X[:,2],X[:,3])
print(f'MC 3+1 diamond: pair {c2:.5f} (1/10), triple {ch3.mean():.6f} (1/350={1/350:.6f}), 4-chain {ch.mean():.3e} +- {np.sqrt(ch.mean()/n):.1e} (1/29400={1/29400:.3e})')
