"""Six-component operator checks, vector response and illustrative test power."""
import numpy as np
from scipy.stats import norm
from kernel import delta,chi
I=np.eye(3)
basis=[np.outer(u,u) for u in I]+[(np.outer(I[i],I[j])+np.outer(I[j],I[i]))/np.sqrt(2)
                                  for i,j in [(0,1),(1,2),(0,2)]]
def matrix(op):
    return np.array([[np.sum(a*op(b)) for b in basis] for a in basis])
for n in (np.array([0.,0.,1.]),np.array([1.,-2.,3.]),np.array([5.,3.,-7.])):
    k=np.linalg.norm(n)
    P=I-np.outer(n,n)/k**2
    A=1j*np.cross(n,I).T
    C=matrix(lambda B:(A@B-B@A)/2)
    G=matrix(lambda B:P@B@P-P*np.trace(P@B))*k**2/2
    TT=matrix(lambda B:P@B@P-P*np.trace(P@B)/2)
    cotton=2*C@G
    assert np.allclose(cotton.conj().T@cotton/k**6,TT)
    assert np.allclose(np.linalg.eigvalsh(C@C/k**2),[0,0,.25,.25,1,1])
    assert np.allclose(np.linalg.eigvalsh(G/k**2),[-.5,0,0,0,.5,.5])
    print('eigenvalues verified, k^2',round(k*k))
for om in [.01,.04,.16]:
    m=delta(om)
    R=1/(1-4*m)
    print('Omega, excess real loss, vector real imag',om,m.real,-m.imag,R.real,R.imag)
# Periodic lattice leapfrog with K6 and trapezoidal local stores.
print('front ratio, step bound c dt/a for K6 nearest symbol',
      np.sqrt(1+chi(0)),2/np.sqrt(12+12**3*chi(0)))
c=299792458;grain=3.3881458980729625e-35;h=grain/(c*np.sqrt(6))
for freq in [100.,1000.]:
    suppress=(2*np.pi*freq*grain/c)**2
    X=.05759231578366124*(freq/100.)**1.5
    print('Hz, X2 X4 X6',freq,X,X*suppress,X*suppress*suppress)
for L in [.01,.1,6.37e6]:
    C=6**1.5/(4*np.pi)
    s=(C*(c/L)**2*np.sqrt(h)/4)**(2/3)
    print('scale m, vector turnover s^-1, seconds',L,s,1/s)
print('vector cut worst tail',norm.sf(.25/(.4/4)))
print('trace cut worst tail',norm.sf((1/6-.02)/(.2/4)))
for y,s in [(1.000021,.000023),(.999963,.000063),(.9983,.0016)]:
    print('IR prediction in quoted SD',(1-y)/s)
print('combined illustrative local power',norm.cdf(np.sqrt(1.40682+1.49291+.147554)-norm.ppf(.99)))
