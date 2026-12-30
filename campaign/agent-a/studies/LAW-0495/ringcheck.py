"""Reproduction of the LEP transfer and an exact periodic-motion lower bound."""
from math import pi,sqrt
c=299792458.
m=.00051099895   # mc^2, GeV
hbar=6.582119569e-25 # GeV s
a=1/137.035999
T=hbar/m
TR=2*a*T/3
rho=3026.
C=26659.
V=3.666
E=91.
g=E/m
b=sqrt(1-g**-2)
x=T*g*b*c/rho
d=(g*g-1)*x*x/(1+x*x)
W=m*d/T*(2*pi*rho/(b*c))
W0=4*pi/3*a*hbar*c*(g*b)**4/(rho*b)
print('electron T, radiation T (s) %.10g %.10g'%(T,TR))
print('91 GeV gamma %.10g x %.10g d %.10g'%(g,x,d))
print('arc loss GeV/turn carried %.10g reference %.10g ratio %.10g RF multiple %.10g'%(W,W0,W/W0,W/V))
assert abs(W/W0*(1+x*x)*TR/T-1)<1e-12
print('additional fraction at assumed .0006 %.10g'%(.0006*W0/W))
print('conditional replacement fraction range %.10g %.10g'%((1-.0006)*W0/W,(1+.0006)*W0/W))
print('Table 20 offset, uncertainty divided by energy %.10g %.10g'%(3/91000,21/91000))
for l,u in [(91,91),(80,100),(60,120),(40,120),(30,120)]:
    lo,hi=l/m,u/m
    p,q=sqrt(lo*lo-1),sqrt(hi*hi-1)
    D=C/(c*p)
    y=2*pi*T/D
    exact=m*lo*p*p*D/T*y*y/(1+y*y)*(1-((q-p)/(q+p))**2)
    check=4*pi*pi*m*T*c/C*lo*p**3/(1+y*y)*(4*p*q/(q+p)**2)
    assert abs(exact/check-1)<1e-12
    print('band %g-%g GeV periodic lower %.10g GeV/turn RF multiple %.10g'%(l,u,exact,exact/V))
# Conservative example envelope. |E| + c|B| <= 1e10 V/m
eps=T*c*1e10/(m*1e9)
Ymax=(E+V)/m
upper=Ymax/(1-eps)
h=eps*upper
Rmax=(1+sqrt(1+4*h*h))/2
lower=(E-V)/m/(Rmax+eps)
print('field guard eps %.10g upper|TK/mc| %.10g Rmax-1 %.10g'%(eps,h,h*h/Rmax))
print('implied band GeV %.10g %.10g'%(m*lower,m*upper))
assert m*lower>80 and m*upper<100
