from math import pi,sqrt
import numpy as np
from numpy.polynomial import Polynomial as Poly
import sympy as sy
from flint import arb as R,ctx
from scipy.special import roots_legendre,erfcx
from scipy.optimize import brentq
import z3 as z
ctx.prec=175
y=sy.Symbol("y")
lag=sy.Poly(sy.assoc_laguerre(6,sy.Rational(1,2),y),y)
for j in range(7):
    moment=sy.simplify(sum(lag.nth(i)*sy.gamma(sy.Rational(3,2)+i+j) for i in range(7)))
    assert (moment==0)==(j<6)
print('Laguerre moments zero through 5, first nonzero at 6')
mn,mp,hc,L=939.56542194,938.27208943,197.32698046,140.
mu=mn*mp/(mn+mp)
s=2*L/sqrt(pi)
t=s/2
aa=-3.774/2+sqrt((100*20.39/pi-3.774**2)/12)
ga=brentq(lambda g:g*erfcx(g/s)-hc/aa,20,80)
B=ga**2/(2*mu)
Cinv=mu*hc/(2*pi*aa)-mu*L/pi**2
T=[.625,1.005,2.54]
roots=[2*mn*mp**2*E/(mn+mp)**2/t**2 for E in T]+[-(ga/t)**2]*2+[0]
assert max(roots)<1 and min(roots)>-1
lagp=Poly([float(lag.nth(i)) for i in range(7)])
poly=lagp*Poly.fromroots(roots)
# Arb enclosure including analytic roots rounded to 1e-10.
A=R('-3.774')/2+((R(2039)/R.pi()-R('3.774')**2)/12).sqrt()
S=280/R.pi().sqrt()
for eps in [-1,1]:
    gamma=R(ga)+R('1e-10')*eps
    assert (gamma*((gamma/S)**2).exp()*(gamma/S).erfc()-R('197.32698046')/A)*eps>0
rg=[R(v,'1e-10') for v in roots]
for i,E in enumerate(T):
    assert rg[i].contains(2*R('939.56542194')*R('938.27208943')**2*R(str(E))/(R('1877.83751137')*S/2)**2)
assert rg[3].contains(-(R(ga,'1e-10')/(S/2))**2)
coefs=[R(str(lag.nth(i))) for i in range(7)]
def polynomial(x):
    f=R(0)
    for c in coefs[::-1]:f=f*x+c
    for u in rg:f*=x-u
    return f
peak=0
for i in range(128*128):
    x=R(2*i+1)/256+R(0,R(1)/256)
    peak=max(peak,float(abs(polynomial(x)*(-3*x/4).exp()).upper()))
tail=sum(abs(c) for c in coefs)*128**6*129**6*R(-96).exp()
amp=.8/2**np.ceil(np.log2(peak))
assert peak*amp<=.8 and tail<1
# Independent Arb verification after amplitude selection.
for i in range(128*128):
    x=R(2*i+1)/256+R(0,R(1)/256)
    assert abs(polynomial(x)*(-3*x/4).exp()*R(str(amp)))<R('.8')
assert R(str(amp))*tail<R('.8')
print('positive W, perturbation amplitude',amp)
def calc(e,n):
    g,w=roots_legendre(n)
    p=(g+1)*6*s
    wt=6*s*w
    yy=(p/t)**2
    # W = base Gaussian times (1 + e R(y)), analytic derivatives
    base=np.exp(-yy/4)
    D=amp*e*np.exp(-.75*yy)
    r=poly(yy)*D
    rp=(poly.deriv()(yy)-.75*poly(yy))*D
    rpp=(poly.deriv(2)(yy)-1.5*poly.deriv()(yy)+.75**2*poly(yy))*D
    F=np.sqrt(base*(1+r))
    dlog=-1/8+.5*rp/(1+r)
    ddlog=.5*(rpp/(1+r)-(rp/(1+r))**2)
    gp=2*p/t**2
    f=F/(p*p+ga*ga)
    fp=dlog*gp-2*p/(p*p+ga*ga)
    fpp=ddlog*gp**2+dlog*2/t**2+2*(p*p-ga*ga)/(p*p+ga*ga)**2
    u=p*f
    norm=wt@(u*u)
    u/=sqrt(norm)
    v=-hc**2*(2*f*fp+p*f*(fp*fp+fpp))/sqrt(norm)
    def op(x):return (p*p/(2*mu)+B)*x+(p*F)*(wt@(p*F*x))/(2*pi*pi*Cinv)
    assert np.max(abs(op(u)))<1e-9
    vals=[(wt@(F**2)),norm,wt@(u*v),wt@(v*v)-(wt@(u*v))**2,wt@(op(v)**2),wt@(v*op(v)),wt@(op(v)*op(op(v)))]
    return np.array(vals)
print('B',format(B,'.9g'))
print('sign L N r2 m0 m2 m1 m3 m1_ratio sqrt(m2/m0)')
for e in [0,-1,1]:
    a,b=calc(e,1024),calc(e,2048)
    assert max(abs(a/b-1))<1.e-6
    if e==0:ref=b
    assert max(abs(b[:2]/ref[:2]-1))<1.e-9
    assert b[4]>=B**2*b[3]
    print(e,*('%.9g'%x for x in [*b,b[5]*mu/(2*hc**2*b[2]),sqrt(b[4]/b[3])]))
def test(name,*args,sat=False):
    solver=z.SolverFor("QF_NRA")
    solver.add(*args)
    o=solver.check()
    assert o==(z.sat if sat else z.unsat)
    if sat:
        md=solver.model()
        assert all(z.is_true(md.eval(c,model_completion=True)) for c in args)
    print(name,o)
x,b,a,u,v=z.Reals('x b a u v')
test('positive perturbed kernel',x>0,a*a<=z.Q(16,25),x*(1+a)<=0)
test('continuum gap',u>=0,v>=0,x>=b,a>=b,b>0,u*x*x+v*a*a<(u+v)*b*b)
test('different spectral weights',x>b,b>0,u>0,u*x*x!=u*b*b,sat=True)
test('subgap absorption',b>2,x>=b,x<z.Q(1,1000000))
