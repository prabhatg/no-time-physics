import numpy as np
from scipy.integrate import quad
from scipy.special import k1, kv
from scipy.optimize import brentq
pi=np.pi
Mpl=2.435e18
f2=.938272*Mpl
def alpha(T,hybrid=True):
    return 1/(8.47+(7*np.log(T/91.19)-8/3*np.maximum(np.log(T/30000),0)-(2+int(hybrid)/3)*np.maximum(np.log(T/100000),0))/(2*pi))
def components(z):
    if z>160:return np.zeros(2)
    def c(x):
        a=1-(z/x)**2
        w=-np.log1p(-a)-a-a*a/2 if a>.005 else sum(a**j/j for j in range(3,9))
        return (x*x-z*z)*k1(x)*w
    def ann(x):
        return x*x*k1(x)*2*np.arccosh(x/(2*z))
    return np.array([quad(fn,l,l+90,epsabs=1e-80,epsrel=1e-9)[0] for fn,l in [(c,z),(ann,2*z)]])
def gamma(T,hybrid=True,scale=1):
    return alpha(T*scale,hybrid)*T/(2*pi*pi*f2)*sum(n*m*m*components(m/T).sum() for n,m in [(4,30000),(3,100000)])
def boson(z):
    j=np.arange(1,256)
    p=z*z*kv(2,j*z)/j**2
    rho=3*p+z**3*kv(1,j*z)/j
    return 15/pi**4*np.array([rho.sum(),.75*(rho+p).sum()])
def gstar(T,hybrid=True):
    g=np.array([106.75,106.75])
    for m,n,h in [(1100,8,8),(30000,48,0),(100000,36,12)]:
        z=m/T
        g+=n*(boson(z)-boson(2*z)/8)+h*int(hybrid)*boson(z)
    return g
def H(T,hybrid=True):
    return np.sqrt((gstar(T,hybrid)[0]+1)*pi*pi/90)*T*T/Mpl
def projected(T,h,reg=0):
    # Regulator stress leaves the vacuum Yukawa untouched.
    return alpha(T,h)*T/(2*pi*pi*f2)*sum(n*m*m*components(np.sqrt((m/T)**2+reg*4*pi*alpha(T,h)/3)) for n,m in [(4,30000),(3,100000)])
def report():
    for h in [True,False]:
        print('hybrid',h)
        def ratio(T,s=1):
            return gamma(T,h,scale=s)/H(T,h)
        for T in [537000,100000,30000,10000,5200,5000,4800,3000,1000]:
            a=projected(T,h)/H(T,h)
            b=projected(T,h,1)/H(T,h)
            assert abs(a.sum()/ratio(T)-1)<1e-8
            print('T alpha gR gS rate C/H A/H total/H reg/H',T,*[f'{v:.8g}' for v in [alpha(T,h),*gstar(T,h),gamma(T,h),*a,a.sum(),b.sum()]])
        ts=np.geomspace(1000,537000,100)
        rr=np.array([ratio(t) for t in ts])
        assert np.sum(np.diff(rr>1)!=0)==1
        for scale in [.5,1,2]:
            t=brentq(lambda x:ratio(x,scale)-1,3000,10000)
            print('scale T_d gR gS',scale,*[f'{v:.9g}' for v in [t,*gstar(t,h)]])
        t=brentq(lambda x:projected(x,h,1).sum()/H(x,h)-1,3000,10000)
        print('reg TD',f'{t:.8g}')
if __name__=='__main__':report()
