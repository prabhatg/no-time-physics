"""Independent split, covariance, spectrum and measured Holometer checks."""
from fractions import Fraction
from math import cos, sin, log, pi, sqrt, exp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import spence, sici

def response(x):
    if x==0: return 1+0j
    si,ci=sici(x)
    return (si-1j*(np.euler_gamma+log(x)-ci))/x

def split(x,p):
    return response(x)-p*response(x*p)-(1-p)*np.exp(-1j*x*p)*response(x*(1-p))

def weight(p,u):
    return -log(p) if u<p else log((u-p)/(u*(1-p)))

def integral(p,f):
    # Quadratic endpoint substitution moves the logarithmic singularity off the rule.
    return sum(quad(lambda s:2*dx*s*f(offset+dx*s*s),0,1,epsabs=1e-11,epsrel=1e-11,
                    limit=200)[0] for offset,dx in ((0,p),(p,1-p)))

def variance(p):
    return p*(log(p)**2+2*spence(p))

def discrete():
    def marks(n):
        h=[Fraction(0)]
        for j in range(1,n+1): h.append(h[-1]+Fraction(1,j))
        w=[h[n]-h[i] for i in range(n)]
        assert sum(w)==n and sum(z*z for z in w)==2*n-h[n]
        return w
    for n in range(2,35):
        w=marks(n)
        for m in range(1,n):
            d=[a-b for a,b in zip(w,marks(m)+marks(n-m))]
            assert sum(d)==0 and min(d[:m])>0 and max(d[m:])<0
    # One deterministic axis realization per layer. Verify the trace realization.
    n,m=17,6
    d=np.array([float(a-b) for a,b in zip(marks(n),marks(m)+marks(n-m))])
    u=np.arange(1.,n+1)
    axes=np.array([np.cos(u),np.sin(u),np.cos(u*u)])
    axes/=np.linalg.norm(axes,axis=0)
    signed=d*np.where(u%3,-1,1)
    assert abs(((axes**2)@signed).sum()-signed.sum())<1.e-12
    print("561 exact discrete splits and normalized trace control passed")

def angular():
    # Isotropic average by cubature independent of the moment formulas.
    z,w=np.polynomial.legendre.leggauss(4)
    S=np.zeros((4,4))
    for h,r in zip(z,w):
        for i in range(9):
            x,y=sqrt(1-h*h)*np.array([cos(i*2*pi/9),sin(i*2*pi/9)])
            v=np.array([x*x,y*y,h*h,1/3])
            S+=np.outer(v,v)*r/18
    target=np.full((4,4),1/9)
    target[:3,:3]=(1+2*np.eye(3))/15
    assert np.max(abs(S-target))<1e-14
    assert np.max(abs(S@[1,1,1,-3]))<1e-14 and np.linalg.matrix_rank(S)==3
    print("angular rank 3, difference 4/15, trace-null passed")

def formulas():
    optimum=brentq(lambda p:variance(p)/p+2*log(p)/(1-p),.05,.95,xtol=1e-14)
    print("p*, maximum, midpoint %.10f %.10f %.10f"%(optimum,variance(optimum),variance(.5)))
    for p in (.1,optimum,1/3,.5,.9):
        assert abs(integral(p,lambda u:weight(p,u)**2)-variance(p))<2e-10
        for x in (0.,.1,1.,2*pi,12.,17.):
            a=integral(p,lambda u:weight(p,u)*cos(x*u))
            b=integral(p,lambda u:weight(p,u)*sin(x*u))
            assert abs(split(x,p)-complex(a,-b))<2e-10
    print("five splits, six frequencies and raw variance matched by quadrature")

def weak_control():
    # At p=1/2 the centered indicator and its shifts are independent binary digits.
    for n in range(1,15):
        digits=np.arange(2**(n+1),dtype=int)
        vals=np.array([1-2*((digits>>j)&1) for j in range(n+1)])
        v=vals[:n].sum(axis=0)/sqrt(n)
        shifted=vals[1:].sum(axis=0)/sqrt(n)
        assert abs(v.var()-1)<1e-13 and abs(np.mean((v-shifted)**2)-2/n)<1e-13
    print("dyadic near-invariant sequence tested n=1..14")

if __name__=='__main__':
    discrete()
    angular()
    formulas()
    weak_control()
"""Independent linear likelihood using logarithmic quadrature and tridiagonal whitening."""
import numpy as np
from math import cos,sin,sqrt,pi,exp
from scipy.integrate import quad
from scipy.special import ndtri,ndtr
from scipy.optimize import brentq

def logarithmic_power(x):
    # QUADPACK specialized quadrature for log weighting, no special-function response.
    def integral_real(f):
        val,err=quad(lambda u:f(x*u),0,1,weight='alg-loga',wvar=(0,0),epsabs=1e-12,epsrel=1e-12)
        assert err<2e-12
        return -val
    return integral_real(cos)**2+integral_real(sin)**2

def scores(path='holo.csv'):
    f,_,_,y,im,v=np.loadtxt(path,delimiter=',').T
    assert f.size==2413
    L=39.06
    T=2*L/299792458
    x=2*pi*f*1e6*T
    a=(8/15)*5.391247e-44*L*L*np.array([logarithmic_power(u) for u in x])
    # Standardize and whiten by the exact bidiagonal Cholesky of the retained covariance.
    B=np.column_stack([a,y,im,np.ones_like(y)*1.e-41])/np.sqrt(v[:,None])
    diag=1.
    for k,dist in enumerate(np.diff(f),start=1):
        off=(.0287 if dist<1.5*.00381476 else 0.)/diag
        diag=sqrt(1-off**2)
        B[k]=(B[k]-off*B[k-1])/diag
    a,y,im,one=B.T
    print('Holometer check: null chi-squared %.8f'%np.dot(y,y))
    for label,data,template in [('base',y,a),('imag',im,a),('profile',y,a-one*(one@a)/(one@one))]:
        err=1/np.linalg.norm(template)
        fit=(data@template)*err**2
        critical=ndtri(.95)
        def sd(u):return sqrt(err**2+.01*u*u)
        def lr(u):return err/sd(u)*exp(.5*((fit/err)**2-((fit-u)/sd(u))**2))
        ceiling=brentq(lambda u:u-fit-critical*sd(u),-20,20)
        p0=ndtr((1-critical*err)/sd(1.))
        p1=ndtr((1-critical*sd(1.))/err)
        print(label,'fit SD U95 LR1 BF-uniform power-detect power-exclude',
              *('%.9g'%z for z in (fit,err,ceiling,lr(1.),quad(lr,0,1)[0],p0,p1)))
if __name__=='__main__':
    scores()
