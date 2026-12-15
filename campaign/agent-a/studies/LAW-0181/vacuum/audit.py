"""Vacuum action per 4-cell and matched symmetric-transfer contact test."""
from math import pi,log,exp,cosh,sinh,tanh,asinh,sqrt
import numpy as np
from scipy.special import exp1
def bounds(m):
    A=8*asinh(m/2)
    b=1/(2*sinh(A/2)**2)
    c0=log(2*sinh(A))
    top=log(2/b)
    lo=3*(top+c0)
    hi=6*c0+.5*log(tanh(3*A))
    return b,6*top,lo,hi,lo-2*log((4+m)**2+4),hi-4*(log(2)+2*asinh(sqrt(m/8)))
def temporal(m):
    t=2*pi*np.arange(8192)/8192
    worst=0.
    for q in [(0,0,0),(.2,.5,1),(pi,pi,pi)]:
        B=1+m+np.sum(1-np.cos(q))
        S=(np.sin(q)**2).sum()
        E=np.arccosh((1+B*B+S)/(2*B))
        assert E*len(t)>30
        worst=max(worst,abs(np.log((B-np.cos(t))**2+np.sin(t)**2+S).mean()-E-log(B)))
    assert worst<1e-8
    return worst
def sample(L):
    k=np.arange(L)*2*pi/L
    d=4*np.sin(k/2)**2
    y=np.sin(k)**2
    X=d[:,None]+d[None,:]
    Y=y[:,None]+y[None,:]
    normal,electric=np.zeros_like(X),np.zeros_like(X)
    gamma=0.
    for x in d:
        h=X+x
        w=2*np.arcsinh(np.sqrt(h)/2)
        gamma+=w.mean()/L
        proj=np.divide(X,h,out=np.zeros_like(X),where=h>0)
        normal+=np.sinh(w)*proj/(2*L)
        electric+=np.tanh(w/2)*proj/L
        assert np.max(abs(np.sinh(w)/2-(1+h/4)*np.tanh(w/2)))<1e-11
    masses=[.4,.2,.1,.05,.01]
    total=[]
    for m in masses:
        b,face,lo,hi,full_lo,full_hi=bounds(m)
        sea=measure=0.
        for i,x in enumerate(d):
            B=1+m+(X+x)/2
            sea-=2*np.arccosh((1+B*B+Y+y[i])/(2*B)).mean()/L
            measure-=2*np.log(B).mean()/L
        measure_g=1.5*log(2*pi*b)
        pure=face+gamma+measure_g
        f=pure+sea+measure
        total.append(f)
        print('L',L,'mass',m,'beta %.9f temporal <1e-8'%b)
        temporal(m)
        print('vacuum face %.8f photon %.8f electric_norm %.8f sea %.8f Wilson_norm %.8f'%(face,gamma,measure_g,sea,measure))
        print('zero-only %.8f saddle %.8f full_range %.8f %.8f pure_saddle %.8f pure_range %.8f %.8f'%(gamma+sea,f,full_lo,full_hi,pure,lo,hi))
        if m==.1:
            for meter,diag in [('site',normal),('electric',electric)]:
                assert len(diag[diag>0])==L**2-1
                for r in [1,4,16]:
                    s=r/(4*pi)
                    a=s*b*diag[diag>0]
                    D=r*np.exp(-a).sum()/L**2
                    C=-.5*r*exp1(a).sum()/L**2
                    x=s*log(1+m)**2
                    Wf=2*(exp(-x)-x*exp1(x))
                    print(meter,r,'rD %.8f rC %.8f Wvec %.8f Wf %.8f W %.8f Wcont %.8f'%(D,C,2+12*C,Wf,2+12*C+Wf,Wf-4))
    return np.array(total)
for L in [32,64,128]:
    v=sample(L)
    if L==128:
        print('drift %.8g'%max(abs(v-old)))
        assert max(abs(v-old))<1e-4
    old=v
