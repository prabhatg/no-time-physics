"""LAW-0497, independent SdH audit. No fitted parameters or random sampling.
Zou et al., arXiv 1103.1663 pp. 2-4. Densities in 1e12/cm^2 and masses in m0.
"""
from math import pi, sqrt, hypot, erfc
from statistics import NormalDist
e=1.602176634e-19
hbar=6.62607015e-34/(2*pi)
m0=9.1093837139e-31
def p(n):
    return hbar*sqrt(pi*n*1.e16)
def mass(n,g=.195,v=1.e6):
    return hypot(g*e,v*p(n))/(v*v*m0)
def asym(s):
    # s=+1 electron and -1 hole. Eq. 2 at V=gamma3=0, sample A.
    return (.400-s*.018)/2,1.5*3.419*e*1.42e-10/hbar*(1+s*.063)
def check(n,g,v):
    q=p(n)
    def energy(x):
        return hypot(g*e,v*x)
    def d(h):
        return (energy(q-2*h)-8*energy(q-h)+8*energy(q+h)-energy(q+2*h))/(12*h)
    a,b=(q/(d(u*q)*m0) for u in (.001,.0005))
    assert abs(a/b-1)<1.e-8 and abs(a/mass(n,g,v)-1)<1.e-8
# Fig 2(c) examples (NOT density matched)
ne,me=3.26,.041
nl,ml=.89,.036
# Fig 3(a), 1224 x 1584 PDF raster. Sample A hole nearest printed high n electron.
x0,x4=748.,986.
y5,y3=157.5,292.5
x,y=946.5,152.
dn=4/(x4-x0)
dm=.02/(y3-y5)
nh=(x-x0)*dn
mh=.05+(y5-y)*dm
print('fixed zero-density mass %.8g'%mass(0))
print('sample A nearest hole n %.7f mass %.7f'%(nh,mh))
print('n fixed reduced_e reduced_h h/e')
for n in (nl,1.95,ne,nh,4.1):
    a,b=(mass(n,*asym(s)) for s in (1,-1))
    for g,v in [(.195,1.e6),asym(1),asym(-1)]:
        check(n,g,v)
    print('%.6f %.7f %.7f %.7f %.6f'%(n,mass(n),a,b,b/a))
print('15 numerical derivatives within 1e-8 relative tolerance')
for tag,n,a,s in [('e',ne,me,1),('h_low',nl,ml,-1),('h_near',nh,mh,-1)]:
    print('%s reported_or_read %.7f residual_fixed %+.7f residual_reduced %+.7f'%(tag,a,a-mass(n),a-mass(n,*asym(s))))
print('raw near ratio %.6f raw difference %.7f corrected_for_fixed_density %.7f'%(mh/me,mh-me,mh-me-(mass(nh)-mass(ne))))
# Since m^2=A+B*n with A,B >=0, the mass ratio cannot exceed sqrt(nh/ne) for nh>=ne.
# Stress bound pads x,y and text rounding adversely; unknown correlation in masses.
alpha=.05/3
z=NormalDist().inv_cdf(1-alpha/2)
print('conditional Gaussian cut %.7f'%z)
sig=.0015
for pad in (3,5,8):
    R=sqrt((nh+pad*dn)/(ne-.005))
    gap=mh-pad*dm-R*(me+.0005)
    sigma=(1+R)*sig
    print('pad %d ratio_max %.7f gap_min %.7f sigma_max %.7f z_floor %.6f p_envelope %.6f surplus %.7f'%(pad,R,gap,sigma,gap/sigma,erfc(gap/(sqrt(2)*sigma)),gap-z*sigma))
    if pad==3:
        assert gap>z*sigma
        print('common individual sigma sufficient for boundary %.7f'%(gap/((1+R)*z)))
        print('central ratio requires density ratio >= %.6f'%((mh/me)**2))
