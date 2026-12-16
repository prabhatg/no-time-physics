from inverse import *
# numerical quadrature in r, t=a exp(r^2), with an explicitly cancelled beta endpoint
import mpmath as mp
mp.mp.dps=42
def m(x):return mp.mpf(x.mid().str(37,radius=False))
def integrals(s,order):
 def integral(a,b,c,d):
  end=mp.sqrt(mp.log(b/a))
  def f(r):
   t=a*mp.exp(r*r)
   v=-mp.expm1(-r*r)
   return 2*r*t*t*mp.sqrt(v)*(c+d*v)/(t-s)**order
  return mp.quad(f,[0,end/2,end])
 return sum(integral(*map(m,r)) for r in R)
for S,Y in roots():
 s=m(S)
 f=integrals(s,1)/m(m0)
 d=integrals(s,2)/m(m0)
 r=1/(m(c0)*s*d)
 print('quadrature F, fractional residue error',mp.nstr(f,4),mp.nstr(r/m(Y)-1,4))
 assert abs(f)<mp.mpf('1e-10') and abs(r/m(Y)-1)<mp.mpf('1e-10')
