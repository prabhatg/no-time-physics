"""One site under zero-sum equilibrium compression, L=64, first-order conjugates."""
import numpy as np
from scipy.stats import binom
N,L=512,64
lam=N/L
k=np.arange(N+1)
w=binom.pmf(k,N,1/L)
p=np.minimum(1,4/(1+k))
A=w@p
b=w@((p-A)*(k-lam))/(lam*(1-1/L))
# For any f, other-site contribution from the remaining N-k walkers.
rest=np.array([binom.pmf(k,N-j,1/(L-1)) for j in k])
Z=np.exp(1j*np.pi*k/8)
read=[k,p,Z,np.exp(1j*np.pi*p),np.sqrt(p)]
print('equilibrium A b overlap, phase magnitude, coherence if path-specific records orthogonal',A,b,w@np.sqrt(p),abs(w@read[3]),0)
print('loading, count, gate, count-phase, gate-phase, transmitted overlap')
for a in [0,-2*b,-b]:
    f=p+a*(k-lam)
    response=-w*(f-rest@f)
    v=[response@x for x in read]
    assert abs(response.sum())<1e-12
    print('%.9f'%a,*['%.9f %.9fi'%(x.real,x.imag) for x in v])
    assert abs(v[0]+lam*(b+a))<1e-11
    assert abs(response@f - (v[1]+a*v[0]))<1.e-11
    # Directly computed conditional-mean response at nonzero wave number
    print('modulus',.016+response@f)
# Exact commuting U(1) phase and supplied color transport interference example
W=np.diag([1j,-1j,1])
assert np.allclose(W.conj().T@W,np.eye(3)) and np.isclose(np.linalg.det(W),1)
tr=np.trace(W).real/3
print('color cross term untagged, conditioned by transmitted arm, skipped arm registered',tr,tr*(w@np.sqrt(p)),0.)
# Illustrative massive modes on an external continuum
for m in [1,2]:
    k0=1
    E=np.hypot(k0,m)
    print('m E v delay per distance, phase at fixed k per supplied layer',m,E,k0/E,E/k0,E)
