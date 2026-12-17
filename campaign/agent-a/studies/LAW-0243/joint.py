from math import exp,pi,sqrt,log
import os
os.chdir('thermal')
from thermal.torque import model,fit,hc,s,np
from scipy.special import ndtr
f=model(2.e-5,.5); N=f(0)
def display(label,*xs): print(label,*('%.10g'%v for v in xs))
def project(X,W):
    v=X/s; w=W/s
    return (w-v*((v*w).sum(1)/(v*v).sum(1))[:,None]).ravel()
A=1/3
def result(m,step):
    Y=f(m/hc)
    X=N+A*Y
    gs=fit(X)[0][:,None]
    U=project(X,gs*Y)
    D=A*(f(m*exp(step)/hc)-f(m*exp(-step)/hc))/(2*step)
    V=project(X,gs*D)
    # independent residualization including 3 gain columns
    J=np.stack([np.concatenate([X[k]/s[k] if k==i else np.zeros(X.shape[1]) for k in range(3)]) for i in range(3)]+[(gs*Y/s).ravel()]).T
    b=(gs*D/s).ravel()
    P=V-U*(U@V)/(U@U)
    assert np.linalg.norm(b-J@np.linalg.lstsq(J,b,rcond=None)[0]-P)<1.e-9
    return np.array([U@U,V@V,P@P,(U@V)/sqrt((U@U)*(V@V))])
for m in [20.,5.43157422]:
    res=result(m,.0001)
    fine=result(m,.00005)
    assert max(abs(res/fine-1))<1e-5
    Ia,I,Ip,r=fine
    display('m range Ialpha Ilog_fixed Ilog_free correlation',m,hc/m,*fine)
    display('amplitude significance and 5sigma improvement factors',sqrt(Ia)*A,5/(sqrt(Ia)*A))
    if m==20:
        sd=sqrt(2.8**2+5.8**2)
        z=(13-m)/sd; p=ndtr(-z); phi=exp(-z*z/2)/sqrt(2*pi)
        energy=(m/sd)**2*(p+z*phi-phi**2/p)
        assert abs(energy-5.4441248353)<1.e-9
        for n in [.0050760736731,3.452031993e-8]:
            E=n*energy
            for G in [I,Ip]:
                display('n Iline Igravity Isum Icontrast Pempty',n,E,G,G+E,G*E/(G+E),exp(-n*p))
    display('m line THz band MHz',m,m/4.135667696,m/4.135667696/2)
    for gap in [10,20,40,60]:
        lam=hc/m
        x=gap/lam
        # infinite modulated parallel slabs at densities 19 and contrast 15 g/cc, thickness 20 um
        dp=2*pi*6.67430e-11*A*19000*15000*(lam*1.e-6)**2*exp(-x)*(1-exp(-20/lam))**2
        display('gap_um point_Ffraction contrast_Pa',gap,A*(1+x)*exp(-x),dp)
# AP shape at DESI LRG1, copied from parent six-bin design
from scipy.integrate import quad
z=.510; r=.00009
for name,E2 in [('bulk',lambda u:(1-r/3)*u+(r/3)*u**4),('Lambda',lambda u:.3*u**3+.69991+r*u**4)]:
    ap=sqrt(E2(1+z))*quad(lambda u:1/sqrt(E2(u)),1,1+z)[0]
    display(name+' AP residual/sigma',ap,(ap-.622)/.017)
