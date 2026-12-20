"""Local one-sided curvature from three unsynchronized echoes."""
from math import pi, sqrt
import numpy as np
from scipy.integrate import quad
def num(f,a,b):
    return quad(f,a,b,epsabs=1e-13,epsrel=2e-13)[0]
def means(f):
    return np.array([2*num(lambda u:(1-u)**3*(f(k+u)+f(k-u)),0,1)
                     for k in [-4,-2,0]])
def infer(Y,rho):
    # reader gets raw count triples and density only
    norm=2*pi*rho/3
    v,w,y=(Y/norm).T
    floor=(Y.mean(axis=1)+.5)/norm/10
    c=(v-2*w+y)/8
    b=(y-w)/2+2*c
    a=y-c/15
    low=np.minimum(a-b+c,a+b+c)
    vertex=-b/np.where(c==0,1,2*c)
    low=np.where((c>0)&(abs(vertex)<1),np.minimum(low,a+b*vertex+c*vertex**2),low)
    x,wt=np.polynomial.legendre.leggauss(96)
    P=a[:,None]+b[:,None]*x+c[:,None]*x**2
    D=(np.maximum(P,floor[:,None])**.25*wt).sum(1)
    L=np.maximum(a,floor)**.25
    z=np.maximum(a+b+c,floor)
    Q=c/z**1.5-3*(b+2*c)**2/(8*z**2.5)
    return np.column_stack([D,L,Q]),(low<floor)
def poly(b,c):
    return (lambda x:1+b*x+c*x*x,b+2*c,2*c)
def exp(b):
    return (lambda x:np.exp(b*x),b*np.exp(b),b*b*np.exp(b))
def targets(f,v,w):
    Rthird=.5*w/f(1)**1.5-3*v*v/(8*f(1)**2.5)
    return np.array([num(lambda x:f(x)**.25,-1,1),f(0)**.25,Rthird])
def fmt(*a):
    return ' '.join('%.9g'%t for t in a)
def score(Y,M,T):
    pred,flag=infer(Y,3*M/(2*pi))
    er=(pred-T)/np.r_[T[:2],1]
    rms=np.mean(er**2,axis=0)**.5
    ci=1.96*(er**2).std(0,ddof=1)/2/np.maximum(rms,1e-30)/sqrt(len(Y))
    print('M rms ci95 abs95 failures clipped',fmt(M,*rms,*ci,*np.quantile(abs(er),.95,axis=0)),*(abs(er)>[.05,.05,.01]).sum(0),sum(flag))
rng=np.random.default_rng(34431)
cases=[poly(0,0),poly(.10,0),poly(0,-.03),poly(.12,.04),exp(.1),exp(.4),
       (lambda x:1+.97*np.sin(2*pi*x),.97*2*pi,0),
       (lambda x:1+.4*(np.cos(4*pi*x)-3/(4*pi*pi)),0,-.4*(4*pi)**2)]
with open('geometry.dat','w') as out:
    for i,triple in enumerate(cases):
        f=triple[0]
        A=means(f);T=targets(*triple)
        F=2*num(lambda x:(1-x)*f(x)**.75,0,1)/f(1)**.25
        P=infer(A[None,:],3/(2*pi))[0][0]
        print('case means truth population flux',i,fmt(*A,*T,*P,F))
        if i<4:
            assert np.max(abs(P-T))<1e-12
        if i>=6:
            assert abs(A-1).max()<1e-12
        for M in [2048,2000000]:
            Y=rng.poisson(M*A,(256,3))
            for row in Y:print(*row,file=out)
            score(Y,M,T)
for k in range(6):
    d=2.**(-k)
    t=exp(.4*d)
    A=means(t[0])
    q=infer(A[None,:]*2e8,3/(2*pi)*2e8/d**4)[0][0,-1]
    r=targets(*t)[-1]/d**2
    print('d predicted target error',fmt(d,q,r,q-r))
P=infer(means(cases[3][0])[None,:],3/(2*pi)*1.21)[0][0]
print('21pct density error D L Rthird factors',fmt(*(P/targets(*cases[3]))))
print('flat reference M for .01 RMS from linearization',6/(64*.01**2))
