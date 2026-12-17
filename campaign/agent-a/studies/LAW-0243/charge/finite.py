"""Finite spacelike test. Units MeV and fm unless specified."""
from math import sqrt,pi
from scipy.special import roots_legendre
from numpy.polynomial import Polynomial as Poly
import numpy as np
from flint import arb as R,ctx
import mpmath as mp
import sympy as sy
ctx.prec=175
mp.mp.dps=60
mn,mpn,h,L=939.56542194,938.27208943,197.32698046,140.
s=2*L/sqrt(pi)
t=s/2
a=-3.774/2+sqrt((2039/pi-3.774**2)/12)
ga=float(mp.findroot(lambda g:g*mp.exp((g/s)**2)*mp.erfc(g/s)-h/a,50))
w=mn/(mn+mpn)
roots=[2*mn*mpn**2*i/(mn+mpn)**2/t**2 for i in (.625,1.005,2.54)]+[-(ga/t)**2]*2+[0]
lag=sy.Poly(sy.assoc_laguerre(6,sy.Rational(1,2),sy.Symbol('y')),sy.Symbol('y'))
poly=Poly([float(lag.nth(i)) for i in range(7)])*Poly.fromroots(roots)
def row(name,*v): print(name,*('%.12g'%x for x in v))
def evaluate(N,rmax):
    x,v=roots_legendre(N)
    x=(1+x)/2
    v=v/2
    r,wr=x*rmax,v*rmax
    p,wp=x*12*s,v*12*s
    sh=sqrt(2/(pi*h))*np.sin(np.outer(r,p)/h)
    def op(i):
        y=(p/t)**2
        W=np.exp(-y/4)+i*.000006103515625*np.exp(-y)*poly(y)
        u=p*np.sqrt(W)/(p**2+ga**2)
        u=u/sqrt(wp@u**2)
        z=wr*(sh@(wp*u))**2
        assert abs(sum(z)-1)<1e-10
        def form(Q):
            d=Q*r/(h*pi)
            return z@(w*np.sinc((1-w)*d)+(1-w)*np.sinc(w*d))
        return np.array([z@(r**2)*w*(1-w),form(20),form(100)])
    return np.array([op(i) for i in (0,-1,1)])
cm=evaluate(1024,72)
fm=evaluate(1500,96)
assert max(abs(cm/fm-1).ravel())<1e-7
for i,m in zip((0,-1,1),fm):
    row('e impulse_r2 F20 F100 leading_yukawa_increment',i,*m,(2e-8/h)**2*m[0]/6)
# Heacock convention, alpha relative to Newton, λ and a in angstrom
lam=R('197.32698046')*R('1e-3')/R('.020')*R('1e4')
# 197.33 eV nm / .020 eV = 9866.35 nm
assert 98663<lam<98664
a=R('5.431')
D=R('.4761')
C=R('3.9e-27')
for n,err in [(3,'5.1e-5'),(8,'6.9e-5'),(16,'9.4e-5')]:
    q=2*R.pi()*R(n).sqrt()/a
    dw=(-D*q*q/(16*R.pi()**2)).exp()
    x2=q*q*lam*lam
    profile=(-q*q*R('3e-5')**2/6).exp()
    ref=C*lam**2/3*dw
    sig=ref*x2/(1+x2)
    size=ref*(1-profile)/(1+x2)
    assert R(err)/sig>R('1e12') and R(err)/size>R('1e30')
    row('n Q_per_A shift factor nuclear_increment factor',n,q,sig,R(err)/sig,size,R(err)/size)
mass=R('28.085')*R('931.49410242')
b0=R('4.1491')*R('1e-5')
G=1/(8*R.pi()*R('2.435e21')**2)
C0=2*G*R(str(mn))**2*mass/(R(str(h))*R('1e-5')*b0)
row('independent coeff',C0)
assert abs(C0/C-1)<.03
x=R('100e3')/(lam*R('1e-10'))
logk=((1+x).log()-x)/R(10).log()
assert logk < R('-4e9')
row('MICROSCOPE nominal sigma and log10 K upper',R(2.3**2+1.5**2).sqrt()*R('1e-15'),logk)
