# Agent B: trace coupling of zone-center optical phonons (internal-strain lever arm)
import numpy as np
from math import pi
rng=np.random.default_rng(3)
nb=5; m=rng.uniform(10,200,nb); tau=rng.normal(0,1.5,(nb,3))   # amu, Angstrom
tau-= (m[:,None]*tau).sum(0)/m.sum()                          # cell centre of mass
A=rng.normal(size=(3*nb,3*nb)); Kc=A@A.T                      # random positive Gamma-point force constants
# acoustic sum rule: project out rigid translations
T=np.zeros((3*nb,3)); 
for b in range(nb): T[3*b:3*b+3,:]=np.eye(3)
P=np.eye(3*nb)-T@np.linalg.pinv(T); Kc=P@Kc@P
Mh=np.diag(np.repeat(1/np.sqrt(m),3)); ev,E=np.linalg.eigh(Mh@Kc@Mh)
sq=np.repeat(np.sqrt(m),3); t=tau.reshape(-1)
x=E.T@(sq*t)                           # x_j = sum_b sqrt(m_b) tau_b . e_b
opt=ev>1e-8
lhs=(x[opt]**2).sum(); rhs=(m[:,None]*tau**2).sum()
print(f"sum over optical modes x_j^2 = {lhs:.10f} ; sum m tau^2 = {rhs:.10f} (equal: lever arm fully shared among optical modes)")
print(f"acoustic modes carry x^2 = {(x[~opt]**2).sum():.2e}")
print("per-mode share of lever arm:", np.round(x[opt]**2/rhs,4))
# conversion: effective c_s^2 = Omega^2 * (lever share) * <tau^2>_mass
Om=0.020/6.582119569e-16                 # rad/s
for trms in (1,2,3):
    ceff=Om*trms*1e-10
    print(f" 20 meV mode, mass-rms lever {trms} A, full share: effective speed {ceff:.0f} m/s, budget/(5000 m/s)^2 = {ceff**2/25e6:.3f}, flat-band ceiling {0.0050761*ceff**2/25e6:.4f} /kg/yr")
