"""Numerical witnesses only. The verifier has no SciPy dependency."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
cases=['1','1.95','1.98','1.99','1.995','1.9944','1.998','k015','k045','k135']
def rest(case):
 return 2*np.sqrt(1-(float(case[1:])/1000)**2) if case.startswith('k') else float(case)
def bubble(E,P,box,full):
 if box:
  q=np.arange(4097)*8/box
  a,b=np.hypot(1,P/2+q),np.hypot(1,P/2-q)
  f=1/(4*a*b*(a+b-E))+full/(4*a*b*(a+b+E))
  return (f.sum()-f[0]/2)*8/box
 def f(q):
  a,b=np.hypot(1,P/2+q),np.hypot(1,P/2-q)
  return 1/(4*a*b*(a+b-E))+full/(4*a*b*(a+b+E))
 return quad(f,0,np.inf,epsabs=1e-11,epsrel=1e-11)[0]
for box in (0,16,384):
 for p in (2,4):
  for full in (0,1):
   for case in cases if box==0 else (['k045'] if box==16 else cases[-3:]):
    e=rest(case)
    T=np.hypot(2,p)
    K=T-np.hypot(e,p)
    y=bubble(e,0,box,full)
    S=brentq(lambda s:bubble(T-s*K,p,box,full)-y,.05,3,xtol=1e-14)
    print(box,p,full,case,int(round(S*10**9)))
