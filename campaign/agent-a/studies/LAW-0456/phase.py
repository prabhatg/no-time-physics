"""Anomaly factors, conditional QCD and tension scales, and integrated spin check."""
from math import pi,sqrt,hypot
from fractions import Fraction as Q
import numpy as np
R=[(3,1,Q(2,3)),(3,-1,Q(-1,3)),(1,-1,Q(-1)),(1,1,0)]
for i,j in [(1,0),(3,0),(1,2),(2,1),(1,1)]:
    tr=sum(n*x**i*y**j for n,x,y in R)
    assert tr==(4 if (i,j)==(1,1) else 0)
    print('RH trace per generation X^i Y^j',i,j,tr)
print('common photon to color ratio',sum(n*y*y for n,x,y in R))
M=2.435e18
chi=.07544**4
v=sqrt(.18/pi)
print('trial v fa Lambda_max_top',v,v/6,4*pi*246*v/(2*sqrt(2)*172))
print('trial slope GeV^-2, ideal energies for J=1,3,5',1/(2*pi*.18),*[sqrt(2*pi*.18*j) for j in (1,3,5)])
vmax=(32*chi*M**2*1e-10)**(1/6)
print('max v GeV at order-one dimension six CP torque',vmax)
for ge in [1.49e-13,3.8e-14]:
    v=.00051099895/ge
    fa=v/6
    print('ge v fa ma_eV T_GeV2 deficit_rad',ge,v,fa,sqrt(chi)/fa*1e9,pi*v*v,pi*v*v/M**2)
    print('tolerance b2_GeV2 c6 torque',6e-10*chi/v**2,32*chi*M**2*1e-10/v**6)
# Test input Yukawa full phases at nondegenerate mixing and a matched operator.
rng=np.random.default_rng(456)
for i in range(96):
    A,B=[rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)) for _ in range(2)]
    a,b=rng.uniform(-pi,pi,2)
    def det(x,y):
        return np.linalg.det(A*np.exp(1j*x))*np.linalg.det(B*np.exp(1j*y))
    assert abs(det(a-b,a+b)/det(0,0)-np.exp(6j*a))<1e-12
    assert abs(det(-b,b)/det(0,0)-1)<1e-12
print('96 complex determinant checks')
# Telescoping midpoint quadrature for arbitrary profiles on a supported segment.
for N in [1500,5000]:
    x=np.linspace(-5,5,N+1)
    lapse=1+.03*x
    field=(1-(x/5)**2)*np.exp(-.14*(x-.3)**2)*(1+.16*np.sin(2*x))
    def avg(z):
        return (z[1:]+z[:-1])/2
    p=field**2
    def test(a):
        # N q proportional to N^a * p. numerator is integral N^a d(p)/4.
        return np.sum(avg(lapse**a)*np.diff(p))/(-2*np.sum(avg(lapse**(a-1))*avg(p)*np.diff(lapse)))
    assert abs(test(0))<1e-11 and abs(test(1)-.5)<1e-10
    print('segments 2k charge-weighted amplitude-weighted N^2-weighted',N,*[round(test(a),10) for a in range(3)])
# A universal right-handed phase sign does not fix a relative Yukawa threshold.
print('threshold example 3 atan(1e-8)',3*np.arctan(1e-8))
print('per equal residual sum max with old 1e-10 budget at earth depth',1e-10/6.96e-10)
# Finite response of the neutral phase in axial model: normalized pion filter.
for r in [1e-10,1.,10.]:
    print('q/m_pi, static longitudinal factor',r,1/(1+r*r))
