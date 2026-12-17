"""Passive broadened phonon detection. Energies in eV and temperatures in kelvin."""
import math
from math import sqrt, pi, atan2, expm1, log, log1p, exp
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
import z3
from flint import arb,ctx
def show(label,*v):print(label,*['%.10g'%a for a in v])
def test(label,*conds,expect=z3.unsat):
    q=z3.SolverFor('QF_NRA')
    q.add(*conds)
    result=q.check()
    print(label,result)
    assert result==expect
b,e,d,x,y,g,h,a,w,u,v=z3.Reals('b e d x y g h a w u v')
test('passive',b>0,e>0,4*b*e>(b+e)**2+4*d*d)
test('best single tone load',x>0,b>0,y>0,x*x==b*b+4*d*d,
     x*((y+b)**2+4*d*d)<y*((x+b)**2+4*d*d))
test('flat band ambiguity',x>0,y>0,g>0,h>0,x!=y,x+g==y+h,expect=z3.sat)
test('matched sideband',a>0,w>0,x!=y,a*(x+g)==a*(y+h),w*g==w*h)
test('spectral nuisance',x>y,y>0,u>=0,v>=0,a>0,w>0,
     a*(x+g+u)==a*(y+h+v),w*g==w*h,expect=z3.sat)
test('slope determinant',u>0,v>0,g!=h,(u+v)*(u*g*g+v*h*h)<=(u*g+v*h)**2)
test('fixed dark signal ratio',a>0,w>0,x>g,a*x>a*g,w*x<w*g)

hbar=6.582119569e-16
year=31557600.
k=8.617333262e-5
m=.020
W=m*1.e-6/2
m0=m+1.5*W
Sb=2*pi*hbar*4.67e12
detune=m0-Sb
parent=.0050760736731
eta=.90
modes=year*W/(2*pi*hbar)
show('year modes Sb_eV detune_eV',modes,Sb,detune)
def occ(E,T):return 1/expm1(E/(k*T))
def parameters(rate):
    b=2*hbar*rate*1e12
    s=parent*hbar/(year*b)
    return b,s
def profile(x,b,e,d):
    return 4*b*e/((b+e)**2+4*(x*W+d)**2)
def count(b,e,d):
    a=atan2(2*W*(b+e),(b+e)**2+4*d*d-W*W)
    sol=eta*parent*(e/(b+e))*a/pi
    direct=quad(lambda x:profile(x,b,e,d),-.5,.5,epsabs=1e-18,epsrel=1e-11)[0]
    num=modes*eta*direct*parent*hbar/(year*b)
    assert abs(sol/num-1)<1e-6
    return sol
for width in [.16,.06]:
    b,s=parameters(width)
    show('dephasing b_eV intrinsicQ s',width,b,m0/b,s)
    for d in [0,detune]:
        x=sqrt(1+4*(d/b)**2)
        opt=minimize_scalar(lambda logratio:-count(b,b*exp(logratio),d),
                     bounds=(-12,12),method='bounded',options={'xatol':1.e-11})
        assert abs(exp(opt.x)/x-1)<1.e-5
        for r in [.01,1,100,exp(opt.x)]:
            S=count(b,r*b,d)
            show('d_eV e/b retained signal exposure95',d,r,S,-log(.05)/S)

# One narrow band and a contiguous equal-width reference band. Geometric
# statistics per independently resolved output mode (large-duration limit).
def stats(npoints,b,s,T,d=0):
    x,w=np.polynomial.legendre.leggauss(npoints)
    x=x/2
    w=w/2
    n0=occ(m0,T)
    def panel(x,on):
        E=m0+x*W
        n=1/np.expm1(E/(k*T))
        g=(E/m0)*n/n0*(1+n)/(1+n0)
        z=eta*profile(x,b,b,d)
        mu=z*(n+on*s)
        j=z/((n+on*s)*(1+mu))
        return z,n,g,mu,j
    z,n,g,mu,j=panel(x,1)
    z2,n2,g2,mu2,j2=panel(x+1,0)
    mean=lambda y:modes*(w@y)
    S=mean(z*s)
    D=mean(z*n)
    H=mean(((1+mu)*np.log1p(mu)-mu*np.log(mu))/log(2))
    H2=mean(((1+mu2)*np.log1p(mu2)-mu2*np.log(mu2))/log(2))
    coef=(w@(j*g))/(w@(j*g*g))
    known=s*s*mean(j)
    one=s*s*mean(j*(1-coef*g)**2)
    two=known-s*s*mean(j*g)**2/(mean(j*g*g)+mean(j2*g2*g2))
    # Independently check against weighted residuals
    cm=mean(j*g)/(mean(j*g*g)+mean(j2*g2*g2))
    compare=s*s*(mean(j*(1-cm*g)**2)+mean(j2*(cm*g2)**2))
    assert abs(two/compare-1)<1e-8
    assert 0<one<=two<=known<=S*(1+1e-10)
    # Click/no click. Assign every on-band click to signal, also under null.
    null=-expm1(-mean(np.log1p(z*n)))
    power=-expm1(-mean(np.log1p(mu)))
    return np.array([S,D,H,H2,known,one,two,null,power])
b,s=parameters(.16)
for frac in [1.,.01,.00001]:
    a=frac*s
    Teq=m0/(k*log1p(1/a))
    show('fraction s Teq',frac,a,Teq)
    for T in [2.,4.,7.]:
        res=stats(96,b,a,T)
        assert np.allclose(stats(32,b,a,T),res,rtol=1e-6,atol=0)
        S,D,H,H2,known,one,two,null,power=res
        formal=year/hbar*eta*b/2*occ(m0,T)
        show('T S D_band D_openMarkov counts95',T,S,D,formal,-log(.05)/S)
        show('tag_bits ref_bits reset4K_J false power',H,H2,(H+H2)*4*1.380649e-23*log(2),null,power)
        show('FI_kn Planck_one Planck_two exposure_for_FI1',known,one,two,1/two)
# Rounded nominal decisions checked independently with interval arithmetic
ctx.prec=200
b0=2*arb('6.582119569e-16')*arb('.16')*10**12
p=arb('.0050760736731')*arb('.9')/arb.pi()*(arb('1e-8')/(2*b0)).atan()
assert arb('3e-8')<p<arb('4e-8')
E0=arb('.020000015')
k0=arb('8.617333262e-5')
ss=arb('.0050760736731')*arb('6.582119569e-16')/(31557600*b0)
assert arb('4.73')<E0/(k0*(1+1/ss).log())<arb('4.74')
assert ((E0/(k0*4)).exp()-1)*ss>1
print('Arb matched signal in (3,4)e-8 and equality temperature in (4.73,4.74) K')
