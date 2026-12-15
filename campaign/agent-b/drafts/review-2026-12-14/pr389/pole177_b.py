"""B check of the free instability: F(s) = (4 pi/s) int_0^inf tau^2 K1(s tau) h(tau) dtau,
h = e^{-z}(1-9z+8z^2-4z^3/3), z = pi tau^4/24 (L=1). Direct quadrature (scipy), not A's series.
Root of 1-F near A's 0.3755983314413+5.052238653973i; and the J' identity (sympy)."""
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.special import kv
def h(t):
    z=np.pi*t**4/24;return np.exp(-z)*(1-9*z+8*z**2-4/3*z**3)
def F(s):
    g=lambda t:t**2*kv(1,s*t)*h(t)
    re=quad(lambda t:g(t).real,0,8,limit=400,epsabs=1e-14,epsrel=1e-13)[0]
    im=quad(lambda t:g(t).imag,0,8,limit=400,epsabs=1e-14,epsrel=1e-13)[0]
    return 4*np.pi/s*(re+1j*im)
for s in (0.02,0.05,0.1):
    print('small s: (1-F)/s^2',((1-F(s))/s**2).real,' c0=sqrt6/4=',np.sqrt(6)/4,'(log corrections at order s^2 log s)')
s=0.37+5.0j
for it in range(30):
    e=1e-6;g0=1-F(s);dg=(1-F(s+e)-g0)/e
    s2=s-g0/dg
    if abs(s2-s)<1e-12:s=s2;break
    s=s2
print('root of 1-F by direct quadrature:',s,' A: 0.3755983314413+5.052238653973i  diff',abs(s-(0.3755983314413+5.052238653973j)))
print('|1-F| at root',abs(1-F(s)),'; conjugate root |1-F|',abs(1-F(np.conj(s))))
w=sp.symbols('w');f=sp.Function('f')(w);c0=sp.symbols('c0')
d=1-f;g=c0/d
Aw=-sp.diff(f,w)*sp.diff(g,w)/d;Bw=-(sp.diff(f,w)*sp.diff(g,w,2)+sp.diff(f,w,2)*sp.diff(g,w))/d
print("A'-B + c0 f'^3/(1-f)^4 =",sp.simplify(sp.diff(Aw,w)-Bw+c0*sp.diff(f,w)**3/d**4))
print("A + c0 f'^2/(1-f)^3 =",sp.simplify(Aw+c0*sp.diff(f,w)**2/d**3))
lin=(-c0*sp.diff(f,w)**3/d**4).subs(f,1-c0*w).doit()
print("formal f=1-c0 w gives J' =",sp.simplify(lin))
