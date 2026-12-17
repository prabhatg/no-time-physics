import numpy as np
from scipy.special import exp1
from scipy.optimize import brentq
from math import pi,exp,sqrt
from inputs import params
def sea(m,L,st):
    s=np.sin(np.arange(L)*2*pi/L)**2
    d=4*np.sin(np.arange(L)*pi/L)**2
    x=s[:,None]+s[None,:]
    y=d[:,None]+d[None,:]
    b=0
    for i in range(L):
        b+=np.sqrt(x+s[i]+(m if st else m+(d[i]+y)/2)**2).mean()/L
    return b*(-.5 if st else -2)
def volume(L):
    d=4*np.sin(np.arange(L)*pi/L)**2
    plane=d[:,None]+d[None,:]
    flux=np.zeros_like(plane)
    moments=np.zeros(3)
    for x in d:
        a=x+plane
        w=np.sqrt(a)
        moments+=np.array([w.mean(),(w*(1+a/12)).mean(),(w/np.sqrt(1+a)).mean()])/L
        flux+=np.divide(plane,w,out=np.zeros_like(plane),where=w>0)/L
    print('L',L,'primary hard soft moments %.10f %.10f %.10f'%tuple(moments))
    out=list(moments)
    for name,st,I,c in params:
        e=sea(.1,L,st)
        out.append(e)
        print(name,'I %.9g c %.9g sea %.10f photon %.10f cancel-c %.10f'%(I,c,e,c*moments[0],-e/moments[0]))
        print('sum primary hard soft %.9f %.9f %.9f'%tuple(e+c*moments))
        for kind,spectrum in [('normal',flux*I*c/2),('surface',plane)]:
            for r in [1,4,16]:
                s=r/(4*pi)
                x=.01*s
                Wf=2*(1+int(st))*(exp(-x)-x*exp1(x))
                a=spectrum[spectrum>0]*s
                assert len(a)==L*L-1
                D=r*np.exp(-a).sum()/L**2
                C=-r*.5*exp1(a).sum()/L**2
                print(kind,'r %d rD %.7f rC %.7f Wf %.7f Wvec %.7f W %.7f continuum %.7f'%(r,D,C,Wf,2+12*C,Wf+2+12*C,Wf-4))
        if L==128:
            for j,moment in enumerate(moments):
                f=lambda m:sea(m,L,st)+c*moment
                if f(0)>=0:
                    m=brentq(f,0,max(2.,2.1*c*moment))
                    print('fixed c cancellation',j,'m %.8f'%m)
                else:print('fixed c cancellation',j,'none')
    return np.array(out)
if __name__=='__main__':
    for L in [64,128,256]:
        values=volume(L)
        if L==256:
            delta=max(abs(values-old))
            print('largest grid step %.11g'%delta)
            assert delta<1e-5
        old=values
    # Exploratory self-consistent roots using parent's polar quadrature
    import sys
    sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
    from polar import solve
    for L,n in [(64,32),(128,48)]:
        q=2*np.sin(np.arange(L)*pi/L)**1
        v=q[:,None]**2+q[None,:]**2
        M=sum(np.sqrt(v+a*a).mean()/L for a in q)
        def energy(m,st):
            _,I,K,*_=solve(m,n,int(not st))
            return sea(m,L,st)+M*sqrt(K/I)
        for st in (0,1):
            for m in [.01,.1,.8,1.6,4,8]:
                print('running',L,'stag' if st else 'Wilson',m,'%.9f'%energy(m,st))
        root=brentq(lambda m:energy(m,True),1.6,4)
        print('running stag crossing %.9f'%root)
