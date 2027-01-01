"""Harmonic lattice, stationary reference and independent phase and range checks."""
import numpy as np
from math import sin,cos,pi,sqrt
from statistics import NormalDist
# Cubic nearest-neighbor modes and a matched stiffness rival
L=16
lam=lambda n:4*sin(pi*n/L)**2
ref=lam(1)
crit=NormalDist().inv_cdf(1-.025/24)
design=crit+NormalDist().inv_cdf(.9)
for n in (1,2,3,4,6,8):
    x=lam(n)
    P=ref/x
    v=sqrt(x/ref)
    y=1+.10*(x-ref)
    print('mode',n,'potential %.9f omega %.9f product %.9f rival %.9f target %.9f'%(P,v,P*v*v,y,abs(y-1)/design))
# Energy-conserving degeneracy in one total excitation. Local basis |00>, |01>, |10>, |11>.
psi=np.array([0,1,1,0])/sqrt(2)
rho=np.outer(psi,psi)
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1.])
for delta in [0.,.02,.2]:
    H=np.diag([0,1+delta,1,2+delta])
    dephased=rho*(np.diag(H)[:,None]==np.diag(H)[None,:])
    assert np.linalg.norm(H@dephased-dephased@H)<1e-15
    print('mismatch',delta,'commutator %.9f stationary XX %.9f ZZ %.9f'%(np.linalg.norm(H@rho-rho@H),np.trace(dephased@np.kron(X,X)),np.trace(dephased@np.kron(Z,Z))))
# General relational phase formula. Equal energy opposite direction photons on a ring.
# Integer displacement d in links. In mixed mode experiment k1 and k4.
for d in [0,1,2,3,5,7,8]:
    print('links',d,'phase pair',*[round(f(2*pi*n*d/L),7) for n in [1,4] for f in (cos,sin)])
# Contact clock shifts and inertial calibration, ordinary ladder scale-transfer null.
for name,m,s in [('ladder',72.73,.39),('nonladder',69.37,.34),('local LCDM',67.61,.96),('pure local',71.03,.69),('CMB',69.07,.44)]:
    print('summary',name,m,s,'null ratio 1')
q=72.73/69.37
print('required fractional shift %.8f equivalent modulus magnitude %.7f diagonal z %.5f'%(q-1,5*np.log10(q),(72.73-69.37)/np.hypot(.39,.34)))
