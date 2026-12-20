from numpy import pi,cos,sin
import numpy as np
from scipy.linalg import toeplitz
rng=np.random.default_rng(344220)
N=128;d=1/16;t=(np.arange(N)+.5)*d;k=2**20
u,g=np.polynomial.legendre.leggauss(48)
z=np.maximum(0,abs(t-4)-.5);q=np.ones_like(t);i=z>0
q[i]=1/(1+np.exp(np.clip(-3.5/z[i]+3.5/(3.5-z[i]),-700,700)))
lo=np.arange(N)*d
V=d*(lo+d/2)
cloud=rng.poisson(k*V,(64,N))/(k*V)
def fmt(v):return ' '.join('%.9g'%w for w in v)
with open('follow.dat','w') as out:
    for p in (pi,2.7):
        def modes(x):
            a=x-3.5;s=sin(pi*a);c=cos(pi*a)
            return np.stack([s**4,(12*s*s*c*c-4*s**4)*pi*pi/p**2+s**4])*((a>0)&(a<1))
        F=(modes(t[:,None]+d*u/2)@g)*np.sqrt(d)/2
        F[1]*=np.linalg.norm(F[0])/np.linalg.norm(F[1])
        vac=abs(np.dot(g,cos(pi*u/2)**4*np.exp(1j*p*u/2))/2)**2/(2*p)
        # integrals of sin(pr)/p times rising and falling triangles
        up=-cos(p*(lo+d))/p**2+(sin(p*(lo+d))-sin(p*lo))/(d*p**3)
        down=(cos(p*lo)-cos(p*(lo+d)))/p**2-up
        def calc(W):
            col=np.r_[0,(W*up)[:-1]+(W*down)[1:]]
            A=toeplitz(col,-col)
            out=[]
            for win in (np.ones_like(t),q):
                e,U=np.linalg.eigh(1j*win[:,None]*A*win)
                v=(abs(F@U)**2)@np.maximum(0,e)/vac
                out.extend([abs(v[0]-1),v[1]])
            return out
        vals=np.array([calc(w) for w in cloud])
        for j,line in enumerate(vals):print('%.9g'%p,j,fmt(line),file=out)
        print('momentum infinite median p95 winRate',fmt([p,*calc(np.ones(N)),*np.median(vals,axis=0),*np.quantile(vals,.95,axis=0),*(vals.reshape(64,2,2).max(axis=2)<.01).mean(axis=0)]))
