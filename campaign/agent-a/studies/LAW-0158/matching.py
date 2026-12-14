"""Retrospective sensitivity using LAW-0157's one-channel convention."""
from math import sqrt,pi,log
mp,mk,W,alpha,hbar,year=0.93827,0.49368,0.10,1/30,6.582119569e-25,365.25*86400
mass=2e16
soft=1e5
k=mp/(32*pi)*(1-(mk/mp)**2)**2*W**2
for t in (5.9e33,1e34):
 cm=sqrt(hbar/year/t/k)
 print('years %.6g maximal |C6| %.6g GeV^-2'%(t,cm))
 for d in [1e4,1e5,1e6]:
  print('soft %.5g GeV maximal |y| %.6g'%(d,cm*mass*4*pi*d/alpha))
for y in (1e-7,1e-6):
 c=alpha*y/(4*pi*mass*soft)
 print('y %.5g lifetime %.6g yr'%(y,hbar/year/(k*c*c)))
for r in (4,10):
 b=log(r*r/6)/(2*pi)
 print('Lambda/M*',r,'threshold',tuple(round(i*b,8) for i in (0.4,0,1)))
