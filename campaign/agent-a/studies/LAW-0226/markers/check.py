from flint import arb as A,ctx
import sympy as s
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
ctx.prec=190
def show(*xs):print(*(f'{float(x):.8g}' if isinstance(x,A) else x for x in xs))
def f(b):return (1-b)**2*(1+2*b)/(1+b)**2
def q(b):return b/(1-b*b).sqrt()
def invert(p):
    if p<=0:return None
    if p>=1:return A(0)
    # Rational bisection with Arb comparisons. If equality, bracket to adjacent cells.
    l=A(0);r=A(1)
    for j in range(105):
        x=(l+r)/2
        if f(x)<p:r=x
        elif f(x)>p:l=x
        else:
            e=A('1e-36')
            assert f(x-e)>p and f(x+e)<p
            return q((x-e).union(x+e))
    return q(l.union(r))
def angle(y):
    if y>=1:return A.pi()
    if y<=0:return A(0)
    return 2*y.asin()
def independent(x):
    # Original transverse picture: t is marginal transverse coordinate.
    def g(t):
        y=t*t/(t*t+x*x)
        return 16/(3*np.pi)*(1-t*t)**1.5*(3*y*y-2*y**3)
    return quad(g,0,1,epsabs=1e-13,epsrel=1e-13)[0]
def score():
    print('D/S angle/pi f q I_q_per_expected_A log10_lambda chord_error angle_error pass_chord pass_angle')
    for m in [1,2,4]:
        for j in [0,1,2,3,4,6]:
            theta=A.pi()*j/6
            x=A(m)/2* (theta/2).sin() if j else A(0)
            b=x/(1+x*x).sqrt()
            p=f(b)
            assert abs(independent(float(x))-float(p))<1e-11
            if j:
                assert abs(invert(p)-x)<A('1e-27')
                derivative=2*(b-1)*(b*b+4*b+1)/(b+1)**3/(1+x*x).sqrt()**3
                I=derivative**2/(p*(1-p))
            else:I='boundary'
            for n in [6,9,12]:
                e=(A(200).log()/10**n).sqrt()
                rho=A(3).sqrt()*e
                z=(1+rho)/(1-rho)
                L=(1+(A(m)/2)**2)
                rlo=(L/z.sqrt()-1).sqrt()
                rhi=(L*z.sqrt()-1).sqrt()
                lo=invert(p+e);hi=invert(p-e)
                upper=angle(hi/rlo) if hi is not None else A.pi()
                err=max(theta-angle(lo/rhi),upper-theta)
                ok=hi is not None and j!=0
                rel=max(1-lo/x/z.sqrt().sqrt(),hi/x*z.sqrt().sqrt()-1) if ok else 'undefined'
                show(m,str(j)+'/6',p,x,I,n,rel,err,ok and rel<A('.01'),err<A('.01'))
def algebra():
    b,y=s.symbols('b y',positive=True)
    cap=lambda r:(r-b*y)**2*(2*r+b*y)/4
    mid=s.Rational(1,2)
    z=64*(s.integrate(cap(y),(y,0,mid))+s.integrate(cap(1-y),(y,mid,1/(1+b))))
    assert s.cancel(z-f(b))==0
    print('intersection',s.factor(z),'slope',s.factor(z.diff(b)))
    h,H,k=s.symbols('h H k',positive=True)
    d=h+H-k*h*H
    J=s.integrate(y*(1-y*(1-k*H)/d),(y,0,h))+s.integrate(y*(1-y*(1-k*h)/d),(y,0,H))
    F=s.cancel(6*J/(h+H)**2)
    p=h/(h+H)
    D=4*h*H/(d*(h+H))
    assert s.cancel(D-4*p*(1-p)-2*(F-1))==0
    assert s.cancel(2*F-1-D-(1-2*p)**2)==0
    print('H/h squared_diameter symmetric_rule')
    for j in [1,2,3,5]:
        w={h:1,H:j,k:s.Rational(2,5)}
        print(j,D.subs(w),2*F.subs(w)-1)
    # Bent path h:H=1:2, v increments 2:1, durations equal
    # total T^2=18, sum^2=16
    w={h:1,H:2,k:s.Rational(2,5)}
    print('bent true D², inferred D²',18*D.subs(w),16*(2*F.subs(w)*(s.Rational(18,16))**2-1))
if __name__=="__main__":algebra()
if __name__=="__main__":score()
