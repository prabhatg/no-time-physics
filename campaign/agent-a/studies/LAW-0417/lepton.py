"""NuFIT profile weights and experiment-specific sensitivity models."""
import numpy as np
from scipy.special import ndtr, ndtri
from scipy.stats import chi2,ncx2
from scipy.integrate import quad
from math import exp,pi,log,sqrt,hypot,atan
def fmt(*xs):return ' '.join('%.8g'%x for x in xs)
print('NuFIT fixed ordering, relative likelihoods, mix/profile integral, theta prior ratio, nominal chi2(2) tails')
for line in open('grid.txt').read().splitlines()[1:]:
 key,*vals=line.split()
 mi,x,y,n,j,a,b,z,z2,ztheta,edge,s=map(float,vals)
 assert edge<1e-90 and abs(z2/z-1)<.0003 and n*j==7373
 ll=np.exp(-np.array([a,b])/2)
 print(key,fmt(*ll,ll.mean()/z,ll.mean()/ztheta,*chi2.sf([a,b],2)))
# Explicit sensitivity model, not used as collaboration likelihood.
print('Gaussian surrogate: width factor, branch, D2, rejection power vs reported center, BF R/free')
for key,x,s,y,t in [('NO',.480,.0455,207,31),('IO',.553,.014,287,24)]:
 for c in [1,2]:
  S,T=s*c,t*c
  B=0
  for p in [90,270]:
   dist=((y-p+180)%360-180)
   d=((x-.5)/S)**2+(dist/T)**2
   # unwrapped Gaussian planning power for local alternatives
   power=ncx2.sf(chi2.ppf(.95,2),2,d)
   l=exp(-.5*((x-.5)/S)**2)*sum(exp(-.5*((y-p+360*k)/T)**2) for k in range(-6,7))/(2*pi*S*T)
   B+=.5*l*360/(ndtr(x/S)-ndtr((x-1)/S))
   print(key,fmt(c,p,d,power))
  print('sensitivity BF',fmt(B))
# electron-row squares. In IO D=|dm32^2|, in NO D=dm31^2
s12=.3036; ds=7.388e-5
def terms(io,light):
 s13,D=(.02245,.002526) if io else (.02240,.002514)
 m=np.sqrt(light**2+np.array([D-ds,D,0] if io else [0,ds,D]))
 return 1000*m*np.array([(1-s13)*(1-s12),(1-s13)*s12,s13])
for io in [False,True]:
 x,y=terms(io,0)[[0,1] if io else [1,2]]
 print('IO',io,'parts meV',fmt(x,y),'light 50 meV',fmt(*terms(io,.05)))
 for limit in (28,122):
  def pull(m2):return ndtri(.9)*m2/limit**2
  def lr(m2):return exp(-.5*pull(m2)**2)
  def free(p):return lr(x*x+y*y+2*x*y*np.cos(p))
  bf=(lr((x+y)**2)+lr((x-y)**2))/2/(quad(free,0,pi)[0]/pi)
  for mass in [abs(x-y),x+y]:
   print('limit mass LR power BF',fmt(limit,mass,lr(mass**2),ndtr(pull(mass**2)-ndtri(.95)),bf))
# PSI normalized likelihood and two-sided power. Magnitudes of slopes in e fm.
ratio=513974356.2636227/2.435e18
for slope,w in [(.00148,hypot(.00014,.00031)),(.005,hypot(.0004,.0008))]:
 def psi(theta):
  k=theta*1.e13/sqrt(1.25);z=k*slope;r=hypot(1,k*w);u=ndtri(.975)
  return exp(-.5*(z/r)**2)/r,ndtr((-u-z)/r)+ndtr((z-u)/r)
 for q in [0,1]:
  print('slope, angle, LR and power',fmt(slope,atan(q*ratio),*psi(atan(q*ratio))))
 print('uniform coefficient vs zero',fmt(quad(lambda c:psi(atan(c*ratio))[0],0,1)[0]))
# Descriptive 1-D quark test with supplied angles and unwrapped phase convention
for phase in (0,pi):
 D=abs(1.139-phase)/.023
 print('quark CP rad, distance, log LR, power',fmt(phase,D,-.5*D**2,ndtr(D-ndtri(.975))+ndtr(-D-ndtri(.975))))
