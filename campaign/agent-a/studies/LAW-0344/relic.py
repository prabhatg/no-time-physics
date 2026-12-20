"""Conformal massive scalar, C^1 transition, H-normalized oscillator."""
from flint import arb,acb,ctx
from math import sqrt, pi, exp, fsum
from numpy.polynomial.legendre import leggauss
from scipy.special import hankel1
ctx.prec=192
def fmt(*v):return ' '.join('%.10g'%x for x in v)
MP=arb('2.435e18')
limit=MP*arb.pi()*(arb('.036')*arb('2.10e-9')/2).sqrt()
print('H ceiling GeV',limit.str(14))
assert limit>arb('4.834e10')
def out(p,m):
    u=arb(float(m))
    b=arb(float(p))**2/(2*u)
    n=acb(-.5,-b)
    v=-n/2
    z=acb(0,u)
    pre=(2*u)**(-arb(1)/4)*(-arb.pi()*b/4).exp()*acb(2)**(n/2)*(-z/2).exp()
    g=pre*z.hypgeom_u(v,.5)
    dg=-z*g-2*z*pre*v*z.hypgeom_u(v+1,1.5)
    assert g.rad()<1e-18 and dg.rad()<1e-18,(p,m,g,dg)
    return complex(g),complex(dg)
def occ(p,m):
    nu=sqrt(.25-m*m)
    f=sqrt(pi)/2*hankel1(nu,p)
    df=-f*(nu+.5)+p*sqrt(pi)/2*hankel1(nu+1,p)
    g,dg=out(p,m)
    for a,b in [(f,df),(g,dg)]:
        assert abs((a*b.conjugate()).imag-.5)<1e-9
    return abs(g*df-dg*f)**2
def calc(m,n):
    nodes,weights=leggauss(n)
    iv=[0,.1,.5,1.,2.,4.,6.]
    z=[]
    for l,r in zip(iv,iv[1:]):
        for t,w in zip(nodes,weights):
            x=(t+1)/2
            p=l+(r-l)*x*x
            dn=w*(r-l)*x*p*p*occ(p,m)
            z.append((dn,sqrt(p*p+m*m)*dn))
    return [fsum(a) for a in zip(*z)]
for m in [.1,.3]:
    x,y=calc(m,20)
    n,e=calc(m,40)
    B=9*m**4/(5*6**5)
    print('mu, core20 core40 tail/core, projected-energy core',fmt(m,x,n,B/n,e))
    print('p=6 occupation versus tail bound',fmt(occ(6.,m),9*m**4/6**8))
    g=106.75
    C=n/(2*pi*pi)
    RR=[]
    for mass in (966.7,4.834e9):
        H=mass/m
        temp=(90/(pi*pi*g))**.25*sqrt(float(MP)*H)
        entropy=2*pi*pi*g/45*temp**3
        ratio=mass*C*H**3/entropy/8.17e-11
        RR.append(ratio)
        print('mass H T Y ratio projected_fraction',fmt(mass,H,temp,C*H**3/entropy,ratio,e*H**2/(6*pi*pi*float(MP)**2)))
    target=966.7*(5.4/RR[0])**.4
    print('required mass and H and k',fmt(target,target/m,sqrt(6)*1.973269804e-16/target))
    print('core consistency and tail gates',abs(n-x)/n<.01,B/n<.05)
