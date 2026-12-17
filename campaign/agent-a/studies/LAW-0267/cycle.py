"""One periodic orbit and its energy loss, using mt as the dimensionless time."""
import numpy as np
from math import *
from scipy.fft import dct
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G=1555848.307; M=2.435e18; f=sqrt(M*.938272)
H=G**2/(sqrt(3)*M); m=sqrt(32)*G**2/f
rate=m**3/(32*pi*f*f*H)
def orbit(x,n=512,mode=False):
    # x=log((1-e)/e), e=E/G^4. Use a cosine coordinate 0..π from right to left.
    d=exp(x)/(1+exp(x)); e=1/(1+exp(x)); b=sqrt(e)
    a=(np.arange(n)+.5)*pi/n
    r4=d/(1+b)+2*b*np.cos(.5*a)**2
    z=np.sqrt(r4)
    w=r4**(-.75)
    av=lambda X:np.dot(w,X)/w.sum()
    press=2*av(np.sin(a)**2)
    z1sq=z*e*np.sin(a)**2/4
    z2=(e-1+r4*(6-5*r4))/8
    z3sq=z**3*(3-5*r4)**2*e*np.sin(a)**2/16
    A2,A4,A6=[8*av(j)/e for j in [z1sq,z2**2,z3sq]]
    lo=A4*sqrt(A4/A2);hi=sqrt(A4*A6)
    freq=1/w.mean()
    if not mode:return press,lo,hi,freq
    # Integrate the regular angle in uniform time. DCT midpoint samples.
    count=max(n,int(48/freq)+1)
    a=(np.arange(count)+.5)*pi/count
    th=solve_ivp(lambda t,y: (d/(1+b)+2*b*np.cos(.5*y)**2)**.75/freq,
                 (0,pi),[0.],method='DOP853',atol=2e-13,rtol=2e-12,t_eval=a)
    assert th.success
    zz=np.cos(th.y[0])
    # Subtract the constant exactly before Fourier transform
    v=b*zz/(1+np.sqrt(d/(1+b)+2*b*np.cos(th.y[0]/2)**2))
    cutoff=min(int(14/freq)+6,count//2)
    wj=np.arange(1,cutoff+1)*freq
    coeff=dct(v,type=2)[1:cutoff+1]/(2*count)
    moments=[16*np.sum(wj**p*coeff**2)/e for p in [2,4,5,6]]
    return press,lo,hi,freq,*moments,np.max(abs(np.array(moments)[[0,1,3]]/[A2,A4,A6]-1))
def grid(step=.16,n=512):
    X=np.arange(-16.,26.+step/2,step)
    pts=np.array([orbit(x,max(n,int(6*exp(-x/2)))) for x in X])
    # Turn off Fourier quadrature near the endpoints, retain exact orbital inequalities.
    Y=np.array([orbit(x,n,True)[6] if -10<x<15 else .5*(y[1]+y[2]) for x,y in zip(X,pts)])
    assert np.all((Y>=pts[:,1]*(1-1e-6)) & (Y<=pts[:,2]*(1+1e-6)))
    return PchipInterpolator(X,np.c_[pts[:,:3],Y],axis=0)
def evolve(q,tab,choice=3,xi=0.,start=-16,rtol=2e-9):
    # Independent variable x, d ln(1/e) / dx = 1-e.
    # Work with U=ln(rho/G^4), track density and expansion independently.
    def rhs(x,y):
        e=1/(1+exp(x)); d=1-e
        a,*F=tab(x)
        t=exp(-y[0]/2)
        DN=d/(3*a+q*t*F[choice-1])
        return -((4-xi)*(1-e*t*t)+3*a*e*t*t)*DN,DN
    # initial radiation zero (tiny starting offset is modeled separately)
    ini=[-log1p(exp(start)),0.]
    out=solve_ivp(rhs,[start,26],ini,method="DOP853",rtol=rtol,atol=1e-12,max_step=.22)
    assert out.success and min(out.y[0]+np.logaddexp(0,out.t))>-1e-7
    L,N=out.y[:,-1]
    assert L>log(1e-8)
    # Remaining scalar fraction negligible, transfer it at fixed total energy.
    shift=N+(L+log(1.e8))/(4-xi)-log(1.e8)/4
    return shift,32.9329557+shift-33.0203971,exp(-L)/(1+exp(26))
if __name__=='__main__':
    def say(tag,*v):print(tag,*['%.10g'%x for x in v])
    say('m H rate',m,H,rate)
    print('logit pressurePlusOne lossLower lossUpper frequency M2 M4 lossFourier M6 parsevalError')
    for x in [-10,-8,-5,-2,0,2,5,10,15]:
        row=orbit(x,1024,True);say('orbit',x,*row)
        assert row[-1]<2.e-5
    base=grid();fine=grid(.08,768)
    for xi in [0.,.01,.03]:
        for q in [1.,1.943763625,2.,3.,4.]:
            v=[evolve(q,base,c,xi) for c in [1,3,2]]
            f0=evolve(q,fine,3,xi)
            err=abs(f0[0]-v[1][0]); assert err<2e-5
            say('xi q L lowerRateShift fourierShift upperRateShift residual remainder change',xi,q,q/rate,v[0][0],f0[0],v[2][0],*f0[1:],err)
        y=brentq(lambda k:evolve(k,fine,3,xi)[1],.25,18)
        say('central xi q L',xi,y,y/rate)
    for x0 in [-10,-12,-14,-16]:
        say('start shift residual rem',x0,*evolve(2,fine,start=x0))
