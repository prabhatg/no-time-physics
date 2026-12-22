"""Independent signed source and static clock audit. Synthetic SI controls only."""
from math import pi, exp, sqrt, log, sin
from scipy.integrate import quad
from scipy.special import roots_legendre, ndtri
import numpy as np
def out(*xs): return ' '.join('%.10g'%x for x in xs)
G=6.67430e-11
h=6.62607015e-34
c=299792458.
tp=sqrt(h/(2*pi)*G/c**5)
M=1.0
r=1.0
b=2.
wc=2*pi*429.e12
F=lambda x:(1+x)*exp(-x)
q=lambda x,s:F(s*x)/F(x)
H=lambda x:(1-exp(-(b-1)*x)/b)/(1+x)
# Single scalar x=1 and a two-scalar rival, anchored to both endpoint forces.
a=1.e-6
z=q(1.,b)
p=(z-q(2.,b))/(1-q(2.,b))
A=[(1.,a)]
B=[(0.,p*F(1.)*a),(2.,(1-p)*F(1.)*a/F(2.))]
print("two-site endpoint ratio, lower, upper, force weights light and heavy",out(z,z*(1-1/b),H(1.),p,1-p))
print("competitor x=0,2 strengths",out(*(t for m,t in B)))
def force(model,s):return G*M/(r*s)**2*sum(v*F(s*m) for m,v in model)
def clock(model,s):return -G*M/(r*s*c**2)*sum(v*exp(-s*m) for m,v in model)
def hf(model):
 return c**2*(clock(model,b)-clock(model,1))/(r*force(model,1))
for s in (1,b):
 assert abs(force(A,s)/force(B,s)-1)<1e-14
for J in [A,B]:
 assert z*(1-1/b)<hf(J)<=H(1.)+1e-12
 assert abs(hf(J)-quad(lambda t:force(J,t)/force(J,1),1,b)[0])<1e-12
 print("a(r),a(1.5r),a(2r) m/s^2, h, differential clock fractional shift",out(force(J,1),force(J,1.5),force(J,b),hf(J),clock(J,b)-clock(J,1)))
# Equal known error on h, two fixed hypotheses. No uncertainty on force.
print("sigma_h at size .05 power .90 one-sided",out((hf(A)-hf(B))/(ndtri(.95)+ndtri(.9))))
def S(m,t,N,full=True):
 # t=tau*c/r, y=wave number times r, t2=(omega*r/c)^2, u=cos(theta).
 u,w=roots_legendre(N)
 def integrand(y):
  t2=y*y+m*m
  arg=y*u
  Q=b*b*np.sinc(b*arg/(2*pi))**2-np.sinc(arg/(2*pi))**2
  H=((t2 if full else 0.)-arg**2)*Q
  return exp(-t*t*t2)*y*y/sqrt(t2)*(w@H**2)*.5
 return quad(integrand,0.,12./t,epsabs=1e-32,epsrel=2.e-11)[0]
for v in [1.,5.]:
 for model in [A,B]:
  def estimate(n,full):
   return sum(strength*S(mass,v,n,full) for mass,strength in model)
  x=estimate(36,True); xx=estimate(64,True)
  assert abs(x/xx-1)<2e-9
  naive=estimate(64,False)
  # f(t_phys)=exp(-t_phys^2/(2*tau^2)), tau=v*r/c; include both frequencies.
  print('tau*c/r, integral conserved, density alone, ratio, phase RMS rad',out(v,xx,naive,xx/naive,wc*tp*v*sqrt(2*xx)))
# Proper angular scalar PSD from the two-sided Fourier convention.
# Independent low-frequency massless asymptotic ratio <(1-u²)²>/<u⁴>=8/3.
val=S(0.,30.,32,True)/S(0.,30.,32,False)
print('massless ratio tau*c/r=30, asymptote',out(val,8/3))
assert abs(val-8/3)<.01
