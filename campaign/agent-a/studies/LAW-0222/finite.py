from flint import arb as A, acb as C,ctx
from math import sqrt
import numpy as np
ctx.prec=180
pi=A.pi()
def show(*x): print(*[v.str(11) if isinstance(v,A) else v for v in x])
def V(s):return (4*pi/3)*((1+s/4).log()-s/(4+s))
# X is the age in the past patch. With diamond=True use the restricted top.
def calc(q,T,diamond=False,layer=False,tilt=False):
    Q=A(q)
    R=Q.sqrt()
    if T:
        d=A(T).exp()-1
        X=d/(1+d)
        cut=d**2/(1+d)
    else:X=A(1)
    # limited integral with rigorous exponential tail
    upper=A(96)/R
    if T and cut<upper: upper=cut
    eps=A('1e-36')/R
    # bound endpoints by 100, including polynomial; f(s)<=1.
    error=200*eps
    if not T or upper<cut-A('1e-42'):
        # x=qV(s); use |P(x)|e^-x<=100 exp(-x/2)
        # derivative of V wrt log(s) increases
        slope=2*pi*Q/3*(upper/(4+upper))**2
        assert slope>1
        error+=100*upper*(-Q*V(upper)/2).exp()/(slope-1)
    if tilt:
        assert not diamond and d>1 and upper<A('0.1')
    def fun(s,analytic):
        x=(d*d+s)/(d*d+2*d) if diamond else X
        y=x+s/2
        r=(d*d-(1+d)*s)/(d*d+2*d) if diamond else (x*x-s*(1-x)).sqrt(analytic=analytic)
        m=s*(1+s/4)
        f=y*r-m*((y+r).log(analytic=analytic)-m.log(analytic=analytic)/2)
        if tilt:
            g=d+2
            h=g*g-3
            mid=(d*g+3*s/2)/h
            rad=(mid**2-(d*d+3*s)/h).sqrt(analytic=analytic)
            # At each root the signed angular boundary gives r exactly.
            def piece(x,r):
                y=x+s/2
                return y*r-m*((y+r).log(analytic=analytic)-m.log(analytic=analytic)/2)
            lo,hi=mid-rad,mid+rad
            f=(piece(lo,(d-g*lo)/A(3).sqrt())+piece(hi,(g*hi-d)/A(3).sqrt()))/2
            f+=2*rad*(d-g*mid)/A(3).sqrt()
        v=(4*pi*Q/3)*((1+s/4).log(analytic=analytic)-s/(4+s))
        if Q>1e7:
            t=s/(4+s)
            if analytic and not abs(t)<1: return C("nan")
            v=(2*pi*Q/3)*t*t*t.hypgeom_2f1(1,2,3)
        return f*(-v).exp()*(1-9*v+8*v*v-4*v**3/3 if layer else 1)
    val=C.integral(fun,eps,upper-eps,rel_tol=1e-26,abs_tol=1e-32,eval_limit=70000)
    assert val.imag.contains(0)
    out=pi*Q*(val.real+A(0,error.upper()))
    assert out.is_finite()
    if layer:return 4*R/A(6).sqrt()*(out-1)
    return out
def f(y):return -(1-y).log()-y
def invert(r):
    # r=Elinks^2/Ecount. Return inverse y, monotone decreasing.
    if r>=9*pi:return 'flat-or-outside'
    assert r>0 and r<9*pi
    lo=A(0)
    hi=A(1)
    for i in range(70):
        mid=(lo+hi)/2
        test=9*pi*mid**2/(2*f(mid))
        if test>r:lo=mid
        elif test<r:hi=mid
        else:break
    return lo.union(hi)
def est(n,l,q):
    y=invert(l*l/n)
    if isinstance(y,str):return y,y
    return y, pi*(6*A(q)).sqrt()*y/l
if __name__=='__main__':
    for q in [100,10000,10**6,10**10,10**16]:
        for t in [1,3,6,10,0]:
            l=calc(q,t)
            b=calc(q,t,layer=True)
            r=pi*A(6*q).sqrt()/l
            show('q T(0=infinite), links, inverse row /2, local -B/6',q,t,l,r,-b/6)
            assert l>0 and r.rad()<1e-6 and b.rad()<1e-5
            if t in (1,3,6):
                y=(A(t)/2).tanh()**2
                n=q*(4*pi/3)*f(y)
                e=calc(q,t,diamond=True)
                y1,u=est(n,e,q)
                show('diamond y,n,links,inferred y,H^2',y,n,e,y1,u)
    for t in [1,3,6,10]:
        d=A(t).exp()-1
        show('continuum q independent T, comoving and tilted shift/2',t,((1+d)/d)**2,(d*d+4*d+1)/(d*d))
    for q in (10**6,10**10):
        for t in (1,3,6,10):
            b=calc(q,t,layer=True,tilt=True)
            l=calc(q,t,tilt=True)
            assert b.rad()<1e-5 and l.rad()<1e-5
            show('active tilt q,T,row,local',q,t,pi*A(6*q).sqrt()/l,-b/6)
    for h in (A(1)/2,A(1),A(2)):
        q=10**6
        l=calc(q,6)
        c=2*pi*(6*q*h**4).sqrt()/l
        show('H rho C C/(2H²) conformal delta',h,q*h**4,c,c/(2*h*h),c*(1-6*A(1)/6))
