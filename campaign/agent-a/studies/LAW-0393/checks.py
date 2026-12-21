"""Transfer tests using the conservative two-object bound and finite detector."""
import numpy as np
from scipy.optimize import brentq
from math import acosh,cosh,sqrt,ceil,log
from joint import cap
def show(tag,*v):print(tag,*('%.8g'%x for x in v))
k=cap(0,0)*1.e-50
hb,m=6.582119569e-25,.938272
H=67.4*hb/3.0856775814913673e19
vel=sqrt(6*k/m**2/H)
sig=k/m**2/hb
show("Hubble speed at f=1, transfer needed for <.001, k at meV edge",vel,(vel/.001)**2,1.97327e-12**2*H*1.e-6/6)
show("one second rms, mean, count crossover",sig,1.5*sig,(.0017752*2**16/sig)**2)
show("four-nucleon independent eV per Hubble",9*k/m/H*1.e9)
show("relic k at .01 eV per Hubble",1.e-11*5.e-11*H/3)
for eta in [0,.5,.9,.99,1]:
    f=1-eta
    show("coherence,f,kmax, fractional speed (cold diagnostic)",eta,f,k/f if f else np.inf,vel/sqrt(f) if f else np.inf)
N=2.**np.arange(26,34,2)
errs=np.array([1.41454,.70704,.35590,.17752])*.01
show("replayed slope from rounded clock table, count x4 ratio",np.polyfit(np.log(N),np.log(errs),1)[0],errs[-2]/errs[-1])
for d in [.01,.001]:show("target, projected N median only",d,N[-1]*(errs[-1]/d)**2)
# Known means, complete matched two-station preparations.
def v2(c):return 4*(c-1)**2*((c-1)+(c+1)**2/(3*c))
c=brentq(lambda x:v2(x)-1e-4,1,1.1,xtol=1e-15)
for nodes in [10,20,40]:
    u,w=np.polynomial.legendre.leggauss(nodes)
    p=np.ones(1);e=np.array([c])
    for j in [2,3,4]:
        new=e[:,None]*c+np.sqrt((c*c-1)*(e[:,None]**2-1))*u
        e,p=np.c_[e,new].ravel(),np.c_[p*(1-1/e),p[:,None]/e[:,None]*w/2].ravel()
        assert abs(sum(p)-1)<1.e-11 and max(e)<cosh(4*acosh(c))
        y=2*(e-(1+j*(c-1)))
        if j==2:x=y.copy()
        else:x=np.repeat(x,nodes+1)
    a,b=p@(x*x),p@(y*y)
    cov=p@(-x*y)
    z=-x*y/a
    assert abs(cov+a)<1.e-12
    show("nodes, persistent Pearson, normalized product variance persistent/reset",nodes,cov/sqrt(a*b),p@(z*z)-1,b/a)
# Conservative finite-sample Hoeffding using support over all paths
def dev(i):
    mu=1+i*(c-1)
    return 2*max(mu-1,cosh(i*acosh(c))-mu)
bound=dev(2)*dev(4)/1.e-4
show("normalized product absolute cap, trials for .49 at 95 percent",bound,ceil(2*bound**2*log(40)/.49**2))
# Point-force integration, theta smooths both band endpoints.
from scipy.integrate import quad
from math import pi,cos,sin,exp
def band(R,force):
    def f(t):
        s=1.25-cos(t)
        x=R*sqrt(s)
        return 2*sin(t)**2/(3*pi*s)*exp(-x)*(1+x*force)
    return quad(f,0,pi,epsabs=1e-18)[0]
for r in [0,5.72457,10,20,40]:
    show("R, excess potential, excess force",r,band(r,0),band(r,1))
assert abs(band(0,0)-1/3)<1.e-12
