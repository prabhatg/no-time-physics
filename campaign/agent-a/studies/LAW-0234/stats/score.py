import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky
from scipy.optimize import nnls
from scipy.special import ndtri, ndtr, logsumexp, roots_legendre
from z3 import Reals, SolverFor, unsat, sat

def show(label,*vals):
    print(label,' '.join('%.9g'%v for v in vals))

p=.0086543123993
c=p/(1-2*p)
v0=1.003
x0=c*(v0**3-1)
ratio=x0/(v0**2*(x0+3*v0*(v0-1)))
def model(n):
    # Solve leaf ratios by Newton iteration in u=y_L, at specified v=y_R.
    v=1+np.geomspace(.01,3,n)
    u=np.ones_like(v)
    for _ in range(20):
        x=c*(u**3+v**3-2)
        val=(u*u-ratio*v*v)*x+3*(u**3*(u-1)-ratio*v**3*(v-1))
        grad=2*u*x+(u*u-ratio*v*v)*3*c*u*u+3*u*u*(4*u-3)
        u-=val/grad
    assert np.max(abs(val))<1e-12
    x=c*(u**3+v**3-2)
    y=np.array([u,v])
    a=x+3*y*(y-1)
    b=3*c*y*y/(6*y-3+2*a/y)
    g=4*np.sum(a*b,axis=0)/(x*(1+b.sum(axis=0)))
    w=1+(x*g-4*a[0])/(u*(6*u-3+2*a[0]/u))
    C=2+(2-g)/w
    load=(a*y*y).sum(axis=0)
    assert np.all(np.diff(load)>0) and load[-1]<803
    t=np.log(load)/4-np.log(u)
    s=t-CubicSpline(np.log(load),t)(np.log(10.3656))
    assert np.all(np.diff(s)>0) and s[0]<-.5 and s[-1]>.5
    return CubicSpline(s,C),CubicSpline(s,np.log(x/3/u**2)),CubicSpline(s,load)

tags=np.arange(-3,4)/10
def signal(model,b):
    s=tags+b
    C,h,_=model
    return np.r_[C(s),4-10*np.diff(h(s))]
src=model(2001)
fine=model(4001)
target=signal(fine,0)
C,h,L=fine
ss=np.linspace(-.5,.5,1001)
assert np.max(abs(C(ss)+h(ss,1)-4))<1e-7
show('log tracer',*tags)
show('E/p extremes over prior',L(-.5),L(.5))
show('C optical',*target[:7])
show('C intervals',*target[7:])
# Correlations from differencing to remove expansion normalization
D=np.diff(np.eye(7),axis=0)*10
sh,st,so=.028,.006,.085
cross=-.15*sh*so*D
V=np.block([[so**2*np.eye(7),cross.T],[cross,(sh**2+16*st**2)*D@D.T]])
F=np.linalg.inv(V)
ones=np.ones(13)
Z=np.outer(ones,ones)
d=np.r_[C(tags,1),-10*np.diff(h(tags,1))]
assert np.max(abs(d-(signal(fine,.00001)-signal(fine,-.00001))/.00002))<1.e-8
A=np.stack([target,d],axis=1)
show('Fisher A,shift per complete block',*(A.T@F@A).ravel())
show('With free offset',*(A.T@(F-np.outer(F@ones,F@ones)/(ones@F@ones))@A).ravel())
show('Shape calibration condition',np.linalg.cond(A.T@F@A))

# For any c ≤ 1 and w ≥ 0, w' c ≤ w' 1. Optimize over all such directions.
# KKT gives V w ≥ t − 1, w' (V w−t+1)=0, so the closest null is t−V w.
def score(cov,truth=target):
    R=cholesky(cov,lower=False)
    a=truth-ones
    w=nnls(R,np.linalg.solve(R.T,a))[0]
    null=truth-cov@w
    assert max(null)<1+1e-8 and abs(w@(null-ones))<1e-8 and min(w)>=0
    return w@a, w/w.sum(), null
J,w,null=score(V)
show('matched nonnegative weights',*w)
show('closest augmented null',*null)
show('joint J',J)
show('optics only J',sum(np.maximum(0,target[:7]-1)**2)/so**2)
goal=3+ndtri(.9)
def exposure(floor):
    def z(n):return np.sqrt(score(V/n+floor**2*Z)[0])
    # No number of blocks distinguishes an offset that exactly enters the null.
    cap=(max(target)-1)/floor if floor else np.inf
    if cap<=goal:return -1,cap,ndtr(cap-3)
    k=1
    while z(4*k)<goal:k+=1
    assert k==1 or z(4*(k-1))<goal
    return 5*k,z(4*k),ndtr(z(4*k)-3)
def evidence(src,n,floor):
    cov=V/4+floor**2*Z
    W=np.linalg.inv(cov)
    b,w=roots_legendre(n)
    err=target-np.array([signal(src,.2*q) for q in b])
    logz=logsumexp(-.5*((err@W)*err).sum(axis=1),b=w/2)
    dark=-.5*target@W@target
    ceiling=-.5*score(cov)[0]
    return np.array([logz,logz-dark,logz-ceiling])/np.log(10)
for floor in [0.,.03,.1]:
    show('systematic, attempts (-1 if impossible), z or upper, power or upper',floor,*exposure(floor))
    a=evidence(src,100,floor)
    b=evidence(fine,200,floor)
    assert max(abs(a-b))<.001
    show('log10 leaf relative to saturated, BF vs dark, log10 BF lower bound vs ceiling',*b)
# Arbitrary common offset also shifts the integrated slope and the optical estimates.
s=np.linspace(-.30,.30,1001)
for offset in [.15,.30,.50,.70,1.0]:
    u=C(s)-offset
    e=np.exp(h(s)+s*offset-h(0.))
    pr=e*(1-u)/3
    rad=.01*np.exp(4*s)
    drho=e*(4-u)-4*rad
    dp=(e*((4-u)*(1-u)-C(s,1))-4*rad)/3
    show('offset, min remaining density and pressure, sound^2 range',offset,min(e-rad),min(pr-rad/3),min(dp/drho),max(dp/drho))
    if min(drho)>0 and min(pr-rad/3)>0 and min(e-rad)>0 and min(dp/drho)>0 and max(dp/drho)<1:
        assert max(abs(4-10*np.diff(h(tags)+offset*tags)+offset-target[7:]))<1e-10
        break
else:raise AssertionError("no stable offset on grid")
# Exact constraints and a negative-pressure alternative
e,P,R,q=Reals('e P R q')
for claim,cond,expected in [('thermal ceiling',P>=0,unsat),('negative pressure',P<0,sat)]:
    S=SolverFor('QF_NRA')
    S.add(e>0,R>0,e+P>0,cond,q*(e+R)==e-3*P,q>1)
    answer=S.check()
    print(claim,answer)
    assert answer==expected
