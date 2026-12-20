"""Flat-patch first variation. Gauss refinement and independent scrambled nets."""
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import qmc

P=30.
B=4*np.pi/3
def weight(z,c,deriv=False):
    x=np.log1p(z)
    s=c*B*(x-z/(1+z))
    pol=(-10+s*(25+s*(-12+4*s/3)) if deriv else 1+s*(-9+s*(8-4*s/3)))
    return np.exp(-s)*pol

def calc(N,F,c):
    a,b=roots_legendre(N)
    a=(a+1)/2
    b=b/2
    r=1-a**3
    wr=9*a**2*r**2*b
    up=P*a
    vp=F*a
    # Unit ball measure, then time volume divided by e^(3F) on future side.
    wp=P*b*B*(-np.expm1(-up))**3
    wf=F*b*B*(np.exp(vp-F)-np.exp(-F))**3
    def endpoint(u,w):
        z=np.sinh(u[:,None]/2)**2*(1-r**2)
        return c*np.sum(w[:,None]*wr*weight(z,c))
    A=endpoint(up,wp)
    U=endpoint(vp,wf)
    I=0.
    if F:
        R=r[:,None,None]; S=r[None,:,None]
        one=1-R*R
        two=1-S*S
        both=2*(1-R*S+2*R*S*a**2)
        ww=wr[:,None,None]*wr[None,:,None]*(2*a*b)
        for u,past in zip(up,wp):
            D=np.expm1(u)
            for v,fut in zip(vp,wf):
                E=-np.expm1(-v)
                z=(D*D*one+E*E*two+D*E*both)*(.25*np.exp(v-u))
                I+=past*fut*np.sum(ww*weight(z,c,True))
    Ip=P-11/6+3*np.exp(-P)-1.5*np.exp(-2*P)+np.exp(-3*P)/3
    If=(np.expm1(3*F)/3-1.5*np.expm1(2*F)+3*np.expm1(F)-F)*np.exp(-3*F)
    vol_error=max(abs(wp.sum()/B/Ip-1),abs(wf.sum()/B/If-1) if F else abs(wf.sum()),abs(wr.sum()-1))
    return np.array([A,U,c*c*I]),vol_error

def nets(F,c):
    if not F:return 0.,0.
    vals=[]
    for i in range(12):
        u,v,r,s,a=qmc.Sobol(5,scramble=True,seed=34650+i).random_base2(15).T
        t=np.exp(u*P)
        b=(1+v*np.expm1(3*F))**(-1/3)
        r=(t-1)*np.cbrt(r)
        s=(1-b)*np.cbrt(s)
        z=((t-b)**2-r*r-s*s+2*r*s*(2*a-1))/(4*t*b)
        integrand=(1-1/t)**3*(1-b)**3*weight(z,c,True)
        vals.append(np.mean(integrand)*P*B**2*(-np.expm1(-3*F))/3*c*c)
    return np.mean(vals),np.std(vals,ddof=1)/np.sqrt(12)

print('mu F past future_scaled interior_scaled cancellation derivative max_rel_shift vol_err16 vol_err28 sobol_scaled sobol_SE gauss_ok sobol_ok forecast_ok')
for mu in [.1,.3]:
    c=mu**4/36
    for F in [0,3,5,10,30]:
        low,el=calc(16,F,c)
        high,eh=calc(28,F,c)
        A,U,I=high
        D=1-A-(U+I)*np.exp(3*F)
        delta=max(abs(low-high)/np.maximum(abs(high),1e-90))
        val,se=nets(F,c)
        print(mu,F,*('%.11g'%n for n in [A,U,I,-I/U if F else 0,D,delta,el,eh,val,se]),delta<.01,abs(val-I)<=5*se+.001*abs(I),(F<5 or D<0) and (not F or 0<-I/U<.5))
