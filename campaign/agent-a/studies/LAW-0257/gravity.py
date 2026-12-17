import numpy as np
from scipy.optimize import brentq
from solve import emit
M=2.435e18;m=5e-12;be=1/np.sqrt(6);C=(M*m)**2
pred=np.loadtxt('forecast.log',skiprows=1)
print('G B i q0 nu phase dqdx deltaq trapezoidV relativeErrorV Rstart Rend deltaR ImpulseNorm')
for G,mi,B in [(1500,10.7819495619,B) for B in (0,165407,330814)]+[(11,.0950096246829,0)]:
 d=G**4/C
 A=lambda q:np.exp(be*q+B*q*q/2)
 alpha=lambda q:be+B*q
 U=lambda q:q*q/2 if B else .75*np.expm1(2*be*q)**2
 eq=lambda q:(q if B else 3*be*A(q)**2*np.expm1(2*be*q))+4*d*alpha(q)*A(q)**4
 q=brentq(eq,-be/B if B else -1.,0.,xtol=1e-25)
 a=A(q);al=alpha(q);e=m/mi/a
 nu=np.sqrt((1 if B else a**2*(2*a**2-1))+(B+4*al**2)*a**4*4*d)
 for i in range(8):
  _,t,T,E,W,V=pred[pred[:,0]==i].T
  Z=e*al*a**4*d
  J=np.trapezoid((4-T)*np.exp(1j*nu*e*(25-t)),t)
  v=Z*V[-1];r=e*Z*W[-1]
  dv=np.expm1(2*be*q)*np.exp(2*be*q)*np.expm1(2*be*r)*1.5+.75*(np.exp(2*be*q)*np.expm1(2*be*r))**2 if not B else q*r+r*r/2
  R0=np.sqrt(2*U(q));R=np.sqrt(R0**2+v*v+2*dv)
  emit(None,G,B,i,q,nu,nu*e*25,v,r,J.real,J.real/V[-1]-1,R0,R,(v*v+2*dv)/(R+R0),np.hypot(v,nu*r))
