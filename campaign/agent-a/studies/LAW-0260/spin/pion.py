import numpy as np
from scipy.special import kv
from numpy.polynomial.legendre import leggauss
m=.137
M=m*m
F=.086
z=.48
delta=(1-z)/(1+z)
gamma=z/(1+z)**2
gA=1.27
x=M*delta
l7=.00279
D=.45/gA
B=8*gamma*delta*l7*M/F**2
def logpart(w):
    sig=np.sqrt(1-4*M/w)
    re=-2*np.arctanh(np.where(w>0,sig,1/sig))
    return sig*(re+1j*np.pi*(w>0))
def amp(s,t,u):
    d=(-.72*(s-M)*(s-2*M)+8.62*(4*M**2+t*t+u*u-3*M*(t+u))
       +(11*t*t+8*t*u+11*u*u-15*M*(t+u))/3
       +3*s*(s-M)*logpart(s))
    for w in [t,u]:
        d=d+(9*M*M+(w-4*M)*(s+2*w))*logpart(w)
    return s-M,d/(96*np.pi**2*F**2),-(s-2*M)
def quad(T,n,cut=.5):
    a,w=leggauss(n)
    u=(a+1)/2
    y=a[None,:]
    # split at the diagnostic CM cut
    t0=2*m/T
    v=cut/T
    X=np.concatenate((t0+(v-t0)*u*u,v+(t0+55-v)*u))[:,None]
    dw=np.concatenate(((v-t0)*u*w,(t0+55-v)*w/2))[:,None]
    s=(T*X)**2
    b=np.sqrt(1-4*M/s)
    t=M+(M-s)*(1-b*y)/2
    h=M+(M-s)*(1+b*y)/2
    W=dw*w[None,:]/2*X**3*kv(2,X)*b*(1-M/s)**2
    elements=[amp(*q) for q in [(s,t,h),(t,s,h),(h,t,s)]]
    R=sum((D*q[0])**2 for q in elements)
    base=np.sum(W*R)
    assert abs(np.sum(W*D**2*(s-M)**2*(1.5+b*b/6))/base-1)<1e-12
    ans=[np.sum((W*R)[n:])/base]
    for v in (0,-2,2):
        d=D+v*x/gA
        lo=nlo=sq=0
        for e,g,l in elements:
            a0=d*e
            a1=d*g+B*l
            lo=lo+a0**2
            nlo=nlo+a0**2+2*a0*a1.real
            sq=sq+abs(a0+a1)**2
        assert (sq-nlo).min()>-1e-13
        ans.extend([np.sum(W*row)/base for row in (lo,nlo,sq)])
        if v==0:
            ans.extend([np.sum((W*nlo)[:n])/np.sum((W*R)[:n]),np.sum((W*sq)[:n])/np.sum((W*R)[:n])])
    ans.extend([np.sum(W)*3*(M*B)**2/base, np.sum(W*sum((B*q[2])**2 for q in elements))/base])
    def split(mc,m0,sub):
        ans=0
        for p,q,r,fac in [(mc,mc,m0,1),(m0,mc,mc,2)]:
            xx=(p+q)/T+55*u**2
            s=(T*xx)**2
            b=np.sqrt((1-(p+q)**2/s)*(1-(p-q)**2/s))
            bf=1-r*r/s
            if fac==1:
                S=(s-sub)**2
            else:
                S=(p*p-bf*(s+p*p-q*q)/2-sub)**2+(bf*s*b)**2/12
            ans+=fac*np.sum(55*u*w*xx**3*kv(2,xx)*b*bf**2*D**2*S)
        return ans/base
    assert abs(split(m,m,M)-1)<1e-9
    ans.extend(split(.13957039,.1349768,p**2) for p in [.1349768,m])
    return np.array(ans)
print('D B δ l7',*(f'{a:.10g}' for a in [D,B,delta,l7]))
print('T n tail LO NLO square NLOcut squareCut LO- NLO- sq- LO+ NLO+ sq+ localMinimum Dzero splitNeutral splitRef')
for T in [.02,.04,.06]:
    prev=None
    for n in [64,128]:
        ans=quad(T,n)
        print(T,n,*(f'{a:.8g}' for a in ans))
        if prev is not None:assert max(abs(ans/prev-1))<2e-7
        prev=ans
