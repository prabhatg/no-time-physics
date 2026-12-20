"""Overlap rapidity metrology with explicit uniform causal diamonds."""
from flint import arb as A,ctx
from scipy.stats import binom
import numpy as np
from math import exp,log
ctx.prec=160
Ns=[64,1024,16384]
theta=[A(0),A(2).log(),A(1),A(3),A(6)]
M=512
def interval(x):
    d=10**10
    def show(t):
        m=abs(t)
        return ('-' if t<0 else '')+str(m//d)+'.'+str(m%d).zfill(10)
    return '['+show(int((x*d).lower().floor().unique_fmpz()))+','+show(int((x*d).upper().ceil().unique_fmpz()))+']'
logs=[A(0)]
harm=[A(0)]
for k in range(1,max(Ns)+1):
    logs.append(A(k).log())
    harm.append(harm[-1]+1/A(k))
def certificate(n,t):
    if t==0:
        return (A(0),)*6
    p=(-t).exp() if not t.overlaps(theta[1]) else A(1)/2
    q=1-p
    p0=q**n
    w=p0
    b=ss=count=A(0)
    H=harm[n]-t
    hb=p0*H
    hss=hb*H
    for k in range(1,n+1):
        w=w*(n+1-k)*p/(k*q)
        err=logs[n]-logs[k]-t
        count+=w
        b+=w*err
        ss+=w*err**2
        h=H-harm[k]
        hb+=w*h
        hss+=w*h**2
    assert (count+p0).contains(1)
    assert hb.upper()<=A('1.e-24') and hb.lower()>=(-q**(n+1)/((n+1)*p)-A('1e-24'))
    b=b/(1-p0)
    ss=ss/(1-p0)
    var=ss-b*b
    return p0,b,var,ss.sqrt(),hb,hss.sqrt()
print("N eta silence conditional_bias conditional_variance conditional_RMSE unconditional_harmonic_bias unconditional_harmonic_RMSE gate")
for n in Ns:
    for t in theta:
        rr=certificate(n,t)
        print(n,'%.9f'%float(t),*map(interval,rr),int(rr[0]<A('.01') and rr[3]<A('.05')))
rng=np.random.default_rng(362765)
def counts(n,d):
    # Reflection through origin leaves membership invariant, so draw only t>=0.
    out=np.zeros((len(theta),M),dtype='int64')
    for i in range(0,M,16):
        shape=(16,n)
        a=.5*rng.random(shape)**(1/d)
        t=.5-a
        r=a*rng.random(shape)**(1/(d-1))
        z=r*(rng.uniform(-1,1,shape) if d==4 else rng.choice([-1.,1.],size=shape))
        limit=.25+t*t-r*r
        for j,eta in enumerate(theta):
            tt=t*np.cosh(float(eta))-z*np.sinh(float(eta))
            out[j,i:i+16]=(np.abs(tt)<limit).sum(axis=1)
    return out
def tails(k,n,p):
    return min(1.,2*binom.cdf(k,n,p),2*binom.sf(k-1,n,p))
def read(n,k):
    return np.log(n/k[k>0])
print('d N eta sumK silent conditional_bias conditional_RMSE total_p silence_p')
smallest=1.
for d in (2,4):
    for n in Ns:
        for t,k in zip(theta,counts(n,d)):
            e=float(t)
            fail=int(np.sum(k==0))
            delta=read(n,k)-e
            p=exp(-e)
            pt=tails(sum(k),M*n,p)
            ps=tails(fail,M,(1-p)**n)
            smallest=min(smallest,pt,ps)
            print(d,n,'%.8f'%e,sum(k),fail,*('%.7f'%x for x in [delta.mean(),np.sqrt((delta**2).mean()),pt,ps]))
print('minimum tail, criterion',round(smallest,8),smallest>=.0001)
