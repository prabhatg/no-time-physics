"""Physical audit, not a fit. Python standard library, SI."""
from math import hypot, exp, expm1, log, sin, pi, log1p, sqrt
from statistics import NormalDist
c=299792458
sig=NormalDist().inv_cdf(.9875)
fmax=(sig*2.3-2.1)*1e-5
print('Cassini gamma lower %.10f f upper %.10g z(f=0) %.6f'%(1-fmax,fmax,2.1/2.3))
for name,y,err,g in [('Zheng',-12.4,hypot(.7,2.5),-10.9),('pair fit',-11.9,2.6,-10.9),
                       ('Bothwell',-9.8,2.3,-10.9),('GPB spin odd',-37.2,7.2,0.)]:
    print('%s difference/err %.7f zero z %.7f'%(name,(y-g)/err,y/err))
print('Zheng expected in 1e-19/cm %.7f'%(-9.803/c**2*1e17))
u=9.8*6.37e6/c**2
m=2.207e-25
h=6.62607015e-34
delta=5.391247e-44
a=c*delta
N=exp(-u)
theta=2*pi*m*c*a/h
p=-expm1(-u)
loss=4*p*N*sin(theta/2)**2
D=-log1p(-loss)/delta
print('Earth u %.10g step %.8g phase %.8g D %.9g /s'%(u,a,theta,D))
print('Xu 20s visibility %.8g conditional yield for C=.06757 %.8g'%(exp(-20*D),exp(-20*D)/.06757))
L=943e-9
r=(20*a/L)**3
v=exp(-70*D)
print('Panda phase screen at 70s %.8g momentum acceptance %.8g required kg/expected atom %.8g'%(v,r,m/(v+r)))
print('predicted e-fold s %.7g observed order 14 s'%(1/D))
for g in (0,.4,1):
    # Spatial scale B=N/Q, massive kinetic coefficient Q^2/N. First-order check.
    w=1.e-5
    open_=exp(-w); link=exp(-(1+g)*w)
    assert abs(open_/link-exp(g*w))<1e-12
    assert abs(link**2/open_-exp(-(1+2*g)*w))<1e-12
    print('g %.1f relay/hopping relative factor %.8g'%(g,open_/link))
