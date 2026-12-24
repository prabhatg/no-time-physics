from math import pi,sqrt,exp
f=1e4; w=2*pi*f; a=980.665; V=a/w; U=V/w
s=1497;rho=997;eta=8.9e-4; d=sqrt(2*eta/(rho*w)); q=w/s
g=42.577e6
for k,v in [('q',q),('velocity',V),('displacement',U),('pressure',rho*s*V),('strain',V/s),('Stokes thickness',d),('attenuation 0.1 mm',exp(-1e-4/d)),('180 deg phase depth',d*pi),('transverse same-q projected rotation microHz',V*q/2/(2*pi)*1e6*1e-10),('Stokes projected rotation microHz',V/(sqrt(2)*d)/(2*pi)*1e6*1e-10),('Stokes projected co-phase component microHz',V/(2*d)/(2*pi)*1e6*1e-10)]:
 print(k,'%.10g'%v)
for F in [.664e-6,.04e-6]:
 b=F/g
 print('peak Hz, Tesla, gradient T/m, current A in 1 cm loop, reference roll rad',*[f'{x:.9g}' for x in [F,b,b/U,b*2*.01/(4e-7*pi),F/f]])
D=.0025
C=101.25e-12
r=.01
R=10;L=1e-6
for h in [5000,10000]:
 t=2*pi*h
 I=a*C*D/(1-L*C*t*t+1j*R*C*t)
 B=4e-7*pi*I/(2*r)
 print('Hz, I pA, inphase uHz, quadrature uHz, W dissipated, reaction N',h,*['%.10g'%x for x in (abs(I)*1e12,g*B.real*1e6,g*B.imag*1e6,R*abs(I)**2/2,D*abs(I))])
from math import sin
ell=.001
A=1.e-6
m=rho*A*ell
w0=2*pi*50
gamma=2*pi*5
for h in [5000,10000]:
 t=2*pi*h
 kc=t/s
 Z=D*C/(1-L*C*t*t+1j*R*C*t)
 # differential pressure port over separation ell, force -A delta p. Reaction F=-D I.
 S=sin(kc*ell/2)/(kc*ell/2)
 ax=S*a/(1-(w0/t)**2-1j*gamma/t+D*Z/m)
 I=Z*ax
 b=4e-7*pi*I/(2*r)*g*1e6
 print('pressure pair Hz, piston acceleration m/s2, inphase uHz, quadrature uHz',h,*['%.10g'%x for x in (abs(ax),b.real,b.imag)])
