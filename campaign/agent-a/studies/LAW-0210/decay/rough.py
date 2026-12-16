from mpmath import *
mp.dps=40
def K(k):
 r=k*k
 h=(r*r-4)/(2*r)*(1-k/sqrt(r+4))-(r-2)*2/(r+2+sqrt(r*r+4))-2*(r+2)/(r*r)*(2*asinh(k/2)-asinh(r/2))
 return -k**3*h
def vp(k):
 x=k/sqrt(k*k+4)
 return ((3*x*x-1)*atanh(x)/x**3+1/x**2-mpf(8)/3)/3
for k in '.001 .1 1 2 10 100 1000'.split():print(k,K(mpf(k)),vp(mpf(k)))
for f in [lambda k:(K(k)-4)/k**2,lambda k:K(k)*vp(k)/k**2]:
 print(quad(f,[mpf('1e-14'),1,10,1000,mpf('1e7')]))
