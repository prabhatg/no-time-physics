import numpy as np
from scipy.linalg import toeplitz
from numpy import pi,sin,cos
rng=np.random.default_rng(344113)
N=64;d=4/N;t=(np.arange(N)+.5)*d
# integrate rectangular time-cell projections at the free spatial momentum
def bump(x):
    z=np.maximum(0,abs(x-2)-.5)
    ans=np.ones_like(x);ans[z>=1.5]=0
    i=(z>0)&(z<1.5)
    ans[i]=1/(1+np.exp(np.clip(-1.5/z[i]+1.5/(1.5-z[i]),-700,700)))
    return ans
def modes(x):
    z=x-1.5;s=sin(pi*z);c=cos(pi*z)
    return np.stack([s**4,12*s*s*c*c-3*s**4])*((z>0)&(z<1))
u,g=np.polynomial.legendre.leggauss(32)
F=(modes(t[:,None]+d*u/2)@g)*np.sqrt(d)/2
F[1]*=np.linalg.norm(F[0])/np.linalg.norm(F[1])
vac=(16/(15*pi))**2/(2*pi)
def score(col):
    A=toeplitz(col,-col)
    out=[]
    for q in [np.ones(N),bump(t)]:
        e,V=np.linalg.eigh(1j*(q[:,None]*A)*q)
        v=(abs(F@V)**2)@np.maximum(0,e)/vac
        out.extend([abs(1-v[0]),v[1]])
    return out
def sample(k):
    col=np.zeros(N)
    for j in range(1,N):
        lo=((j-1)*d)**2;w=4*j*d*d
        r=np.sqrt(lo+w*rng.random(rng.poisson(k*w/2)))
        col[j]=np.dot(1-abs(r/d-j),np.sinc(r))/k
    return score(col)
def fmt(v):return ' '.join('%.8g'%x for x in v)
print('infinite intensity hard h null soft h null',fmt(score(d*np.sinc(d/2)**2*sin(pi*np.arange(N)*d)/pi)))
with open('slab.dat','w') as f:
    for k in [256,4096,65536]:
        vals=np.array([sample(k) for i in range(64)])
        for i,v in enumerate(vals):print(k,i,fmt(v),file=f)
        print('intensity median p95 bothPassRate',k,fmt(np.median(vals,axis=0)),fmt(np.quantile(vals,.95,axis=0)),fmt((vals.reshape(64,2,2).max(axis=2)<.01).mean(axis=0)))
