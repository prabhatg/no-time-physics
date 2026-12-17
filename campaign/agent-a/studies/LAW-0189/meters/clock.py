"""Moving neutral pair clock. Energies and frequencies in coarse units."""
from math import pi
import numpy as np
import sys
def fmt(x):return ' '.join(f'{a:.7g}' for a in np.ravel(x))
def energy(k):
    B=np.prod(1-(2/3)*np.sin(k/2)**2,axis=-1)
    return np.arccosh(3.02/B-2),B/2
def line(k,T):
    e,b=energy(k)
    t=np.arange(T)
    return (np.exp(-e*t)+np.exp(-e*(T-t)))/(-np.expm1(-e*T)*b*np.sinh(e))
def lines(L,n,r,theta=0.):
    step=2*pi/L
    k=np.array([[i+theta,r,j] for i in range(L) for j in range(L)])*step
    q=step*np.array([n,0,0])-k
    return k,q
def explicit(T):
    A=np.zeros((2,2,T))
    for a,r in np.ndindex(2,2):
        k,q=lines(6,a*2,r)
        A[a,r]=(line(k[:,None,:],T)*line(q[:,None,:],T)).mean(0)
    return A
def metric(E,p):
    lo,hi=E
    c2=(hi**2-lo**2)/p**2
    dk=(hi[1]-hi[0])/(lo[1]-lo[0])
    ref=lo.sum()/hi.sum()
    return np.array([*c2,dk,ref,dk/ref-1])
def control():
    for L in [6,8,12,16,24,32]:
        f=2*pi/L
        E=np.empty((2,2));minimum=E.copy()
        for a,r in np.ndindex(2,2):
            k,q=lines(L,a*2,r)
            E[a,r]=2*energy(np.array([a,r,0])*f)[0]
            minimum[a,r]=min(energy(k)[0]+energy(q)[0])
        assert np.max(abs(E-minimum))<1e-10
        p=2*f
        print('L',L,'levels',fmt(E),'c2 beat predicted defect',fmt(metric(E,p)))
        print('photon',fmt(4*np.arcsinh(np.sin(p/4))/p),'speeds',fmt(np.sqrt(metric(E,p)[:2])))
        W=np.zeros((2,2))
        for h,n in np.ndindex(2,2):
            k,q=lines(L,n,0,h*.5)
            W[h,n]=min(energy(k)[0]+energy(q)[0])
        print('odd thresholds',fmt(W),'same c2 periodic twisted, mixed c2',fmt([*((W[:,1]**2-W[:,0]**2)/f**2),(W[1,1]**2-W[0,0]**2)/f**2]))

def read(c,t):
    m=(c+np.roll(c[...,::-1],1,axis=-1))/2
    a,b,d=np.moveaxis(m[...,t-1:t+2],-1,0)
    with np.errstate(invalid='ignore',divide='ignore'):
        e=np.arccosh((a+d)/(2*b))
    e[~((a>b)&(b>d)&(d>0))]=np.nan
    return e
def score(path):
    A=np.loadtxt(path).reshape(65,2,2,-1)
    T=A.shape[-1]
    print('period',T)
    assert np.max(abs(A[0]-explicit(T)))<2e-9
    for tag,s in [('free',A[:1]),('cold',A[1:33]),('hot',A[33:])]:
        c=s.mean(0)
        if len(s)>1:
            B=s.reshape(4,8,2,2,T).mean(1)
            J=B[...,2]-B[...,-2]
            print(tag,'reversal mean',fmt(J.mean(0)),'SE',fmt(J.std(0,ddof=1)/2))
        print(tag,'C 1..4',fmt(((c+np.roll(c[...,::-1],1,axis=-1))/2)[...,1:5]))
        for t in (2,3):
            e=read(c,t)
            y=metric(e,4*pi/6)
            print(tag,t,'levels',fmt(e),'c2 beat predicted defect',fmt(y))
            if len(s)==1:continue
            JK=np.array([metric(read((4*c-b)/3,t),4*pi/6) for b in B])
            print(tag,t,'finite jackknife',fmt(np.isfinite(JK).sum(0)),'SE',fmt(np.sqrt(.75*np.sum((JK-JK.mean(0))**2,0))))
if __name__=='__main__':
    if len(sys.argv)==1:control()
    else:score(sys.argv[1])
