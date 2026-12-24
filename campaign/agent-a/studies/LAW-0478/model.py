"""Two-mass chiral pole, three-gas response and absolute bounds. SI lengths, eV energies."""
from math import sqrt,pi,exp,log,log10,expm1
import numpy as np
hc=1.973269804e-7
h=4.135667696e-15
hSI=6.62607015e-34
M=2.435e27; mp=938.272e6; mn=939.565e6
P=134.98e6; F=92.1e6; ga=1.2754
f=sqrt(M*mp)
b=F/(2*f)
# Stable small eigenvalue. u is m_light^2 / P^2.
u=2*b*b/(1+2*b*b+sqrt(1+4*b**4))
mix=b/sqrt((1-u)**2+b*b)
mass=P*sqrt(u); length=hc/mass
g=ga*mn/F*mix
alpha=g*g/(4*pi)
assert abs(u*u-(1+2*b*b)*u+b*b)<1.e-32 and abs(mix**2/u-1)<1e-14
gamma=np.array([-32.434,-11.777,3.491])
w=np.cross(np.ones(3),gamma);w/=np.linalg.norm(w)
assert w[0]>0 and abs(sum(w))<1e-14 and abs(w@gamma)<1e-13
ns=1e21;rs=.02;rd=.01;nd=1e18
K=hc**3/(4*mn**2)
gs=.9
def scaled(x):
    # Sphere form factor times exp(-x), stable for large optical depth.
    if x<.03:return (1+x*x/10+x**4/280+x**6/15120)*exp(-x)
    return 1.5*(x-1+(x+1)*exp(-2*x))/x**3
def pref(a):return -2*ns*K*gs*(w@a)/h*1e9
def base(r,L):
    return scaled(rs/L)*scaled(rd/L)*exp(-(r-rs-rd)/L)/r**3
def terms(r,L,al,a):
    x=r/L
    amp=pref(a)*al*base(r,L)
    return np.array([amp*(x*x+2*x+2),-amp*(1+x),amp*x*x])
def logTrace(r,L,al,a):
    return (log(abs(pref(a))*al)+log(scaled(rs/L))+log(scaled(rd/L))
            -(r-rs-rd)/L-log(r)-2*log(L))/log(10)
rows=[(1,0,-.2,0),(.718,.056,-.151,-.006),(.6,.026,-.145,-.008),
      (.546,-.004,-.083,-.0005),(.658,.020,-.181,-.006)]
def output():
    print('f GeV, ratio b, u, mass meV, length um, g, alpha',
          *['%.10g'%x for x in (f/1e9,b,u,mass*1e3,length*1e6,g,alpha)])
    print('weights',*['%.9g'%x for x in w])
    print('model, projected p,n,p-n, benchmark L,T,trace nHz, fixed log10|trace nHz|')
    for i,(n,p,j,k) in enumerate(rows):
        pr=np.array([-.03,p,k]);ne=np.array([.87,n,j]);a=pr-ne
        l,t,tr=terms(.1,.1,1e-10,a)
        assert abs(l+2*t-tr)<1e-15
        print(i,*['%.9g'%v for v in (w@pr,w@ne,w@a,l,t,tr,logTrace(.1,length,alpha,a))])
    print('distance, L,T,trace nHz, -d trace/dr nHz/m, force N at 1e18, source axial B T')
    for r in (.1,.15,.2):
        l,t,tr=terms(r,.1,1e-10,a)
        deriv=tr*(10+1/r)
        diff=(terms(r-1e-6,.1,1e-10,a)[2]-terms(r+1e-6,.1,1e-10,a)[2])/2e-6
        assert abs(deriv/diff-1)<1e-8
        print('%.2f'%r,*['%.10g'%x for x in [l,t,tr,deriv,deriv*hSI*1e-9*nd,2e-7*1.0746175e-26*ns/r**3]])
    # g²/(4π) <= twice the small-mixing expression for all positive f.
    const=(ga*mn*hc/(F*P))**2/(4*pi)
    r=.1;d=r-rs-rd
    # For any source-detector pair s >= d, kappa^4 exp(-kappa*d)/d
    # has maximum at 4/d. Also maximize actual spherical prediction at LO.
    ub=abs(pref(a))*2*const*(4/d)**4*exp(-4)/d
    from scipy.optimize import minimize_scalar
    q=minimize_scalar(lambda k:-abs(terms(r,1/k,const*k*k,a)[2]),
                      bounds=(.00001,500.),method='bounded')
    print('small mixing optimum kappa, wavelength cm, trace nHz, all f ceiling nHz, legacy 18 pHz/ceiling',
          *['%.8g'%z for z in [q.x,100/q.x,-q.fun,ub,.018/ub]])
    assert -q.fun<ub
    # Even moving the detector to a very near surface cannot exceed the density ceiling.
    density=ns/(4*pi*rs**3/3)
    bound=abs(pref(a))*alpha*4*pi*density/ns
    print('effective source number/m3 %.8g; fixed any geometry with same density trace ceiling %.8g nHz'%(density,bound))
    print('example axial field mismatch, Xe131 leakage, Earth rotation differential allowance',
          '%.7g %.7g %.7g'%(abs(.03/(w[1]*gamma[1]*1e15*2e-7*1.0746175e-26*ns/.1**3)),
                             250*w[2],.03/11605.761))
    print('solar linear combination example %.7g, ratio to quoted cap %.7g'%(.91**2*1e-10,.91**2*1e-10/7e-13))
if __name__=='__main__':output()
