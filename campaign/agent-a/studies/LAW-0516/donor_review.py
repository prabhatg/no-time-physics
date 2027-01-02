"""Independent control calculations for LAW-0516. No data fitting or random seeds."""
import math as m
from scipy.linalg import expm
import numpy as np
# Effective collision generator with stimulated rate n and its Hermitian reverse.
# Units of time are gamma^-1. Top boundary blocked for a finite matrix.
def donor(r,step,top):
    e,g=r/(1+r),1/(1+r)
    A=np.zeros((top+1,top+1))
    for n in range(top):
        A[n+1,n]=n*e
        A[n,n+1]=n*g
    A-=np.diag(A.sum(axis=0))
    gibbs=r**np.arange(top+1)
    assert max(abs(A@gibbs))<1e-12
    assert np.all(A[:,0]==0) and np.all(A[0,:]==0)
    P=expm(step*A)[:,1]
    assert abs(np.sum(P)-1)<1e-11 and min(P)>-1e-12
    return np.arange(top+1)@P
for top in [16,32,64]:
    r=0.25
    t=2.
    calc=donor(r,t,top)
    exact=1+r/(1-r)*(1-m.exp(-t*(1-r)/(1+r)))
    assert abs(calc-exact)<1e-8
    print('occupied sector at r=.25, t=2, truncation',top,'mean %.10f analytic %.10f'%(calc,exact))
h,c,k=6.62607015e-34,299792458.,1.380649e-23
q=1.06
theta=h*c/(608e-9*k)
print('minimum thermal temperature (K) %.6f log10 r at 2.7255 K %.6f'%(theta/m.log(q/(q-1)),-theta/(2.7255*m.log(10))))
p=[m.sin(m.pi*m.sqrt(n+1))**2 for n in range(4)]
print('pulse pi',' '.join('%.9f'%v for v in p))
print('thinned to p1=.06',' '.join('%.9f'%(v*.06/p[1]) for v in p))
# Spectral mode u vs local modes a,b after 50:50 splitter
# Pboth=1-2^(1-m) on m photons in the occupied u mode.
val=sum((1-1/q)**(n-1)/q*(1-2.**(1-n)) for n in range(1,101))
assert abs(val-(q-1)/(q+1))<1e-12
print('two clicks, single u mode %.9f independent arms %.9f'%(val,0))
