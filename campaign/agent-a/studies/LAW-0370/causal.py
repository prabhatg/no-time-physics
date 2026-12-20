"""Explicit common future and finite retarded inverses, interval bounds and disjoint matter tests."""
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
def W(z):return np.exp(-z)*(1-9*z+8*z*z-4*z**3/3)
def dW(z):return np.exp(-z)*(-10+25*z-12*z*z+4*z**3/3)
for n in (0,1,2,8,64):
    # Transitive order with bottom, two probes, n incomparable tops.
    r=np.zeros((3+n,3+n));r[1:,0]=1;r[3:,1:3]=1
    v=r@r
    K=r*W(v)
    D=np.eye(len(K))-K
    S=np.eye(len(K))+K+K@K
    assert np.max(abs(D@S-np.eye(len(K))))<1e-13
    # Derivative of the causal incoming count, including interior insertions.
    J=D-(r*dW(v))@r.T*r
    assert np.allclose(J@np.linalg.inv(J),np.eye(len(K)))
    assert all(a[1,2]==a[2,1]==0 for a in (K,K+K.T,D,S,J,np.linalg.inv(J)))
    target=n*29*np.exp(-2)/3
    # Mixed derivative of the ordinary sum. Its only two-probe term is -n W(q1+q2).
    eps=2e-4
    second=-n*(W(2+eps)+W(2-eps)-2*W(2))/eps**2
    assert abs(second-target)<1e-6*(n+1)
    print('tops, ordinary Hessian, R+transpose, directed, inverse',n,'%.9f'%target,0,0,0)

pi=A.pi();mu=A(6).sqrt()/4;al=pi/24
# Jensen and I <= 8 pi / p^4. Split at p=3.
C=8*(pi*al).sqrt()
# 1/(1-I) <= 1+C/p²
cap=(2/pi)*mu*(3*C+8*pi/3/(1-8*pi/81))
print('U0 upper from split',cap.str(12))
assert cap<A('10.736')
R=A(1)/32;a=A(1)/512
q=2*cap*R*R/((R-2*a)*A(1).exp())
print('potential ratio upper',(cap*R).str(12),'force ratio upper',q.str(12))
assert cap*R<A('.4') and q<A('.29')
print('R for potential ratio bound 0.4', (A('.4')/cap).str(12))
# Compact separated cube in Fourier space not needed. Analytic tensor calibrations.
for ga in [A('1'),A('1.014856547322'),A('0.9851026983037')]:
    for gap in (8,16):
        # Remove common G and normalize by the mass-mass work.
        den=1/A(gap)
        m=-2*ga/gap**3/den
        s=24*ga**2/gap**5/den
        assert (s-6*m*m).contains(0)
        print('gamma gap single and double pressure ratios',float(ga),gap,m.str(10),s.str(10))
