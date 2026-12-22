"""Independent four-site pole and gate-norm checks via real-space tents."""
import numpy as np
from scipy.integrate import quad
from scipy.special import erfc,roots_legendre
from math import sqrt,pi,exp,log
def A(p): return (1+2*p)/4*erfc(.5/sqrt(p))-sqrt(p)/(2*sqrt(pi))*exp(-.25/p)
a,b=.005,1e6
lo=384*exp(-1/(6*a))
hi=1/(b-.125)+1/(16*(b-.125)**2)
print("tails per U %.10g %.10g"%(lo,hi))
def pole(m):
 def g(t):
  p=exp(t);u=p*m*m
  return A(p)*(2+2*u+u*u)*exp(-u)/p**2
 return quad(g,log(a),log(b),epsabs=1e-16,epsrel=2e-13)[0]
for m in [0,.001,.1,1,2,10]:
 v=pole(m);F=(1+m)*exp(-m)
 assert -1e-13<F-v<=(lo+hi)*(1+m/2)*exp(-m/2)+1e-13
 print("mass inferred exact %.10g %.12g %.12g"%(m,v,F))
for n in [32,48]:
 s,w=roots_legendre(n)
 u=np.r_[(s-3)/2,s,(s+3)/2];q=np.r_[w*(1+s)/4,w,w*(1-s)/4];weights=np.outer(q,q);c=(u[:,None]-u[None,:])**2/4
 def J(p):return sqrt(pi/p)/2*np.sum(weights*np.exp(-c/p))
 N=quad(lambda t:A(exp(t))/J(exp(t)),log(a),log(b),epsrel=1e-12)[0]
 print("nodes J(.005) J(1) gate-norm-squared %d %.10g %.10g %.12g"%(n,J(a),J(1),N))
 assert abs(N-41721199.8579)<1.e-3
