"""Finite proper-time switching. All rates in H and temperatures relative to H/(2*pi)."""
import numpy as np
from math import pi,exp,log
from numpy.polynomial.legendre import leggauss

def rate(e,T,c,M):
    # Fourier variable u = frequency offset times T
    x,w=leggauss(24)
    u=(np.arange(-M,M)[:,None]+(1+x)/2)*pi
    spectral=.25*(np.sinc(u/(2*pi))/(1-(u/(2*pi))**2))**2
    z=e+u/T
    f=np.maximum(-z,0)/(2*pi)
    if c:
        f+=abs(z)/(2*pi)/np.expm1(np.minimum(700,2*pi*abs(z)/c))
    return (w*spectral*f).sum()*2/3

print('H_GeV',6000000000,'T_GH_GeV','%.6f'%(6e9/(2*pi)))
print('T gap c up down T_relative to_1pct')
for T in (4,16,64,256):
    for e in (.25,.5,1.):
        for c in (0,2,1):
            up,down=(rate(j,T,c,1024) for j in (e,-e))
            assert abs(down-up-e/(2*pi))<1e-8
            assert abs(rate(e,T,c,512)-up)<1e-7
            rel=2*pi*e/log(down/up)
            print('%d %.2f %d %.10f %.10f %.8f %d'%(T,e,c,up,down,rel,abs(rel-1)<.01))
        # Integral of exp(-t) sin^2(pi t/T) between 0 and T.
        I=.5*(1-exp(-T))*(2*pi/T)**2/(1+(2*pi/T)**2)
        for L in (1,16,256):
            delta=64*I**2/(4*pi*pi*L*L*(3*T/8))
            print('L %d relative_excitation_bound %.6e to_1pct %d'%(L,delta/up,delta<.01*up))
print('sign reversal and range checks passed')
print('L energy excess upper bound in H^4 at a=1')
for L in (1,16,256):
    print(L,'%.9e'%(2080/(2*pi**2*L**4)))
