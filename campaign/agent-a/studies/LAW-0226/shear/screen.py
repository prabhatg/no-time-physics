from flint import arb as A,acb as C,ctx
from scipy.integrate import quad
from scipy.optimize import brentq

import math
ctx.prec=176
B=8*A(2).log()/3
target=A('.44392331348')*B
def show(*args):print(*(x.str(11) if isinstance(x,A) else x for x in args))
# Spectral density at zero and above the massive threshold.
def active(u):
    return (2*u**5+21*u**3*(5-2*u**2)+3*(15*u-10*u**3+u**5))/30
full=(2+22.5*3+12*6)/30
light=(1.5*3+9*6)/30
assert abs(full-light-active(1))<1e-14
def density(s,mass):
    if not mass:return full
    if s<=.004:return light
    return light+active(math.sqrt(1-.004/s))
def numerical(L,tag,mass,q=0):
    def fn(s):
        damp=(L/(s+L))**2 if tag=='rational' else math.exp(-s/L)
        f=12*q*q/((s+q)*(s+4*q)) if q else 1
        return density(s,mass)*damp*f
    def between(a,b):
        x,e=quad(fn,a,b,epsabs=3e-13,epsrel=3e-13)
        assert e<2e-11
        return x
    return between(0,.004)+between(.004,math.inf)
def exact(L,mass,q=0):
    # Rational compact variables s=Lx/(1-x) and s=.004/(1-x²).
    z=A('.004')
    def angular(x,analytic):
        if mass:
            D=1-x*x
            F=L**2*2*z*x*active(x)/(L*D+z)**2
            top=z
        else:
            D=1-x
            F=L
            top=L*x
        if q:F=F*12*q*q*D**2/((top+q*D)*(top+4*q*D))
        return C(F)
    val=C.integral(angular,0,1,rel_tol=1e-22,abs_tol=1e-24)
    assert val.is_finite() and val.imag.contains(0) and val.real.rad()<A('1e-17')
    if mass:return val.real+exact(L,False,q)*117/283
    return val.real*283/60
# C0=283/60 overall, C_light=117/60.
for mass in (False,True):
    for tag in ('rational','exponential'):
        root=brentq(lambda l:numerical(l,tag,mass,.25)-float(target),.001,2,xtol=1e-14)
        b=float(B)-numerical(root,tag,mass)
        p3=numerical(root,tag,mass,1/16)/float(B)
        atten=(root/(1+root))**2 if tag=='rational' else math.exp(-1/root)
        print('numeric','gapped subset' if mass else 'massless',tag,'L,b,p3,attenuation@1',*[f'{x:.10g}' for x in (root,b,p3,atten)])
        assert b>0 and p3>.051
        if tag=='rational':
            lo=A(str(root))-A('1e-11')
            hi=A(str(root))+A('1e-11')
            assert exact(lo,mass,A(1)/4)<target<exact(hi,mass,A(1)/4)
            v=B-exact(lo,mass).union(exact(hi,mass))
            y=exact(lo,mass,A(1)/16).union(exact(hi,mass,A(1)/16))/B
            assert v>0 and y>A('.051')
            assert abs(v-A(str(b)))<A('1e-8') and abs(y-A(str(p3)))<A('1e-8')
            show('bracket, high-Q stiffness, p3',lo.union(hi),v,y)
        if mass:
            speed=math.sqrt(1-.004)
            R=8*(6*speed-2*speed**3)
            H=21*speed**3*(5-2*speed**2)
            print('charged matter R,H,screened H',*[f'{x:.10g}' for x in (R,H,H*atten)])
t=A('.001')
show('inverse alpha, charged Dirac only',8*(-t).ei()/(-3*A.pi()))
m=math.sqrt(.001)*8
f=lambda x:x*x*math.log1p(math.exp(-math.hypot(x,m)))
P,err=quad(f,0,math.inf,epsabs=1e-12,epsrel=1e-12)
P2=quad(f,0,60,epsabs=1e-12,epsrel=1e-12)[0]
assert abs(P-P2)<1e-11 and err<1e-11
print('charged Dirac pressure / photon pressure at T=1/8',f'{21*90*P/math.pi**4:.10g}')
