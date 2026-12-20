"""Recreate same-realization propagation and solves with independent Poisson point sets."""
from ctypes import CDLL, c_int, c_double
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import pi, sqrt
import numpy as np

# A predecessor bit mask and its transpose give each open-interval count.
# Floating arithmetic has no fast math or fused multiply-add.
source = r"""
#include <vector>
#include <cmath>
#include <algorithm>
using W = unsigned long long;
extern "C" void solve(int n, double *t, double *w, double *f, double c, double d, double *out) {
    int blocks=(n+63)/64;
    std::vector<W> past(n*blocks,0),future(n*blocks,0);
    double *x=t+n,*y=x+n,*z=y+n,*link=out,*prod=out+n,*inv=out+2*n;
    std::vector<double> dist(n);
    for(int i=0;i<n;i++){
        W *a=&past[i*blocks];
        for(int j=0;j<i;j++){
            double X=x[i]-x[j],Y=y[i]-y[j],Z=z[i]-z[j],T=t[i]-t[j];
            dist[j]=T*T-((X*X+Y*Y)+Z*Z);
        }
        double u=0,v=0,b=0;
        for(int j=i-1;j>=0;j--) if(dist[j]>0) {
            int k=0;
            W *p=&future[j*blocks];
            for(int q=j/64;q<=i/64;q++)k+=__builtin_popcountll(a[q]&p[q]);
            a[j/64]|=1ULL<<(j%64);
            p[i/64]|=1ULL<<(i%64);
            if(!k)u+=f[j];
            b+=w[k]*link[j];
            v+=w[k]*inv[j];
        }
        link[i]=c*u;
        prod[i]=d*(link[i]-b);
        inv[i]=f[i]/d+v;
    }
}
"""
ell=.15
L=.30
eps=(ell/L)**4
c=ell**2/(2*pi*sqrt(6))
d=4/(L**2*sqrt(6))
mean=pi/(3*ell**4)
def weights(n):
    i=np.arange(n)
    # epsilon times the thinned coefficients including the prefactor
    a=eps/(1-eps)
    return eps*(1-eps)**i*(1-9*i*a+8*i*(i-1)*a*a-4/3*i*(i-1)*(i-2)*a**3)
def draw(rng):
    n=rng.poisson(mean)
    lag=np.sort(rng.random(n)**.25)[::-1]
    r=lag*rng.random(n)**(1/3)
    unit=rng.normal(size=(3,n))
    points=np.vstack((-lag,unit*(r/np.sqrt((unit**2).sum(axis=0)))))
    keep=rng.random(n)<(1-.6*lag)**4
    return points,points[:,keep]
def evaluate(p,check=False):
    pts=np.ascontiguousarray(np.column_stack((p,np.zeros(4))))
    n=pts.shape[1]
    f=(1+pts[0])**6
    w=weights(n)
    out=np.zeros((3,n))
    lib.solve(n,pts,w,f,c,d,out)
    if check:
        from scipy.stats import binom
        t,x,y,z=np.subtract(pts[:,:,None],pts[:,None,:])
        A=(t>np.sqrt(x*x+y*y+z*z)).astype(int)
        N=A@A
        b=eps*sum(a*binom.pmf(i,np.arange(n),eps) for i,a in enumerate([1,-9,16,-8]))
        D=d*(np.eye(n)-A*b[N])
        P=c*A*(N==0)
        ref=np.array([P@f,D@(P@f),np.linalg.solve(D,f)])
        assert abs(ref-out).max()<1e-10
    link,prod,inv=out[:,-1]
    return (n-1,link,prod,prod-1,inv,inv-link)
def experiment(reps,seed):
    test=np.random.default_rng(8026)
    for n in [0,1,2,63,64,65,100,180]:
        p=draw(test)[0]
        evaluate(p[:,::max(1,p.shape[1]//max(n,1))][:,:n],True)
    print('dense checks passed')
    rng=np.random.default_rng(seed)
    result=np.array([[evaluate(p) for p in draw(rng)] for _ in range(reps)])
    u,v=result.transpose(1,0,2)
    print('seed, paired reps',seed,reps)
    print('case quantity mean sd se min q05 q50 q95 max zeros')
    for case,pos in [('flat',u),('radiation',v),('difference',v-u)]:
        for name,y in zip(('N','P','DP','R','inverse','inverse-P'),pos.T):
            sd=y.std(ddof=1)
            print(case,name,*('%.10g'%b for b in (y.mean(),sd,sd/sqrt(reps),*np.quantile(y,[0,.05,.5,.95,1]))),int((y==0).sum()))
    # Exploratory gain calibration, comparing ratios without assuming independent arms.
    print('radiation/flat ratio paired_SE delta5_lower delta5_upper')
    for j,name in [(1,'P'),(2,'DP'),(4,'inverse')]:
        x,y=u[:,j],v[:,j]
        ratio=y.mean()/x.mean()
        se=(y-ratio*x).std(ddof=1)/(sqrt(reps)*x.mean())
        lo=(y.mean()-5*y.std(ddof=1)/sqrt(reps))/(x.mean()+5*x.std(ddof=1)/sqrt(reps))
        hi=(y.mean()+5*y.std(ddof=1)/sqrt(reps))/(x.mean()-5*x.std(ddof=1)/sqrt(reps))
        print(name,*('%.10g'%z for z in (ratio,se,lo,hi)))
if __name__=='__main__':
    with TemporaryDirectory() as folder:
        obj=Path(folder)/'order.so'
        run(['g++','-std=c++17','-O3','-march=native','-ffp-contract=off','-fPIC','-shared','-x','c++','-','-o',str(obj)],input=source,text=True,check=True)
        lib=CDLL(str(obj))
        arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
        lib.solve.argtypes=[c_int,arr,arr,arr,c_double,c_double,arr]
        lib.solve.restype=None
        experiment(2048,363178)
