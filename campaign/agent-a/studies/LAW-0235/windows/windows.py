"""Conditional response and parameter volume. No raw likelihoods."""
from math import sqrt, exp, pi, log, log10, expm1
from scipy.integrate import quad
from scipy.optimize import brentq
from z3 import Reals, SolverFor, unsat, sat

p=.0086543123993
r=1-2*p
a=2*(1+r)/(3*p)
g=(2+p)/(4-p)-1
hc=1.973269804e-7
rsE=.00887
rsS=2953.
AU=1.495978707e11
moon=3.844e8
d=52.
lab=38.6
sC=2.3e-5
obs=2.1e-5
sL=8e-12

def show(*args):
    print(*(f'{x:.8g}' if isinstance(x,float) else x for x in args))
def rv(m,rs,eta=1):
    return eta*(rs*(hc/m)**2)**(1/3)
def torque(m,n):
    L=hc*1e6/m
    def t(l):return (l/lab)**n*exp(-d*(1/l-1/lab))
    return (t(L)+r*t(L*sqrt(r)))/(1+r)
def short(m,n):
    return a*torque(m,n)*2
def screen(m,h,eta=1):
    fS=(AU/rv(m,rsS,eta))**h
    fE=(moon/rv(m,rsE,eta))**h
    # near-circular epicycle, fractional rate
    x=fE/3
    u=h*x/(1+x)
    diff=-u/(1+sqrt(1+u))
    dlog=h*h*x/((1+x)**2*2*sqrt(1+u))
    return fS,diff,dlog
def llr(m):
    L=hc/m
    u=moon/L
    v=u/sqrt(r)
    y=lambda x:(1+x)*exp(-x)
    w=lambda x:x*x*exp(-x)
    F=(y(u)+r*y(v))/(1+r)
    W=(w(u)+r*w(v))/(1+r)
    x=a*W/(1+a*F)
    if x>=1:return x,None
    return x,x/(1+sqrt(1-x))
def integral(fn,l,h):
    L,H=log(l),log(h)
    ans,e=quad(lambda x:exp(fn(exp(x))),L,H,epsabs=1e-12,epsrel=1e-11)
    assert e<1e-9
    return ans/(H-L)
def logs(m,h=1.5,eta=1,s=sL):
    fs,diff,_=screen(m,h,eta)
    w=g*fs
    return (2*obs*w-w*w)/(2*sC*sC)-.5*(diff/s)**2
def fscores(m,h=1.5,eta=1,s=sL):
    fs,diff,D=screen(m,h,eta)
    x=fs/sC
    y=-h*g*x
    z=D/s
    return x*x,x*y,y*y+z*z,z*z
def test(name,*args,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*args)
    y=s.check()
    print(name,y)
    assert y==want
show('gamma_0, strength, total force, Fisher gamma, unscreened log10 BF(E/linear) Cassini')
show(1+g,a,1+a,1/sC**2,(g*g-2*g*obs)/(2*sC*sC*log(10)))
show('lunar alpha Fisher at 380000 km, sigma 1.8e-11 as scale',1/(1.8e-11)**2)
show('LLR precession sensitivity at 380000 km, alpha fisher from older summary')
y=moon/3.8e8
show(y*y*exp(-y)/2,(y*y*exp(-y)/2/sL)**2)
show('held m, lambda metres, solar rv AU, Earth rv m, lunar x and fractional precession')
for m in [1.36e-32,3.17e-28,4.23e-15,.005,.015]:
    show(m,hc/m,rv(m,rsS)/AU,rv(m,rsE),*llr(m))
shorts={}
for n in (2,3,4):
    edge=brentq(lambda m:short(m,n)-2,.004,.04)
    show('n m_2sigma lambda_microns Fisher_alpha at edge and .01 eV',n,edge,hc*1e6/edge,4*torque(edge,n)**2,4*torque(.01,n)**2)
    for high in [.04,.4]:
        val=integral(lambda m:-.5*short(m,n)**2,.004,high)
        shorts[n,high]=val
        show('short upper, 2sigma volume, Zs/Ze',high,log(high/edge)/log(high/.004),val)
for m in [1.36e-32,3.17e-28,1.e-24]:
    show('screen m, solar dgamma, lunar residual, Fgg Fgr Frr conditional_R_after_gamma',m,g*screen(m,1.5)[0],screen(m,1.5)[1],*fscores(m))
show('h eta lunar_sigma upper m2sigma, 2sigma volume, Zlong/Ze, Ze/Zgraph equal windows')
for h,eta,s in [(1.5,1,sL),(2,1,sL),(1.5,.1,sL),(1.5,10,sL),(1.5,1,2*sL)]:
    edge=brentq(lambda x:-screen(exp(x),h,eta)[1]/s-2,log(1e-37),log(1e-24))
    assert abs(g*screen(exp(edge),h,eta)[0])<2*sC
    for high,shortcap in [(1e-27,.04),(1e-24,.4)]:
        value=integral(lambda m:logs(m,h,eta,s),1e-34,high)
        frac=max(0,min(1,(edge-log(1.e-34))/log(high/1e-34)))
        show(h,eta,s,high,exp(edge),frac,value,2/(value+shorts[3,shortcap]))
show('reference if long window given zero likelihood without renormalizing, Ze/Zgraph',2/shorts[3,.04])
show('reference if conditioned on short window alone, Ze/Zshort',1/shorts[3,.04])
show('T proxy GeV for h=.06 and .5 with constant g*=106.75, Lambda3 in GeV, H/temperature')
for m in [.005,.015,.04]:
    M=2.435e27
    temps=[sqrt(h*m*M/(pi*sqrt(106.75/90))) for h in [.06,.5]]
    show(m,*[x/1e9 for x in temps],(m*m*M*sqrt(p))**(1/3)/1e9,.06*m/temps[0])
x,y,z,f,l,q=Reals('x y z f l q')
test('Fisher determinant',x*x*(y*y+z*z)-(x*y)**2!=x*x*z*z)
test('Cassini alone null shift',x>0,y>0,l!=0,x*l+y*q==0,want=sat)
test('screening normalization trades mass',x>0,y>0,f>0,x!=y,x*x==f**3*y*y,want=sat)
test('positive double pole between extremes',l>0,x<y,(x+l*y)/(1+l)<=x)
test('stable epicycle has small new positive precession',x>0,x<1,y>0,y*y==1-x,2*(1-y)<x)
show('Relic illustration m=.015 eV, Tstar GeV, present cyclic f for massless mode omega=100H, Hz')
for h in [.06,.5]:
    H=h*.015
    T=sqrt(H*2.435e27/(pi*sqrt(106.75/90)))
    show(T/1e9,100*H/(2*pi*6.582119569e-16)*(2.35e-4/T)*(3.91/106.75)**(1/3))
