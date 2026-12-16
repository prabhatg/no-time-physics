"""Synthetic diagnostic after calibration, separate deterministic quadrature."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as S
import csv,sys
rng=np.random.Generator(np.random.PCG64(225061))
N=10**8
mix=1/2000
x,w=leggauss(40)
x=(x+1)/2
w=w/2
def moments(a):
    W=w@(6*x*(1-x)*a(x)**4)
    def partial(t):
        return w@((t*x)*(t-t*x)*a(t*x)**4*t)
    c=w@(12*(1-x)*a(x)**4*np.array([partial(t) for t in x]))/W**2
    A=a(0)*a(1)/np.sqrt(W)
    M=(w@a(x)**2)/(a(0)*a(1))
    return np.array([c,A,M])
def fid(i):
    D=((i%3)+1)/4
    return lambda z:(1+D*z if i<3 else (1+(D*z)**2/2)/(1+D*z))
# Verify the projective transformation on all three moment functions.
DCT=np.array([moments(fid(i)) for i in range(6)])
for i in range(6):
    f=lambda z:3*z/(1+2*z)
    g=lambda z:np.sqrt(3)/(1+2*z)*fid(i)(f(z))
    assert np.max(np.abs(moments(g)-DCT[i]))<1e-12
z,l=S.symbols('z l', positive=True)
f=l*z/(1+(l-1)*z)
d=f.diff(z)
assert S.cancel(z*(1-z)*d-f*(1-f))==0
assert S.cancel(d.subs(z,0)*d.subs(z,1))==1
# Only compressed tallies enter these readers. No D, mass or field input.
def read(pair,matter=None):
    c=DCT[:,0]
    if matter is None:
        lo=(1-mix)*c+mix*.5
        hi=(1-mix)*c+mix*.8
        j=np.argmin(np.maximum(np.maximum(lo-pair,0),pair-hi))
        p=(pair-(1-mix)*c[j])/mix
    else:
        j=np.argmin(abs(c-pair))
        p=matter
    p=np.clip(p,.5,.8)
    R=np.sqrt(p/(1-p))-1
    return int(j),DCT[j,1],DCT[j,2]*(1+4*R)
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('profile,R,protocol,pooled,observed,charge,decoded_profile,relative_A,relative_T2,pass'.split(','))
for i in range(6):
    c,A,M=DCT[i]
    for r in [0,.125,.5,1]:
        p=(1+r)**2/(1+(1+r)**2)
        for label in ['tagged','mixed']:
            pooled=rng.poisson(2*N)
            if pooled<N:
                out.writerow([i,r,label,pooled,'','','','','',0])
                continue
            if label=='tagged':
                n=rng.binomial(N,c)
                q=rng.binomial(N,p)
                j,u,v=read(n/N,q/N)
            else:
                n=rng.binomial(N,(1-mix)*c+mix*p)
                q=''
                j,u,v=read(n/N)
            ae=abs(u/A-1)
            ve=abs(v/(M*(1+4*r))-1)
            out.writerow([i,r,label,pooled,n,q,j,'%.8g'%ae,'%.8g'%ve,int(max(ae,ve)<=.01)])
