"""Mean continuum commutator. No cosmological fit or random graph draws."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.special import expit,roots_legendre
from math import pi

def row(*xs):
    print(' '.join('%.10g'%x for x in xs))

def quad(a,b,n):
    z,w=roots_legendre(n)
    return a+(z+1)*(b-a)/2,w*(b-a)/2

def taper(v):
    return expit(1/v-1/(1-v))

def ratios(x,n):
    # F is the normalized cosine Fourier transform of window squared.
    v,w=quad(0,1,n)
    F=np.sinc(x/pi)
    G=(.5*np.sinc(x/(2*pi))+.5*np.cos(np.outer(x,.5+.5*v))@(w*taper(v)))/.75
    c=np.stack([F,G])
    return np.sqrt((1-c)/(1+c))

def check(freq):
    # Build the weighted commutator directly on slab T=1.
    x,w=quad(0,.25,32)
    y,z=quad(.25,.5,64)
    t=np.concatenate([x,-x,y,-y])
    r=np.sqrt(np.concatenate([w,w,z,z]))
    a=np.sqrt(taper(4*y-1))
    b=np.concatenate([np.ones(2*len(x)),a,a])
    f=(abs(t)<.25)*r
    ans=[]
    for s in (r,b*r):
        j=1j*s[:,None]*s[None,:]*np.sin(freq*(t[:,None]-t[None,:]))/freq
        d,V=np.linalg.eigh(j)
        W=(V*np.maximum(d,0))@V.conj().T
        assert np.max(abs(W-W.T-j))<1e-10
        variance=abs(np.sum(f*r*np.exp(1j*freq*t)))**2/(2*freq)
        ans.append((f@W@f).real/variance)
    return ans

def infinite(m,n):
    # Common constants cancel in ratios. Retain absolute normalization.
    r,w=quad(0,.25,n)
    k=(np.arange(40)[:,None]*.25+r).ravel()
    w=np.tile(w,40)*k*k*np.exp(-k*k)/(4*pi*pi)
    q=np.hypot(k,m)
    t,u=quad(0,.2,4*n)
    p=u*np.exp(-1/(1-(t/.2)**2))
    z=np.outer(q,t)
    e=(2*(np.cos(z)@p))**2*w/q
    o=(2*(np.sin(z)@(t*p)))**2*w/q
    out=[]
    for T in times:
        R=ratios(T*q,16*n)
        out.append([e.sum(),o.sum(),*list(R@e/e.sum()),*list((1/R)@o/o.sum())])
    return np.array(out)

times=[1,2,4,8,16,32,64]
for mass in [0,3]:
    q=np.hypot(mass,pi*np.arange(1,4))
    A=ratios(q,256)
    assert np.max(abs(A-np.array([check(v) for v in q]).T))<1e-8
    print('mass T worst_error_hard soft all_mode_pass')
    for T in times:
        A=ratios(T*q,512)
        errors=np.max(np.maximum(A,1/A)-1,axis=1)
        row(mass,T,*errors,*(errors<=.01))
    a,b=infinite(mass,16),infinite(mass,32)
    err=abs(b-a).max()
    assert err<1e-6
    row(err)
    print('mass T vacuum_even vacuum_odd hard_even soft_even hard_odd soft_odd both_pass_hard soft')
    for T,values in zip(times,b):
        E=abs(values[2:].reshape(2,2)-1).max(axis=0)
        row(mass,T,*values,*(E<=.01))

prior=np.array([.591197754,.156053334,.0340392505])
sizes=2.**np.arange(10,19,4)
print('prior endpoint exponent; projected 1 percent sample counts from each mean')
row(np.log(prior[0]/prior[-1])/np.log(sizes[-1]/sizes[0]),*(sizes*(prior/.01)**2))
