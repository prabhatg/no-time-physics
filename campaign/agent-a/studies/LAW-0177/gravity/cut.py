import numpy as np
import scipy
from scipy.special import exp1, jv
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi, exp, sqrt
from collections import defaultdict
import sys
print('python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)

def quad1(fn,u,tol):
    return quad(fn,0,u,epsabs=tol,epsrel=tol,limit=200)[0]

def counts(L,tol):
    unique=4*pi/15*quad1(lambda s:s**5*exp(-pi*s**4/3),L,tol)
    links=4*pi*quad1(lambda u:(L-u)*u*quad1(lambda r:r*r*exp(-pi*(u*u-r*r)**2/24),u,tol),L,tol)
    return np.array([unique,links,2*pi*L**6/45,links/(pi*L**4/sqrt(6))])

a=sqrt(3)/10
print("depth, one successor, links, comparable, link/asymptotic")
for L in (1,2,4,8):
    x=counts(L,1e-9)
    y=counts(L,1e-12)
    print(L,*y,"refinement",max(abs(x-y)))
    assert np.allclose(x,y,atol=1e-8,rtol=1e-8)
    assert y[0]<=y[1]<=y[2]
assert abs(y[0]-a)<1e-12

s=1/(4*pi)
def heat(name,d,spec):
    D,C,H=[d*sum(w*f(s*lam) for w,lam in spec) for f in (lambda t:exp(-t),lambda t:-exp1(t)/2,lambda t:exp(-2*t))]
    W=2+12*C
    print(name,d,D,C,W,H)
    return np.array([D,C,W,H])

print("label,density,D0,C,W,D(2s0)")
for v in (a,2*a,exp(2*s),1/exp1(2*s)):
    t=heat('pair',v,[(1,2)])
    assert max(abs(t[:3]/[1,-.5,-4]-1))>.01
for L in (1,2,4,8):
    for tag,d in zip(('links','comparable'),counts(L,1e-12)[1:]):
        heat(tag+str(L),d,[(1,2)])
for m in (1,2,4,8,16,32,64):
    t=heat('fan'+str(m),a,[(1-1/m,1),(1/m,m+1)])
    assert t[0]<.99 and t[1]>-.495
for xtol in [1e-10,1e-14]:
    r=brentq(lambda x:exp1(x)-exp(-x),.1,1.,xtol=xtol)
    t=heat('tuned eigenvalue '+str(r/s),exp(r),[(1,r/s)])
    assert np.allclose(t[:3],[1,-.5,-4],atol=1e-8,rtol=0)
    assert abs(t[3]-.5)>.005

def H(p):
    x=p[p>0]
    return -np.dot(x,np.log(x))

def probs(k,M):
    return jv(np.arange(-M,M+1),k)**2

# SU(3) Dynkin labels. Multiply by fundamental plus conjugate.
def nonabelian(N,k,M):
    if N==2:
        d=np.arange(1,M+1,dtype=float)
        w=(d*jv(d,2*k)/k)**2
    else:
        power={(0,0):1}
        amp=defaultdict(complex)
        factor=1
        for n in range(M+1):
            nxt=defaultdict(int)
            for (i,j),coef in power.items():
                amp[i,j]+=factor*coef
                for b,c in ((i+1,j),(i-1,j+1),(i,j-1),(i,j+1),(i+1,j-1),(i-1,j)):
                    if min(b,c)>=0:
                        nxt[b,c]+=coef
            factor*=.5j*k/(n+1)
            power=nxt
        d=np.array([(i+1)*(j+1)*(i+j+2)/2 for i,j in amp])
        w=abs(np.array(list(amp.values())))**2
    assert abs(w.sum()-1)<1e-12
    return np.array([w.sum(),H(w),2*w@np.log(d),H(w)+2*w@np.log(d)])

print("group cutoff, mass, rep entropy, matrix term, extended entropy")
for N in (2,3):
    x=nonabelian(N,.5,24)
    y=nonabelian(N,.5,36)
    print(N,24,*x)
    print(N,36,*y)
    assert max(abs(x-y))<1e-8

assert H(probs(0,15))==0.
def fan(M):
    p=probs(.5,M)
    print("U(1) cutoff, mass, entropy",M,p.sum(),H(p))
    q=p
    scores=[]
    print("m, lower entropy, per upper rotor, direct entropy, direct per arm, paired sums entropy")
    for m in (1,2,4,8,16,32,64):
        row=[m*H(p),m*H(p)/(m+1),H(q),H(q)/m,m*H(np.convolve(p,p))/2 if m>1 else H(p)]
        print(m,*row)
        if m>1: assert row[3]<H(p) and row[4]<row[0]
        scores.append(row)
        q=np.convolve(q,q)
    return np.array(scores)
assert max(abs(fan(10)-fan(16)).flat)<1e-8
p=probs(.5,16)
print('step, centered entropy slope, modular slope, residual')
for h in (1e-3,1e-5):
    hi,lo=probs(.5+h,16),probs(.5-h,16)
    dS=(H(hi)-H(lo))/(2*h)
    dK=-(hi-lo)@np.log(p)/(2*h)
    print(h,dS,dK,dS-dK)
assert abs(dS-dK)<1e-7
