"""Independent re-expression of Xe data and proposed blind transfer. Units nHz."""
import math as m
from statistics import NormalDist
Phi=NormalDist().cdf
f=9.80665/(m.pi*299792458)*1e9
gA=1.2754
a=gA/2
r=-3.37337
d0=1+.2*r
# neutron, proton fractions 129 and 131, Kimball Table IV
rows=[(1,0,-.2,0),(.718,.056,-.151,-.006),(.6,.026,-.145,-.008),(.546,-.004,-.083,-.0005),(.658,.020,-.181,-.006)]
H=-11.777/42.577
He=11.777/32.434
def spin(n,p,u=a,v=-a):return f*(p*u+n*v)
print('unit',round(f,7),'k',a,'free gap',round(a*f,7))
print('map XeSchmidtUnits LR f129-H f129-He difference')
for i,(n,p,j,k) in enumerate(rows):
    y=spin(n,p)
    v=(y-r*spin(j,k))/d0
    lr=m.exp(-.5*(v/65.4)**2)*m.cosh(v*3.1/65.4**2)
    x1=y-H*spin(0,1)
    x2=y-He*spin(.87,-.03)
    assert abs(x1-x2-(-H*spin(0,1)+He*spin(.87,-.03)))<1e-12
    print(i,*['%.7f'%s for s in (v,lr,x1,x2,x1-x2)])
print('Hg-independent Xe numerator ratio 95 percent sensitivity',round(1.96*65.4/abs(v),3))
print('transfer: Xe-cancelled difference, Ne21-He3')
for u,w in [(a,-a),(.638,-.583),(.6445,-.6045),(.5,.5),(1/3,-1/3)]:
    x=He*spin(.87,-.03,u,w)-H*spin(0,1,u,w)
    y=spin(.196,.013,u,w)-.337/3.24*spin(.87,-.027,u,w)
    print(u,w,'%.7f %.7f'%(x,y))
    if u==a:locked=y
# Fresh independent forecast. A vertical contrast, not a refit of existing data.
b=.04
z=NormalDist().inv_cdf(.995)
for h in [120,240,480]:
    s=.58*m.sqrt(6/h)
    crit=max(.27623,b+z*s) if h==240 else b+z*s
    print('hours %d SE %.6f threshold %.6f projected power >= %.7f'%(h,s,crit,Phi((abs(locked)-b-crit)/s)))
print('tilt equivalent microradian per 0.04 nHz %.6f'%(b*1e6/(11605.761*(1-.337/3.24))))
