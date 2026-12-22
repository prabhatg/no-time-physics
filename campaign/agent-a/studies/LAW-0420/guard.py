"""Conservative upper estimates for the lag reconstruction cost. No lab data."""
import numpy as np
from math import pi,exp,comb,gamma,sqrt
from gates import filters
def bounds(n):
 p,w,J,_=filters(n)
 q=exp(-1)
 l=2*q/(1-q)**2
 d1=4*l
 d2=4*(l+l*l)+d1*d1
 def moment(k):return .5*gamma((k+1)/2)*p**(-.5*(k+1)) if k>=0 else 0.
 m0=m2=0
 for i in range(5):
    k=2*i+1
    m0+=comb(4,i)*moment(k)
    m2+=comb(4,i)*(k*(k-1)*moment(k-2)+2*d1*k*moment(k-1)+d2*moment(k)
          +4*p*(k*moment(k)+d1*moment(k+1))+4*p*p*moment(k+2)+2*p*moment(k))
 # for the inverse Fourier kernel k(t), |k|<=min(b0,b2/t²), including cusp
 b0,b2=2*(w/J)@m0,2*(w/J)@(1+m2)
 l1=4*sqrt(b0*b2)
 print('quadrature, b0, b2, L1, sufficient lag for 1e-4 at unit guard variance',n,
       *('%.9g'%v for v in [b0,b2,l1,2*b2/1.e-4]))
for n in [128,256]:bounds(n)
