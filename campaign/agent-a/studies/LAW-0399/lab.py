"""Forecast only. Lattice, signed grating transfer, calibrated Gaussian uncertainty."""
import numpy as np
from numpy.linalg import inv, solve, eigvalsh, slogdet
from scipy.special import ndtr, roots_legendre, logsumexp
from scipy.stats import chi2, norm
from scipy.optimize import brentq
from math import pi
N=32
q=np.array([0,pi/8,pi/4])
K=4*np.sin(q/2)**2
B=np.array([.09,.25])
eps=.05
x0=np.repeat(1/6,2)
def ideal(x):
    return B[:,None]+2*np.asarray(x)[...,None]*K

L=2*np.eye(N)-np.roll(np.eye(N),1,axis=1)-np.roll(np.eye(N),-1,axis=1)
print('q/pi, K, Y_A, Y_B, hold_A, hold_B, minimum potential eigenvalue')
for i,k in enumerate(q):
    c=np.cos(k*np.arange(N))
    gap=10.
    predicted=ideal(x0)[:,i]
    for s,b in enumerate(B):
        result=0.
        for sign in (-1,1):
            lapse=1+sign*eps*c
            spring=(lapse+np.roll(lapse,-1))/2
            d=np.eye(N)-np.roll(np.eye(N),1,axis=1)
            V=d.T@(spring[:,None]*d)+np.diag(b*lapse+2*x0[s]*L@lapse)
            required=V@np.ones(N)
            assert np.max(abs(solve(V,required)-1))<2e-12
            result+=sign*(c@required)/(c@c)/(2*eps)
            gap=min(gap,eigvalsh(V)[0])
        assert abs(result-predicted[s])<1e-12
    print(*(f'{t:.8f}' for t in (k/pi,K[i],*predicted,*(eps*predicted),gap)))
# Stability bound for every trial in the prior and nominal source.
lower=B.min()*(1-eps)-2*.5*eps*K.max()
assert lower>0
print('onsite lower bound',round(lower,7))

# 4-vector d_s,j = (Y_s,j - Y_s,0) for j=1,2. Noise shared by contrasts.
T=np.kron(np.eye(2),np.array([[-1.,1.,0.],[-1.,0.,1.]]))
U=np.tile(np.eye(3),(2,1))
D=np.kron(np.eye(2),2*K[1:,None])
def cov(x,n=200,ref=.002,err=.001):
    rr=ideal(x).reshape(*np.shape(x)[:-1],6,1)
    gain=T@(rr*U)
    return (err/eps)**2/n*(T@T.T)+ref**2*(gain@np.swapaxes(gain,-1,-2))

critical=chi2.ppf(.95,4)
def design(n=200,ref=.002,err=.001):
    C=cov(x0,n,ref,err)
    M=D.T@inv(C)
    S=inv(M@D)
    W=S@M
    assert np.max(abs(W@D-np.eye(2)))<1e-12
    rms=np.sqrt(np.diag(S))
    rho=S[0,1]/np.prod(rms)
    shared=1/np.sqrt(np.sum(M@D))
    sep=np.sqrt(np.trace(S)-2*S[0,1])
    def power(x):
        # Omnibus chi-square test exceeds threshold if a projection does.
        delta=D@(x-x0)
        u=solve(C,delta)
        norm0=np.sqrt(u@delta)
        sd=np.sqrt(u@cov(x,n,ref,err)@u)/norm0
        return ndtr((norm0-np.sqrt(critical))/sd)
    deviation=lambda e: power(x0+[0.,e])
    threshold=brentq(lambda e:deviation(e)-.9,.0000001,.2)
    print(n,ref,err,'SE_A,SE_B,corr,SE_shared,SE_B-A,90pct deltaB,P_B10,P_zero_lower',
          *(f'{t:.7f}' for t in (*rms,rho,shared,sep,threshold,deviation(1/60),power(np.zeros(2)))))
    if n==200 and ref==.002 and err==.001:
        print('95pct halfwidth A,B,shared,B-A',
              *(f'{t:.7f}' for t in norm.ppf(.975)*np.array([*rms,shared,sep])))
        print('95pct simultaneous A,B',*(f'{t:.7f}' for t in norm.ppf(.9875)*rms))
        # Two directions per species are saturated if a K^2 term is allowed.
        E=np.column_stack((D,D*np.tile(K[1:],2)[:,None]))
        S4=inv(E.T@inv(C)@E)
        print('allow K^2, SE_A SE_B',*(f'{t:.7f}' for t in np.sqrt(S4.diagonal()[:2])))
        print('controller mismatch bound |deltaY_s,q| for <.001 bias',
              *(f'{t:.8f}' for t in .001/np.abs(W@T).sum(axis=1)))
for args in [(),(20,),(50,),(200,.010),(200,.002,.003)]:
    design(*args)

def logratio(xs):
    d=(x0-xs)@D.T
    c=cov(xs)
    return .5*(slogdet(cov(x0))[1]-slogdet(c)[1]
               -(d[...,None,:]@inv(c)@d[...,None])[...,0,0])

def evidence(order):
    g,w=roots_legendre(order)
    ed=[-.25,.13,1/6,.20,.5]
    pts=[];weights=[]
    for a,b in zip(ed,ed[1:]):
        pts.extend((a+b+(b-a)*g)/2)
        weights.extend(w*(b-a)/(2*.75))
    z=np.array(pts)
    logw=np.log(weights)
    a=logsumexp(logw+logratio(np.column_stack((z,z))))
    grid=np.stack(np.meshgrid(z,z,indexing='ij'),axis=2)
    b=logsumexp(logw[None,:]+logw[:,None]+logratio(grid))
    return np.array([logratio(np.array([0.,0.])),a,b])
v=evidence(96)
assert np.max(abs(v-evidence(72)))<1.e-7
print('at conformal mean, ln Z relative to fixed conformal, zero / shared / separate',
      *(f'{x:.6f}' for x in v))
# Exploratory calibration challenge. Unknown fixed errors up to .0005 on each Y.
from itertools import product
from scipy.stats import ncx2
C0=cov(x0)
bias=np.array(list(product([-.0005,.0005],repeat=6)))@T.T
worst=np.max(np.einsum('ij,jk,ik->i',bias,inv(C0),bias))
qrob=ncx2.ppf(.95,4,worst)
z=x0+[0.,1/60]
d=D@(z-x0)
u=solve(C0,d)
u/=np.sqrt(d@u)
power=ndtr((u@d+min(bias@u)-np.sqrt(qrob))/np.sqrt(u@cov(z)@u))
print('bounded offsets, max noncentrality, unadjusted size, adjusted critical, power lower',
      *(f'{t:.7f}' for t in (worst,ncx2.sf(critical,4,worst),qrob,power)))
