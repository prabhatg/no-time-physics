from math import asinh,hypot,sqrt,sin
from scipy.optimize import brentq
import read
read.matched=True

def test(m,alpha,u):
    M=2*asinh(m)
    A=M*(2-alpha*alpha/16)
    B=M*(2-alpha*alpha/4)
    b=1+alpha*alpha/12
    k0=(A-B)*(A+B)/(2*A)
    P=u*A
    # on-axis constituent threshold plus exact continuum defect
    def D(t):
        d=sin(t/4)**2
        F=4*asinh(sqrt((m*m+d)/(1-2*d/3)))
        return F-hypot(2*M,t)
    def photon(q):
        return 4*asinh(sin(q/4))
    def tag(t,sign,face=True):
        f=lambda q:hypot(A,t)-hypot(B,t-sign*q)+((D(t)-D(t-sign*q)-photon(q)) if face else -q)
        q=brentq(f,0,6*k0,xtol=1e-18)
        return photon(q) if face else q
    null=read.line(k0/A,u,1,1,1)
    rival=read.line(k0/A,u,b,b,1)
    shift=(hypot(B,P-rival*k0)+rival*k0-hypot(A,P))/(M*alpha**4*u**2)
    f0=tag(0,1)
    f=tag(P,1)/f0
    r=tag(P,-1)/f0
    assert abs(tag(P,1,False)/(null*k0)-1)<1e-9
    y=read.run(m,alpha,u,1)
    tv=sqrt(1e10*read.KL(y['p_null'],y['p_rival'])/2)
    return f/null-1,f*r-1,rival/null-1,shift,tv
print("m alpha u face_forward_error face_product_error speed_shift mimic_coefficient lossy_Pinsker")
for m in (.1,.05,.025,.0125):
    for a in (1/32,1/16,1/8):
        for u in (.5,1):
            print(m,a,u,*('%.7g'%x for x in test(m,a,u)))

