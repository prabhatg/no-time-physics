"""Constant null stress in Rosen coordinates. Supplied dynamics, not an inference."""
from math import sin,cos,tan,sqrt
from flint import arb as A,ctx
from scipy.integrate import quad,solve_ivp
import numpy as np
ctx.prec=180
rng=np.random.default_rng(305500)
def exact(z2):
    z=z2.sqrt()
    vol=3*(1-z/z.tan())/z2 if z2!=0 else A(1)
    return z.cos(),vol
def audit(t):
    if t==0:return 1.,1.
    z=sqrt(t)
    L=tan(z)/z
    def f(u):
        j=tan(z*u)/z
        return 6*cos(z*u)**2*j*(L-j)/L
    v=quad(f,0,1,epsabs=1e-12)[0]
    a=solve_ivp(lambda u,y:[y[1],-t*y[0]],(0,1),[1.,0.],rtol=1e-12,atol=1e-14).y[0,-1]
    return a,v
def line(*args):print(*['%.10g'%v if isinstance(v,(float,np.floating)) else v for v in args])
def score(key,t):
    a,v=exact(t)
    line('cert',key,t.str(10),a.str(11),v.str(11),v.sqrt().sqrt().str(11))
    y=float(t);a0=float(a);v0=float(v)
    an,vn=audit(y)
    assert abs(an-a0)<1e-9 and abs(vn-v0)<1e-9
    line('residual',key,an-a0,vn-v0,a0-(1-y/2+y*y/24),v0-(1+y/15+2*y*y/315))
    counts=rng.poisson([1e6*v0,1e6*a0**2],size=(512,2))
    half=rng.binomial(counts,.5)
    for i,(x,w) in enumerate(zip(counts,half)):line('raw',key,i,*x,*w)
    p=(counts/1e6)**[.25,.5];q=(half/1e6)**[.25,.5]
    h=np.column_stack([p,q,q/p,(2*half/1e6)**[.25,.5]])
    line('mean',key,*h.mean(0))
    line('SE',key,*(h.std(0,ddof=1)/sqrt(len(h))))
for key,s,e,g in [('flat',0,0,1),('cal',1,0,1),('reverse',-1,0,1),('double',2,0,1),('em',0,1,1),('alt_em',0,1,.5),('mix',1,1,1),('alt_mix',1,1,.5)]:
    score(key,(A(s)**2+A(g)*e*e)/25)
for k in [1,2,4,8,16]:
    D=2-A(3)/(2*k)
    t=(2-D)*2/75
    assert (t-A(1)/(25*k)).contains(0)
    # For exact k, separately enclose the screen difference at the two locations.
    gap=exact(A(1)/(25*k))[0]-exact(A(1)/25)[0]
    line('ports',k,D.str(11),t.str(11),gap.str(11))
    if k>1:score('port'+str(k),A(1)/(25*k))
