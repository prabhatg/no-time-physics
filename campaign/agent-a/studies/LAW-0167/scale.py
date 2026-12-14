"""Exact reference-cone, unit conversion and probability enclosures."""
from boxes import Box,root,Q,pi
from math import factorial,comb,isqrt
def sqrt(x):return Box(root(x.lo,2).lo,root(x.hi,2).hi)
def compact(x):
 r=10**17
 return Box(Q(x.lo*r//1,r),Q(-(-x.hi*r//1),r))
def mass(t):
 # Integral 0...t of standard normal via Taylor bracket (positive t < 4).
 assert 0<t<4
 def p(n):return sum((-1)**j*t**(2*j+1)/((2*j+1)*2**j*factorial(j)) for j in range(n+1))
 return Box(p(43),p(44))/sqrt(2*pi)
def gaussian(x):
 x=compact(x)
 return compact(Box(mass(x.lo).lo,mass(x.hi).hi))
def cone(n,z):
 # x=4pi/3 int (a*R)^4*(-d ln a), R=conformal lookback from endpoint
 # Direct shell sum int a^4 dR R^3 with clipped endpoint bounds on a^4.
 a=1/(1+Q(z))
 p,d=a.numerator,n*a.denominator
 unit=10**21
 def slope(i):
  j=i*p
  return isqrt(unit**2*100000*d**4//(9*d**4+30000*j*d**3+69991*j**4))
 l=h=L=H=0
 y=slope(n)
 for i in range(n,0,-1):
  w=slope(i-1)
  L+=(i-1)**4*((l+y)**4-l**4)
  H+=i**4*((h+w+1)**4-h**4)
  l+=y;h+=w+1;y=w
 return compact(pi/3*Q(p,d)**8*Box(L,H)/unit**4)
for n in (8192,131072):
 x=cone(n,'0');v=cone(n,'.01')
 print(n,'cone now, z=.01',x.show(10),v.show(10))
 for a in (Box(1),Box('0.5'),pi*Q('.08'),pi*Q('.16')):
  sigma=compact(a/(3*sqrt(x)))
  band=gaussian(Q('.8')/sigma)-gaussian(Q('.6')/sigma)
  print('A, sigma D, probability .6-.8, step rms to .01',
        a.show(7),sigma.show(8),band.show(8),(a*sqrt(1/v-1/x)/3).show(8))
  if n>10000 and a.lo==1:
   rho=Q('2.5e-11');M=Q('2.435e27')
   print('unit rms eV4 x 1e11',(sigma*rho*10**11/Q('.69991')).show(7))
   print('N mean x 1e-240',(x*(3*Q('.69991')*M**4/rho)**2/10**240).show(7))
# Exact upper bracket from (1-p)^N=.05, no normal or continuity approximation.
N=32768
assert (1-Q('0.00009141'))**N>Q('.05')>(1-Q('0.00009143'))**N
print('zero-pass one-sided 95% digital upper in (.00009141,.00009143)')
# Reference-scale identity H^4 x for pure power laws a(t)=t^p.
for p in [Q(1,2),Q(2,3)]:
 b=sum((-1)**j*comb(3,j)/(3*p+j*(1-p)+1) for j in range(4))
 print('power,H4 V, sigma Omega unit',p,(4*pi*p**4*b/(3*(1-p)**3)).show(9),
       (1/(3*sqrt(4*pi*p**4*b/(3*(1-p)**3)))).show(8))
