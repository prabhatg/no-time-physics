"""Exploratory numerical implications of the signed cut and fixed coupling ray."""
from scipy.integrate import quad
from scipy.special import roots_legendre
from math import log,sqrt,expm1,pi,exp
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    import symbol as bd
import numpy as np
def detector(N):
    z,w=roots_legendre(N)
    s=32*(z+1)
    E=np.sqrt(s+.25)
    rho=np.array([float(-(1/bd.symbol(-bd.A(v))).imag/bd.P) for v in s])
    for omega in [.5,sqrt(16.25)]:
        T=10
        pole=exp(-T*T*(.5-omega)**2)
        cont=32*w@(rho*np.exp(-T*T*(E-omega)**2)/(2*E))
        print('order gap pole continuous total',N,omega,pole,cont,pole+cont)
    return pole+cont
a,b=map(detector,[512,1024])
assert b<0 and abs(a-b)<1e-9
for T in [1,3,10]:
    def ratio(E):
        def g(y):
            w=E+y/T
            return exp(-y*y)*(-w/expm1(-2*pi*w) if w else 1/(2*pi))
        return quad(g,-10,10,epsabs=1e-15)[0]
    print('local thermal T up/down KMS',T,ratio(-.5)/ratio(.5),exp(-pi))
for eta in [8.7621997807766e-8,3.4338345471890e-8,1.6165147366760e-7]:
    print('eta coupling ratios, +1sigma, +1.96sigma, conservative 1.96sigma',*[sqrt(v*1e-15/eta) for v in (sqrt(2.3**2+1.5**2)-1.5,1.96*sqrt(2.3**2+1.5**2)-1.5,1.96*sqrt(2.3**2+1.5**2)+1.5)])
for n in [1,1.96]:
    v=(2.3*n-2.1)*1e-5
    print('Cassini and clock',n,sqrt(v/(2-v))/.008,(1+1.1*n)*1e-18/4e-15)
for l in [1.616e-35,38.6e-6]:
    z=(l/3.086e19)**2
    print('ell m, kpc momentum change, kpc force change leading, QCD z',l,z*(.19640909-.3898484*log(z)),6*.3898484*z,(l*.2/1.97327e-16)**2)
print('vacuum scale, 1/ell^2 divided by 1.1e-52',1/(1.616e-35)**2/1.1e-52)
