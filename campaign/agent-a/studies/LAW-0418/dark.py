"""Exploratory dual dark-output photon counting. No actual observations."""
from score import tp,c,fmt
from c418 import split
from scipy.stats import binom,poisson
from scipy.integrate import quad
import numpy as np
from math import pi,sqrt
from phys418 import h,nu
V=2*quad(lambda f:abs(split(2*pi*f,.5))**2,.05,2,epsabs=1e-12)[0]
year=31557600.
def power(r,b,t):
 # conditional binomial test, censored Poisson tail below 2e-12
 u=2*(r+b)*t
 n=np.arange(max(0,poisson.ppf(1e-12,u)),poisson.ppf(1-1e-12,u)+1)
 k=binom.ppf(.95,n,.5)
 w=poisson.pmf(n,u)
 return w@binom.sf(k,n,.5),w@binom.sf(k,n,(b+2*r)/(2*(r+b)))
print('band variance',fmt(V))
A=2.31760123e-7
for L in (1e3,1e5,1e6):
 T=L/c
 # net detected carrier-equivalent power 10 W per complete interferometer.
 var=(2*pi*nu)**2*A*tp*T*V/5
 rate=10/(4*h*nu)*var
 print('L, band Hz, phase RMS, displacement ASD band-equivalent, signal/s, signal ratio, radius at symmetric ends',fmt(L,.05/T,2/T,sqrt(var),c/(2*pi*nu)*sqrt(var*T/1.95),rate,var/4,sqrt(1.064e-6*L/pi)))
 for b in [1e-3,1e-2]:
  print('b, live years, size, power',fmt(b,1,*power(rate,b,year)))
  if b==1e-3:
   print('10% mean background asymmetry allowance',fmt(.1*rate/b))
